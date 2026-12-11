# AI 开发规范

> 版本：`v0.14.0`
> 更新时间：`2026-12-11`
> 当前阶段：可移植 Agent Skill 与跨工具部署

这是一套面向 AI 辅助开发的人工总览与规范入口。它不直接执行检查，也不代替 CI、测试、沙箱或发布系统。

当前默认使用 Rust 开发后端，以安全性、资源效率和长期可维护性优先。每个项目仍需先说明自己是什么项目、在哪里验证、如何打包、如何交付到目标 Ubuntu 环境，以及失败后如何回滚。

## 当前覆盖的业务

| 类型 | 定义 | 主要交付物 |
|---|---|---|
| A：服务器 Web | 浏览器、客户端或 API 调用方访问 Ubuntu 服务器上的服务 | 可重复构建的 Web/API 服务包、配置、部署与回滚方案 |
| B：本地应用 | 安装并运行在 Ubuntu 目标设备上的 GUI、CLI 或本地服务程序，当前不包含自建服务器联动 | 本地应用包、安装/升级/卸载方案、本地数据边界与回滚方案 |

A 类型运行在 Ubuntu 服务器，B 类型运行在 Ubuntu 目标设备。不同 Ubuntu 版本、CPU 架构或运行方式不能默认视为等价。

B 类型当前只定义单机应用。若后续需要“本地应用 + 自建服务器”联动，应新增或明确为第三种类型，重新确定协议、双端版本和兼容规则后再开发。

## 默认技术基线

| 领域 | 默认选择 | 当前状态 |
|---|---|---|
| 后端 | Rust | 已确认；无特殊情况全部使用 Rust |
| Web 前端 | React + TypeScript + Vite | 已确认 |
| 样式与组件 | Tailwind CSS + shadcn/ui | 已确认 |
| 本地 GUI | Tauri + Rust + React | 保持现代界面和统一 Rust 后端 |
| 服务器数据库 | PostgreSQL + SQLx | 已确认，编译期 SQL 检查 |
| 本地应用数据库 | SQLite + SQLx | 推荐基线 |

完整比较和例外条件见[技术选型参考](ai-dev-standard/references/tech-stack.md)，视觉、性能与测试规则见[React 前端规范](ai-dev-standard/references/frontend-react.md)，数据库规则见[PostgreSQL 与 SQLx](ai-dev-standard/references/database-postgres.md)，unsafe 与 Anneal 边界见[Rust 安全与 Anneal](ai-dev-standard/references/rust-safety.md)。

## 默认 UI 风格

- 轻量 B2B SaaS Dashboard。
- 冷灰页面背景、白色卡片、蓝色主色。
- 系统字体栈、紧凑信息密度、克制的 1px 边框和阴影。
- 卡片圆角 12px，按钮和输入框圆角 8px。
- 状态使用绿、橙、红语义色，并配合文字或图标。
- lucide-react 线性图标。
- 短促入场和交互反馈，禁止 `transition-all`。
- 禁止卡片套卡片和大面积蓝紫渐变。

完整 tokens、布局、组件、响应式和可访问性规则见[默认 UI 风格](ai-dev-standard/references/ui-style.md)。

## 默认 Git 工作流

- `main` 始终保持可编译、可测试、可发布。
- AI 的跨文件修改和实验在短生命周期任务分支进行。
- 任务分支允许高频 WIP 检查点，合并到 `main` 前 squash 为清晰提交。
- 大改前先形成干净工作树或检查点。
- AI 连续失败时先审查 diff 和停止扩大修改，不默认执行破坏性回滚。
- 项目规范、ADR、迁移、`.sqlx/` 和 lockfile 与代码一起版本化。
- 不提交密钥、本地数据库、构建产物和日志。

完整规则见[AI 项目 Git 与版本管理规范](ai-dev-standard/references/git-workflow.md)。

## Web 项目开工门禁

A 类服务器 Web 在开始业务编码前必须确定：

1. 项目仓库的平台、所有者、名称、URL、本地路径和默认分支。
2. Ubuntu 本地验证 VM 的名称、版本、架构、资源、工具链、数据库和快照恢复方式。
3. 构建、测试、打包和最终产物的 Ubuntu 冒烟路径。

