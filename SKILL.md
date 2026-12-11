---
name: ai-dev-standard
description: Initialize, audit, or maintain AI-developed software projects using a portable engineering standard. Use when starting a new Web or local Ubuntu project, installing project rules for Codex, DeepSeek Harness, or Claude Code, defining architecture/testing/security/Git policies, or auditing an existing repository for AI-development hygiene.
metadata:
  version: "0.14.0"
---

# AI Development Standard

Use this skill to apply the maintained engineering standard without loading every reference at once.

## First Choose The Mode

1. **Bootstrap**: initialize a new or nearly empty project.
2. **Adopt**: add missing rules to an existing project without overwriting local decisions.
3. **Audit**: inspect an existing project for violations and report findings.
4. **Install**: install this skill globally or into a project for supported agents.
5. **Maintain**: update this standard, decisions, progress, and deployment copies.

Read the target project's existing `AGENTS.md`, project profile, decisions, Git status, and relevant architecture documents before changing anything.

## Bootstrap A Project

For a new folder, run:

```bash
python <skill-dir>/scripts/init_project.py <project-dir> --name "<project-name>" --type A
```

Type A is a server-side Web project. Type B is a local Ubuntu application with no self-hosted server coupling. Use `--type C` only after defining the missing project boundary.

Useful options:

```text
--repo-url <url>
--no-project-skills
--no-git-init
--allow-existing
--force
```

The initializer copies:

- `AGENTS.md`
- `README.md` when absent
- `docs/PROJECT_PROFILE.md`
- `docs/DECISIONS.md`
- `docs/PROGRESS.md`
- `.gitignore`
- `.gitattributes`
- `.repo-allowlist`
- `scripts/check_repository.py`
- the skill into `.agents/skills/ai-dev-standard`
- the skill into `.claude/skills/ai-dev-standard`

Project Skill deployment is automatic: Codex and dsh use the shared `.agents/skills` directory, while Claude Code uses `.claude/skills`. Directories for agents that are not installed are not created.

The default generated project keeps the root compact:

```text
AGENTS.md
README.md
.gitattributes
.gitignore
.repo-allowlist
.agents/          # only when Codex or dsh is detected
.claude/          # only when Claude Code is detected
docs/
scripts/
```

Do not pre-create `.scratch/`; create it only when temporary files are needed.

Do not invent production settings. Unknown production values remain explicitly unresolved.

## Install The Skill

Default installation uses one discoverable location per agent:

- Codex current user path: `~/.agents/skills/ai-dev-standard`
- DeepSeek Harness shared path: `~/.agents/skills/ai-dev-standard`
- Claude Code personal path: `~/.claude/skills/ai-dev-standard`

Optional compatibility paths are `~/.codex/skills/ai-dev-standard` and `~/.dsh/skills/ai-dev-standard`. Add `--compat-paths` only when the primary location is not discovered; do not install both unless needed, because Codex can list duplicate skill names.

Install automatically for detected agents:

```bash
python <skill-dir>/scripts/skill_deploy.py install --scope user
```

Install into a project:

```bash
python <skill-dir>/scripts/skill_deploy.py install --scope project --project-root <project-dir>
```

Use `--tool codex`, `--tool dsh`, `--tool claude`, or `--tool all` to override detection.

Use `--dry-run` first when replacing an existing installation. Existing targets require `--force`; forced replacement creates a timestamped backup.
Backups are written outside the `skills/` discovery roots under a sibling `skill-backups/` directory.

Check installed copies:

```bash
python <skill-dir>/scripts/skill_deploy.py doctor
```

After installation, fully restart the host application before opening a new conversation if the Skill is not yet listed. Codex normally detects changes automatically, but a restart is the supported fallback.

## Default Project Baseline

Unless the user or project documents an approved exception:

- Backend: Rust with Axum/Tokio and strong Rust safety gates.
- Frontend: React + TypeScript + Vite + Tailwind CSS + shadcn/ui.
- UI style: light B2B SaaS Dashboard with restrained cards, blue primary, cool gray surfaces, and lucide icons.
- Server database: PostgreSQL + SQLx.
- Local application database: SQLite + SQLx.
- Git: short branches, task-branch checkpoints, squash to a releasable `main`.
- Architecture: feature-based boundaries, 300-line source files, 60-line functions/components.
- API: `{ data, meta? }` success envelope and RFC 9457 Problem Details errors.

## Reference Routing

| Need | Read |
|---|---|
| Web kickoff, repository, VM, production status | `references/web-project-kickoff.md` |
| Project profile and kickoff fields | `templates/PROJECT_PROFILE.md` |
| Language/framework baseline | `references/tech-stack.md` |
| Rust safety and Anneal | `references/rust-safety.md` |
| React visual/performance rules | `references/frontend-react.md` |
| Default UI style and tokens | `references/ui-style.md` |
| PostgreSQL/SQLx data layer | `references/database-postgres.md` |
| Naming | `references/naming-conventions.md` |
| API and errors | `references/api-contract.md` |
| Migrations | `references/migration-conventions.md` |
| Configuration | `references/configuration.md` |
| Logs and debugging | `references/logging.md` |
| Architecture boundaries | `references/architecture-guardrails.md` |
| Repository cleanliness | `references/cleanliness.md` |
| Git and releases | `references/git-workflow.md` |

Load only the references needed for the current mode.

## Mandatory Execution Rules

- Do not overwrite user rules, decisions, or project files without explicit approval.
- Do not deploy, connect to production, or execute destructive Git/database operations without explicit user authorization.
- Create a short task branch for multi-file or risky changes.
- Keep `main` buildable, tested, and releasable.
- Treat AI-generated code as untrusted until checks pass.
- Never claim completion without actual command output and a verification receipt.
- Update `docs/PROGRESS.md` and `docs/DECISIONS.md` when project status or decisions change. This source skill repository keeps its own root-level progress and decision log.

## Audit

Run:

```bash
python <project-dir>/scripts/check_repository.py --root <project-dir>
```

Then inspect uncovered project-specific areas: tests, API contract, migrations, configuration, logs, dependency policy, and deployment readiness.

Report findings by severity before summaries. Separate:

- confirmed violations;
- missing verification;
- assumptions;
- recommended follow-up.

## Completion Receipt

Finish with:

- mode and project type;
- changed files;
- installed skill locations;
- Git branch/commit state;
- checks and exact outcomes;
- unresolved decisions;
- production/deployment status.
