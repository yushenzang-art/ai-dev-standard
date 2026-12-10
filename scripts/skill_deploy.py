#!/usr/bin/env python3
"""Install the AI Development Standard skill for supported coding agents."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path


SKILL_NAME = "ai-dev-standard"
SOURCE_ROOT = Path(__file__).resolve().parents[1]
IGNORE_NAMES = {
    ".git",
    ".scratch",
    ".worktrees",
    "__pycache__",
    "dist",
    "node_modules",
    "target",
}
IGNORE_SUFFIXES = (".rar", ".zip", ".7z", ".tar", ".tar.gz", ".tgz", ".pyc")


def read_version(root: Path = SOURCE_ROOT) -> str:
    version_file = root / "VERSION"
    if not version_file.is_file():
        return "unknown"
    return version_file.read_text(encoding="utf-8").strip()


def copy_ignore(_directory: str, names: list[str]) -> set[str]:
    return {
        name
        for name in names
        if name in IGNORE_NAMES or name.endswith(IGNORE_SUFFIXES)
    }


def detect_tools(home: Path) -> set[str]:
    detected = set()
    if shutil.which("codex") or (home / ".codex").exists():
        detected.add("codex")
    if shutil.which("dsh") or os.environ.get("DSH_HOME"):
        detected.add("dsh")
    if shutil.which("claude") or (home / ".claude").exists():
        detected.add("claude")
    return detected


def resolve_tools(tool: str, home: Path) -> set[str]:
    if tool == "all":
        return {"codex", "dsh", "claude"}
    if tool == "auto":
        detected = detect_tools(home)
        if not detected:
            raise ValueError(
                "no supported coding agent was detected; pass --tool explicitly"
            )
        return detected
    return {tool}


def install_targets(
    scope: str,
    tool: str,
    home: Path,
    project_root: Path | None,
    compat_paths: bool = False,
) -> list[Path]:
    tools = resolve_tools(tool, home)
    if scope == "user":
        agents_target = home / ".agents" / "skills" / SKILL_NAME
        codex_target = home / ".codex" / "skills" / SKILL_NAME
        dsh_target = home / ".dsh" / "skills" / SKILL_NAME
        claude_target = home / ".claude" / "skills" / SKILL_NAME
    else:
        if project_root is None:
            raise ValueError("--project-root is required for project scope")
        project_root = project_root.resolve()
        agents_target = project_root / ".agents" / "skills" / SKILL_NAME
        codex_target = agents_target
        dsh_target = project_root / ".dsh" / "skills" / SKILL_NAME
        claude_target = project_root / ".claude" / "skills" / SKILL_NAME

    targets = []
    if "codex" in tools or "dsh" in tools:
        targets.append(agents_target)
    if compat_paths and "codex" in tools:
        targets.append(codex_target)
    if compat_paths and "dsh" in tools:
        targets.append(dsh_target)
    if "claude" in tools:
        targets.append(claude_target)
    return list(dict.fromkeys(targets))


def backup_existing(target: Path) -> Path:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup_root = target.parent.parent / "skill-backups" / target.name
    backup = backup_root / stamp
    suffix = 1
    while backup.exists():
        backup = backup_root / f"{stamp}-{suffix}"
        suffix += 1
    backup_root.mkdir(parents=True, exist_ok=True)
    os.replace(target, backup)
    return backup


def copy_skill(
    target: Path,
    *,
    source: Path = SOURCE_ROOT,
    force: bool = False,
    dry_run: bool = False,
) -> tuple[Path, Path | None]:
    source = source.resolve()
    target = target.resolve()
    if source == target:
        raise ValueError("source and target skill directories are identical")

    backup = None
    if target.exists():
        if not force:
            raise FileExistsError(
                f"target exists: {target}. Re-run with --force to replace it."
            )
        if not dry_run:
            backup = backup_existing(target)

    print(f"{'Would install' if dry_run else 'Installing'} {source} -> {target}")
    if not dry_run:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, target, ignore=copy_ignore)
    return target, backup


def command_install(args: argparse.Namespace) -> int:
    project_root = Path(args.project_root) if args.project_root else None
    targets = install_targets(
        args.scope,
        args.tool,
        Path(args.home).expanduser(),
        project_root,
        args.compat_paths,
    )
    for target in targets:
        _target, backup = copy_skill(
            target,
            force=args.force,
            dry_run=args.dry_run,
        )
        if backup is not None:
            print(f"Backup: {backup}")
    return 0


def command_doctor(args: argparse.Namespace) -> int:
    home = Path(args.home).expanduser()
    detected = detect_tools(home)
    targets = install_targets("user", "all", home, None)
    compatibility_targets = install_targets("user", "all", home, None, True)
    compatibility_only = [target for target in compatibility_targets if target not in targets]
    print(f"Source: {SOURCE_ROOT}")
    print(f"Source version: {read_version()}")
    print(f"Detected tools: {', '.join(sorted(detected)) or 'none'}")
    for target in targets:
        installed = read_version(target) if target.exists() else "not installed"
        print(f"{target}: {installed}")
    extra_targets = [target for target in compatibility_only if target.exists()]
    for target in extra_targets:
        print(f"WARNING compatibility duplicate: {target}: {read_version(target)}")
    return 0


def command_version(_args: argparse.Namespace) -> int:
    print(read_version())
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    install_parser = subparsers.add_parser("install")
    install_parser.add_argument("--scope", choices=("user", "project"), required=True)
    install_parser.add_argument(
        "--tool",
        choices=("auto", "all", "codex", "dsh", "claude"),
        default="auto",
    )
    install_parser.add_argument("--project-root")
    install_parser.add_argument("--home", default=str(Path.home()))
    install_parser.add_argument("--force", action="store_true")
    install_parser.add_argument("--dry-run", action="store_true")
    install_parser.add_argument("--compat-paths", action="store_true")
    install_parser.set_defaults(handler=command_install)

    doctor_parser = subparsers.add_parser("doctor")
    doctor_parser.add_argument("--home", default=str(Path.home()))
    doctor_parser.set_defaults(handler=command_doctor)

    version_parser = subparsers.add_parser("version")
    version_parser.set_defaults(handler=command_version)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.handler(args)
    except (FileExistsError, ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