生产环境可以暂未确定，但必须标记为“未确定”；生产环境缺失会阻塞部署、真实配置接入和“可上线”声明。

完整检查表见[Web 项目开工门禁](ai-dev-standard/references/web-project-kickoff.md)。

## 架构与保洁

- 手工生产源码默认不超过 300 行，函数或 React 组件默认不超过 60 行。
- 按业务 feature 隔离代码，跨域只通过公开 API。
- 根目录采用白名单，临时文件统一放入 `.scratch/`。
- `DECISIONS.md` 记录采用方案、放弃方案和重新评估条件。
- Knip、Biome、Clippy、cargo-machete 和仓库检查脚本负责机器保洁。

规范见[架构防腐红线](ai-dev-standard/references/architecture-guardrails.md)和[机器强制保洁](ai-dev-standard/references/cleanliness.md)。

## 工程约定

- 文件、符号、数据库、API 和环境变量使用统一命名规范。
- 成功 API 使用 `data/meta`，错误使用 RFC 9457 Problem Details。
- 已共享或已部署的迁移不可修改，只能新增迁移。
- 配置在启动边界集中读取、校验和脱敏。
- Rust 服务使用 `tracing` 结构化日志，审计日志与普通日志分离。
- Git 提交使用 Conventional Commits，并保留测试、构建、CI、性能和回退类型。

详细规范：

- [命名规范](ai-dev-standard/references/naming-conventions.md)
- [API 契约与错误处理](ai-dev-standard/references/api-contract.md)
- [数据库迁移规范](ai-dev-standard/references/migration-conventions.md)
- [配置与启动校验](ai-dev-standard/references/configuration.md)
- [日志与调试规范](ai-dev-standard/references/logging.md)
- [Git 与版本管理](ai-dev-standard/references/git-workflow.md)

## 安装为 Agent Skill

本仓库同时也是 `ai-dev-standard` Skill。

获取仓库：

```powershell
git clone https://github.com/yushenzang-art/ai-dev-standard.git
```

自动检测本机 Codex、DeepSeek Harness 和 Claude Code，并安装用户级 Skill：

```powershell
python scripts/skill_deploy.py install --scope user
```

初始化一个新项目，并根据检测结果部署项目级 Skill：

```powershell
python scripts/init_project.py F:\path\to\new-project --name "My Project" --type A
```

生成的项目使用精简根目录：

```text
AGENTS.md
README.md
.gitattributes
.gitignore
.repo-allowlist
.agents/          # 检测到 Codex/dsh 时
.claude/          # 检测到 Claude Code 时
docs/
scripts/
```

`PROJECT_PROFILE.md`、`PROGRESS.md` 和 `DECISIONS.md` 统一放在 `docs/`。`.scratch/` 只在确有临时文件时创建。

检查安装状态：

```powershell
python scripts/skill_deploy.py doctor
```

| 工具 | 用户级 | 项目级 |
|---|---|---|
| Codex | `~/.agents/skills/ai-dev-standard` | `.agents/skills/ai-dev-standard` |
| DeepSeek Harness | `~/.agents/skills/ai-dev-standard` | `.agents/skills/ai-dev-standard` |
| Claude Code | `~/.claude/skills/ai-dev-standard` | `.claude/skills/ai-dev-standard` |

旧版或特殊环境无法发现主路径时，可加 `--compat-paths` 写入 `~/.codex/skills` 或 `~/.dsh/skills`。不要同时安装主路径和兼容路径，否则 Codex 可能显示多个同名 Skill。备份文件会写入不参与扫描的 `skill-backups/`。

默认检测规则：

| 工具 | 检测依据 | 项目目录 |
|---|---|---|
| Codex | `codex` 命令或 `~/.codex` | `.agents/` |
| DeepSeek Harness | `dsh` 命令或 `DSH_HOME` | `.agents/` |
| Claude Code | `claude` 命令或 `~/.claude` | `.claude/` |

使用 `--tool codex|dsh|claude|all` 可以覆盖自动检测。项目初始化不会为未安装的 Agent 创建空目录。

### 一句话让 Agent 安装

Codex 可以使用内置安装器：

