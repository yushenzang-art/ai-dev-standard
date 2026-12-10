#!/usr/bin/env python3
"""Check repository hygiene rules that should run locally and in CI."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


MAX_SOURCE_LINES = 300
COMMON_REQUIRED_FILES = (
    ".gitattributes",
    ".gitignore",
    ".repo-allowlist",
    "README.md",
)
SKILL_ROOT_FILES = ("SKILL.md", "VERSION", "INSTALL_FOR_AGENTS.md", "agents")
STANDARD_ROOT_FILES = ("DECISIONS.md", "PROGRESS.md")
PROJECT_REQUIRED_FILES = (
    "AGENTS.md",
    "docs/PROJECT_PROFILE.md",
    "docs/DECISIONS.md",
    "docs/PROGRESS.md",
    "scripts/check_repository.py",
)
SOURCE_SUFFIXES = {".rs", ".ts", ".tsx", ".js", ".jsx", ".py", ".go"}
TEXT_SUFFIXES = SOURCE_SUFFIXES | {".md", ".toml", ".yaml", ".yml", ".json", ".sql"}
TEXT_FILENAMES = {".gitattributes", ".gitignore", ".repo-allowlist"}
SKIP_DIRS = {
    ".git",
    ".scratch",
    ".worktrees",
    "dist",
    "node_modules",
    "target",
    "vendor",
}
EXEMPT_SOURCE_DIRS = {"fixtures", "generated", "migrations", "snapshots"}
EXEMPT_SOURCE_SUFFIXES = (".generated.rs", ".g.ts", ".d.ts")
ALLOW_LARGE_MARKER = "ai-hygiene: allow-large-file"
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def load_allowlist(root: Path) -> set[str]:
    path = root / ".repo-allowlist"
    if not path.is_file():
        raise FileNotFoundError(".repo-allowlist is missing")
    entries = set()
    for raw in path.read_text(encoding="utf-8").splitlines():
        value = raw.strip()
        if value and not value.startswith("#"):
            entries.add(value)
    return entries


def check_root(root: Path, allowed: set[str]) -> list[str]:
    errors = []
    actual = {entry.name for entry in root.iterdir() if entry.name != ".git"}
    for name in sorted(actual - allowed):
        if is_git_ignored(root, name):
            continue
        errors.append(f"root entry is not allowlisted: {name}")
    for required in COMMON_REQUIRED_FILES:
        if not (root / required).exists():
            errors.append(f"required root entry is missing: {required}")
    if (root / "ai-dev-standard").is_dir():
        for required in STANDARD_ROOT_FILES:
            if not (root / required).exists():
                errors.append(f"required standard entry is missing: {required}")
        for required in SKILL_ROOT_FILES:
            if not (root / required).exists():
                errors.append(f"required skill entry is missing: {required}")
    else:
        for required in PROJECT_REQUIRED_FILES:
            if not (root / required).exists():
                errors.append(f"required project entry is missing: {required}")
    return errors


def is_git_ignored(root: Path, name: str) -> bool:
    result = subprocess.run(
        ["git", "-C", str(root), "check-ignore", "-q", name],
        check=False,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return result.returncode == 0


def iter_files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def is_exempt_source(path: Path, first_lines: str) -> bool:
    if any(part in EXEMPT_SOURCE_DIRS for part in path.parts):
        return True
    if path.name.endswith(EXEMPT_SOURCE_SUFFIXES):
        return True
    return ALLOW_LARGE_MARKER in first_lines


def check_file_sizes(root: Path) -> list[str]:
    errors = []
    for path in iter_files(root):
        if path.suffix not in SOURCE_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        first_lines = "\n".join(text.splitlines()[:10])
        if is_exempt_source(path, first_lines):
            continue
        count = len(text.splitlines())
        if count > MAX_SOURCE_LINES:
            rel = path.relative_to(root)
            errors.append(f"source file exceeds {MAX_SOURCE_LINES} lines ({count}): {rel}")
    return errors


def check_trailing_whitespace(root: Path) -> list[str]:
    errors = []
    for path in iter_files(root):
        if path.suffix not in TEXT_SUFFIXES and path.name not in TEXT_FILENAMES:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for number, line in enumerate(text.splitlines(), start=1):
            if line.rstrip(" \t") != line:
                errors.append(f"trailing whitespace: {path.relative_to(root)}:{number}")
    return errors


def check_case_collisions(root: Path) -> list[str]:
    errors = []
    by_folded_name: dict[str, list[Path]] = {}
    for path in iter_files(root):
        rel = path.relative_to(root)
        by_folded_name.setdefault(str(rel).casefold(), []).append(rel)
    for paths in by_folded_name.values():
        if len(paths) > 1:
            names = ", ".join(str(path) for path in paths)
            errors.append(f"case-only path collision: {names}")
    return errors


def check_debug_prints(root: Path) -> list[str]:
    errors = []
    for path in iter_files(root):
        if path.suffix not in {".rs", ".ts", ".tsx", ".js", ".jsx"}:
            continue
        if any(part in {"fixtures", "generated", "tests", "vendor"} for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix == ".rs" and "dbg!(" in text:
            errors.append(f"debug macro is forbidden: {path.relative_to(root)}")
        if path.suffix in {".ts", ".tsx", ".js", ".jsx"} and "console.log(" in text:
            errors.append(f"console.log is forbidden in production source: {path.relative_to(root)}")
    return errors


def check_markdown(root: Path) -> list[str]:
    errors = []
    for path in iter_files(root):
        if path.suffix != ".md":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if text.count("```") % 2:
            errors.append(f"unbalanced Markdown code fences: {path.relative_to(root)}")
        for match in MARKDOWN_LINK.finditer(text):
            target = match.group(1).strip().strip("<>").split()[0]
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (path.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(f"broken local link: {path.relative_to(root)} -> {target}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        allowed = load_allowlist(root)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    errors = []
    errors.extend(check_root(root, allowed))
    errors.extend(check_file_sizes(root))
    errors.extend(check_trailing_whitespace(root))
    errors.extend(check_case_collisions(root))
    errors.extend(check_debug_prints(root))
    errors.extend(check_markdown(root))

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("Repository hygiene check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
