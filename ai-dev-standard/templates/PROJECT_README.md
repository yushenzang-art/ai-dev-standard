# {{PROJECT_NAME}}

This project follows the AI Development Standard.

Start with:

- `AGENTS.md`
- `docs/PROJECT_PROFILE.md`
- `DECISIONS.md`
- `PROGRESS.md`

Before committing:

```text
python scripts/check_repository.py
```

## Directory Guide

- `.agents/`: shared Agent Skills and project guidance, primarily for Codex and DeepSeek Harness.
- `.claude/`: Claude Code-specific project configuration and Skills.
- `.dsh/`: optional DeepSeek Harness compatibility directory; created only when detected or requested.
- `.git/`: local Git repository data. Do not edit files inside it manually.
- `.scratch/`: ignored temporary scripts and diagnostic outputs.
- `docs/`: project profile, architecture, task specs, and ADRs.
- `scripts/`: repository checks and automation.
- `.gitignore`: paths Git must not track, including secrets and build outputs.
- `.gitattributes`: line-ending and binary-file rules.
- `.repo-allowlist`: allowed top-level project entries enforced by the hygiene script.
- `AGENTS.md`: project-specific instructions for coding agents.
- `DECISIONS.md`: durable decisions and rejected alternatives.
- `PROGRESS.md`: current work status and change history.
- `README.md`: human-facing project overview.
