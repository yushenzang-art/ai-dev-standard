# Agent Installation Instructions

Repository:

```text
https://github.com/yushenzang-art/ai-dev-standard
```

When the user gives this repository URL and asks to install the Skill:

1. Verify `git` and Python 3 are available.
2. Clone the repository into a temporary or user cache directory. Do not clone it into the target project unless the user explicitly requests a project-local installation.
3. Read the root `SKILL.md` and `scripts/skill_deploy.py`.
4. Run:

```bash
python scripts/skill_deploy.py install --scope user --tool all
python scripts/skill_deploy.py doctor
```

5. Report every installed path and the version.
6. Tell the user to fully restart the host application before opening a new conversation if the Skill is not listed.

Installation targets:

```text
Codex current:       ~/.agents/skills/ai-dev-standard
Codex compatibility: ~/.codex/skills/ai-dev-standard
DeepSeek shared:     ~/.agents/skills/ai-dev-standard
DeepSeek native:     ~/.dsh/skills/ai-dev-standard
Claude Code:         ~/.claude/skills/ai-dev-standard
```

Safety rules:

- Do not replace an existing Skill without `--force`; the installer creates a backup.
- Do not pipe remote scripts into a shell.
- Do not upload user files, credentials, or project data.
- Do not initialize or modify a project unless the user separately asks.
- A private GitHub repository may require existing `gh` or Git credentials.

Verification:

```bash
python scripts/check_repository.py
python <codex-skill-creator>/scripts/quick_validate.py .
```

The expected doctor output contains version `0.11.1`.