```text
使用 $skill-installer，从 https://github.com/yushenzang-art/ai-dev-standard
的仓库根目录安装 ai-dev-standard，来源 ref 使用 main。
```

其他 Agent 可以接收下面的通用提示：

把下面整段发给 Codex、DeepSeek Harness 或 Claude Code：

```text
请安装这个 Agent Skill：
https://github.com/yushenzang-art/ai-dev-standard

克隆仓库后严格阅读并执行根目录的 INSTALL_FOR_AGENTS.md。
安装到 Codex、DeepSeek Harness 和 Claude Code 的用户级 Skill 目录，
运行 doctor 验证，并报告安装路径和版本。不要修改当前项目，不要上传任何文件或凭据。
```

Agent 应执行的安全流程：

1. 克隆仓库到临时目录或用户缓存目录。
2. 检查 `SKILL.md` 和安装脚本。
3. 执行 `skill_deploy.py install` 和 `doctor`。
4. 报告路径、版本和是否需要重启。

不建议使用 `curl | sh`、`irm | iex` 等直接执行远程脚本的方式。

## 项目启动顺序

1. 确认项目属于 A、B，还是需要明确记录的第三种类型。
2. 确定 Git 托管平台、仓库所有者、名称、URL、本地路径和默认分支，并初始化本地仓库。
3. 复制项目画像模板到目标项目的 `docs/PROJECT_PROFILE.md`。
4. Web 项目创建或登记 Ubuntu 验证 VM，并填写生产环境或标记“未确定”。
5. 为项目根目录填写项目级 `AGENTS.md`，只放该项目特有的命令、边界和约束。
6. 建立 `DECISIONS.md`、根目录白名单和架构边界。
7. 写明验收标准、测试方式、产物冒烟、部署/安装检查和回滚步骤。
8. 在完成上述内容后再让 AI 实施生产相关改动。

## 文件结构

```text
.
├── .gitattributes
├── .gitignore
├── .repo-allowlist
├── DECISIONS.md
├── README.md
├── SKILL.md
├── VERSION
├── PROGRESS.md
├── agents
│   └── openai.yaml
├── scripts
│   ├── check_repository.py
│   ├── init_project.py
│   └── skill_deploy.py
└── ai-dev-standard
    ├── rules
    │   └── AGENTS.md
    ├── references
    │   ├── architecture-guardrails.md
    │   ├── api-contract.md
    │   ├── cleanliness.md
    │   ├── configuration.md
    │   ├── database-postgres.md
    │   ├── frontend-react.md
    │   ├── git-workflow.md
    │   ├── logging.md
    │   ├── migration-conventions.md
    │   ├── naming-conventions.md
    │   ├── rust-safety.md
    │   ├── tech-stack.md
    │   ├── ui-style.md
    │   └── web-project-kickoff.md
    └── templates
        ├── DECISIONS.md
        ├── PROJECT_README.md
        ├── PROJECT_PROGRESS.md
        ├── PROJECT_PROFILE.md
        ├── project-AGENTS.md
        └── project-repo-allowlist
```

