# {{PROJECT_NAME}}

This project follows the AI Development Standard.

Start with:

- `AGENTS.md`
- `docs/PROJECT_PROFILE.md`
- `docs/DECISIONS.md`
- `docs/PROGRESS.md`

Before committing:

```text
python scripts/check_repository.py
```

## Directory Guide

- `.agents/`: shared Agent Skills and project guidance, primarily for Codex and DeepSeek Harness.
- `.claude/`: Claude Code-specific project configuration and Skills.
- `.dsh/`: optional DeepSeek Harness compatibility directory; created only when detected or requested.
- `.git/`: local Git repository data. Do not edit files inside it manually.
- `docs/PROJECT_PROFILE.md`: project type, environments, repository, build, and delivery contract.
- `docs/PROGRESS.md`: current progress and change history.
- `docs/DECISIONS.md`: durable decisions and rejected alternatives.
- `docs/tasks/`: task specifications and acceptance criteria when used.
- `docs/adr/`: major architecture decision records when used.
- `scripts/`: repository checks and automation.
- `.gitignore`: paths Git must not track, including secrets and build outputs.
- `.gitattributes`: line-ending and binary-file rules.
- `.repo-allowlist`: allowed top-level project entries enforced by the hygiene script.
- `AGENTS.md`: project-specific instructions for coding agents.
- `README.md`: human-facing project overview.

`.scratch/` is created only when temporary files are needed and remains ignored by Git.
