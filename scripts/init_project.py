#!/usr/bin/env python3
"""Bootstrap a project from the AI Development Standard skill."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

from skill_deploy import copy_skill, install_targets


SKILL_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_ROOT = SKILL_ROOT / "ai-dev-standard" / "templates"
PROJECT_TYPES = {
    "A": "A 服务器 Web",
    "B": "B 纯本地应用",
    "C": "C 其他",
}


def copy_when_missing(source: Path, target: Path, force: bool) -> None:
    if target.exists() and not force:
        print(f"Keep existing: {target}")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)
    print(f"Created: {target}")


def write_when_missing(target: Path, content: str, force: bool) -> None:
    if target.exists() and not force:
        print(f"Keep existing: {target}")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8", newline="\n")
    print(f"Created: {target}")


def render_profile(project_name: str, project_type: str, repo_url: str, target: Path) -> str:
    text = (TEMPLATE_ROOT / "PROJECT_PROFILE.md").read_text(encoding="utf-8")
    replacements = {
        "| 项目名称 | 待填写 |": f"| 项目名称 | {project_name} |",
        "| 仓库路径 | 待填写 |": f"| 仓库路径 | {target} |",
        "| 项目类型 | A 服务器 Web / B 纯本地应用 / C 其他 |": f"| 项目类型 | {project_type} |",
        "| 仓库 URL | 待填写；未创建时标记“未创建” |": f"| 仓库 URL | {repo_url} |",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


def init_git(target: Path) -> None:
    if (target / ".git").exists():
        print(f"Git repository already exists: {target}")
        return
    result = subprocess.run(
        ["git", "init", "-b", "main", str(target)],
        check=False,
        capture_output=True,
    )
    if result.returncode != 0:
        message = result.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(message or "git init failed")
    print(f"Initialized Git repository: {target}")


def command_init(args: argparse.Namespace) -> int:
    target = Path(args.path).expanduser().resolve()
    if target.exists() and any(target.iterdir()) and not args.allow_existing:
        raise FileExistsError(
            f"target is not empty: {target}. Use --allow-existing or --force."
        )
    target.mkdir(parents=True, exist_ok=True)
    project_name = args.name or target.name
    project_type = PROJECT_TYPES[args.type]
    repo_url = args.repo_url or "未创建"
    today = date.today().isoformat()

    copy_when_missing(
        TEMPLATE_ROOT / "project-AGENTS.md",
        target / "AGENTS.md",
        args.force,
    )
    copy_when_missing(
        TEMPLATE_ROOT / "DECISIONS.md",
        target / "docs" / "DECISIONS.md",
        args.force,
    )
    progress = (TEMPLATE_ROOT / "PROJECT_PROGRESS.md").read_text(encoding="utf-8")
    write_when_missing(
        target / "docs" / "PROGRESS.md",
        progress.replace("{{DATE}}", today),
        args.force,
    )
    readme = (TEMPLATE_ROOT / "PROJECT_README.md").read_text(encoding="utf-8")
    write_when_missing(target / "README.md", readme.replace("{{PROJECT_NAME}}", project_name), args.force)

    profile = render_profile(project_name, project_type, repo_url, target)
    write_when_missing(target / "docs" / "PROJECT_PROFILE.md", profile, args.force)

    copy_when_missing(SKILL_ROOT / ".gitignore", target / ".gitignore", args.force)
    copy_when_missing(SKILL_ROOT / ".gitattributes", target / ".gitattributes", args.force)
    copy_when_missing(
        TEMPLATE_ROOT / "project-repo-allowlist",
        target / ".repo-allowlist",
        args.force,
    )
    copy_when_missing(
        SKILL_ROOT / "scripts" / "check_repository.py",
        target / "scripts" / "check_repository.py",
        args.force,
    )

    if not args.no_project_skills:
        for skill_target in install_targets("project", "auto", Path.home(), target):
            copy_skill(skill_target, force=args.force)

    if not args.no_git_init:
        init_git(target)

    print(f"Project initialized: {target}")
    print("Next: fill docs/PROJECT_PROFILE.md and define the first task specification.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    parser.add_argument("--name")
    parser.add_argument("--type", choices=tuple(PROJECT_TYPES), default="A")
    parser.add_argument("--repo-url")
    parser.add_argument("--allow-existing", action="store_true")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--no-project-skills", action="store_true")
    parser.add_argument("--no-git-init", action="store_true")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        return command_init(args)
    except (FileExistsError, RuntimeError, ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