- [第一版全局规则](ai-dev-standard/rules/AGENTS.md)：给 Codex、dsh 和 Claude Code 使用的权威规则源。
- [Skill 入口](SKILL.md)：Codex、dsh 和 Claude Code 共用的 Agent Skill。
- [跨工具安装脚本](scripts/skill_deploy.py)：安装到 `.agents/skills` 和 `.claude/skills`。
- [新项目初始化脚本](scripts/init_project.py)：复制规则、模板、检查脚本和项目级 Skill。
- [架构防腐红线](ai-dev-standard/references/architecture-guardrails.md)：文件/函数体积、业务域边界、重复实现和决策日志。
- [命名规范](ai-dev-standard/references/naming-conventions.md)：React、Rust、数据库、REST 和环境变量命名。
- [API 契约](ai-dev-standard/references/api-contract.md)：统一成功结构、RFC 9457 错误、状态码和 OpenAPI。
- [机器强制保洁](ai-dev-standard/references/cleanliness.md)：根目录白名单、死代码、无用依赖和 Cleanup Pass。
- [数据库迁移](ai-dev-standard/references/migration-conventions.md)：迁移不可变、基础字段、回填和发布安全。
- [配置管理](ai-dev-standard/references/configuration.md)：集中读取、Fail-Fast、环境隔离和 `.env.example`。
- [日志与调试](ai-dev-standard/references/logging.md)：`tracing`、结构化日志、审计日志和敏感信息。
- [技术选型参考](ai-dev-standard/references/tech-stack.md)：Rust 默认基线，以及前端、数据库和基础库候选方案。
- [React 前端规范](ai-dev-standard/references/frontend-react.md)：Vite、Tailwind、shadcn/ui、视觉、性能与测试规则。
- [默认 UI 风格](ai-dev-standard/references/ui-style.md)：B2B SaaS tokens、布局、组件、动效和响应式规则。
- [PostgreSQL 与 SQLx](ai-dev-standard/references/database-postgres.md)：编译期 SQL、迁移、事务、离线模式和集成测试。
- [AI 项目 Git 与版本管理](ai-dev-standard/references/git-workflow.md)：分支、检查点、diff 审查、worktree 和发布标签。
- [Web 项目开工门禁](ai-dev-standard/references/web-project-kickoff.md)：仓库、Ubuntu 验证 VM、生产环境与产物验收。
- [Rust 安全与 Anneal](ai-dev-standard/references/rust-safety.md)：Rust 安全门禁、Anneal 能力边界和引入方式。
- [项目画像模板](ai-dev-standard/templates/PROJECT_PROFILE.md)：每个项目必须首先填写的环境和交付契约。
- [项目 README 模板](ai-dev-standard/templates/PROJECT_README.md)：新项目入口。
- [项目进度模板](ai-dev-standard/templates/PROJECT_PROGRESS.md)：新项目进度台账。
- [决策日志模板](ai-dev-standard/templates/DECISIONS.md)：记录为什么采用某方案以及为什么拒绝其他方案。
- [项目级 AGENTS 模板](ai-dev-standard/templates/project-AGENTS.md)：只保存具体项目的命令、架构边界和特殊规则。
- [进度同步](PROGRESS.md)：查看已经完成、正在处理、尚未开始的工作和文件变更。
- [决策日志](DECISIONS.md)：当前已确认方案和被放弃方案。

## 全局规则部署

目前只创建了规则源，尚未安装或同步到个人全局目录。后续应使用一个权威源同步到以下位置：

| 工具 | 默认全局位置 |
|---|---|
| Codex | `~/.codex/AGENTS.md` |
| dsh | `~/.dsh/AGENTS.md` 或 `~/.agents/AGENTS.md` |
| Claude Code | `~/.claude/CLAUDE.md` |

项目级规则优先于全局规则。Claude Code 可以直接读取项目根目录的 `AGENTS.md`；旧版本或特殊环境可以在 `CLAUDE.md` 中使用 `@AGENTS.md` 作为兼容桥接。

参考资料：

- [Codex AGENTS.md 官方说明](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [dsh agent instructions](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/context/agent-instructions/README.md)
- [Claude Code memory 文档](https://code.claude.com/docs/en/memory)

## 当前边界

`v0.14.0` 已建立 Web 开工门禁、Rust/React/SQLx 技术基线、AI Git、架构防腐、机器保洁、六套工程约定、默认 UI 风格和跨工具 Skill 部署。以下内容尚未形成具体规范：

- Rust 项目的具体 workspace、错误处理、日志和测试目录规则。
- React 状态管理、鉴权页面和复杂表单的项目级模式。
- Biome、Knip、Clippy 阈值和模块边界的真实应用配置。
- OpenAPI 生成、Problem Details 中间件和配置校验器的真实项目实现。
- Web 项目的 Docker、systemd、Nginx 和反向代理具体模板。
- Ubuntu VM 的自动化创建和配置管理模板。
- 本地应用的 deb、AppImage、可执行目录或其他打包格式选择。
- 自动检查点提交、Git hooks 和远程分支保护的最终运行策略。
- 密钥、配置、数据库备份恢复和零停机迁移模板。
- CI/CD、自动部署、监控、告警和回滚演练。

每增加一类规则，都必须同步更新 [PROGRESS.md](PROGRESS.md)。
