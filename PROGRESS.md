# 进度同步

> 最后更新：`2026-12-11`
> 当前版本：`v0.14.0`
> 当前里程碑：`M9 可移植 Agent Skill`
> Git 分支：`main`
> 基线提交：`26a9af6`
> GitHub：`https://github.com/yushenzang-art/ai-dev-standard`
> Release：`https://github.com/yushenzang-art/ai-dev-standard/releases/tag/v0.14.0`

## 当前进度

| 工作项 | 状态 | 说明 |
|---|---|---|
| 规范目标与适用范围 | 已完成 | 面向部署到 Ubuntu 服务器或 Ubuntu 目标设备的 AI 辅助开发项目 |
| 项目类型分类 | 已完成 | 已区分“服务器 Web”和“纯本地应用” |
| 项目开工信息模型 | 已完成 | 第一版 `PROJECT_PROFILE.md` 已建立 |
| Web 开工门禁 | 已完成初稿 | 业务编码前要求明确仓库、Ubuntu 验证 VM、构建验收路径和生产环境状态 |
| 架构防腐红线 | 已完成初稿 | 文件 300 行、函数/组件 60 行、feature 边界、shared 规则和决策日志 |
| 机器强制保洁 | 已完成初稿 | 根目录白名单、`.scratch/`、仓库检查脚本、Biome、Knip、Clippy 和 cargo-machete |
| 统一命名规范 | 已完成初稿 | 已统一 React、Rust、数据库、REST、JSON 和环境变量命名 |
| API 与错误契约 | 已完成初稿 | 成功响应统一 `data/meta`，错误统一 RFC 9457 Problem Details |
| 数据库迁移规范 | 已完成初稿 | 已定义迁移不可变、基础字段、回填、发布安全和 SQLite 迁移 |
| 配置与启动校验 | 已完成初稿 | 已定义集中配置、Fail-Fast、环境隔离和 `.env.example` |
| 日志与调试规范 | 已完成初稿 | 已定义 `tracing` JSON、日志级别、审计日志和敏感信息红线 |
| Commit 类型规范 | 已完成初稿 | 保留 feat/fix/refactor/perf/test/docs/style/build/ci/chore/revert |
| Agent Skill 包 | 已完成 | 已增加 `SKILL.md`、OpenAI UI 元数据和版本文件，并通过 Skill validator |
| 跨工具部署脚本 | 已完成 | `.agents/skills` 覆盖 Codex/dsh，`.claude/skills` 覆盖 Claude Code，当前用户目录已安装 |
| 新项目初始化脚本 | 已完成 | 已用 Type B 临时项目验证规则、Git、项目画像和双目录 Skill 部署 |
| GitHub 发布 | 已完成 | 已创建私有仓库并推送 `main` 与 `v0.11.0` tag |
| 多路径 Skill 发现 | 已被 D-027 取代 | 0.12.0 改为自动检测；兼容路径仅在显式启用时创建 |
| Agent 一句话安装 | 已完成初稿 | 新增 `INSTALL_FOR_AGENTS.md` 和安全克隆安装提示词 |
| Skill 自助安装验证 | 已完成 | Codex `$skill-installer` 已从公开仓库根目录安装 `v0.11.1` 并通过检查 |
| GitHub 公开分发 | 已完成 | 仓库已改为公开，匿名可读取 `INSTALL_FOR_AGENTS.md` |
| Skill 重复发现修复 | 已完成初稿 | 默认只安装主路径；兼容路径改为可选；备份移出 `skills/` 扫描区 |
| Agent 自动检测部署 | 已完成初稿 | 仅按实际安装的工具创建项目 Skill 目录，不再默认生成空 `.dsh` |
| 精简项目布局 | 已完成初稿 | 进度、决策和画像移入 `docs/`，不再预创建 `.scratch/` |
| 默认 UI 风格 | 已完成初稿 | 已固化轻量 B2B SaaS Dashboard、蓝色 tokens、组件、动效和响应式规则 |
| 环境与打包门禁 | 已完成初稿 | 要求声明生产、验证、构建环境和打包产物 |
| 部署、安装与回滚门禁 | 已完成初稿 | 明确构建与部署/安装分离，并要求回滚方案 |
| 项目级规则模板 | 已完成 | 已提供项目 `AGENTS.md` 模板 |
| 全局规则同步 | 未开始 | 尚未写入 Codex、dsh 和 Claude Code 的全局目录 |
| 后端默认语言 | 已完成 | 无特殊情况下所有后端项目使用 Rust |
| React 前端路线 | 已完成 | 默认 React + TypeScript + Vite + Tailwind CSS + shadcn/ui |
| 前端性能与视觉规则 | 已完成初稿 | 已定义 CSS/JS、字体和图片预算，以及现代视觉方向和可访问性要求 |
| 数据库默认与强类型数据层 | 已完成 | 服务器 PostgreSQL + SQLx；本地 SQLite + SQLx |
| SQLx 编译与迁移门禁 | 已完成初稿 | 已定义 `query!`、`.sqlx/`、迁移、离线检查和真实数据库测试 |
| Git 工作流 | 已完成 | 已定义短分支、高频检查点、diff 审查、worktree 和发布标签，并建立基线提交 `26a9af6` |
| Git 忽略与换行规则 | 已完成 | 已创建 `.gitignore` 和 `.gitattributes` |
| Rust 安全门禁 | 已完成初稿 | 默认禁止 unsafe，加入格式、Clippy、测试、审计、deny 和锁定构建 |
| Anneal 适用边界 | 已完成 | 定位为 Alpha 实验性形式化验证，不作为通用生产门禁 |
| 框架与代码专项规则 | 未开始 | 需要结合第一个真实项目细化 |
| CI、hooks 与自动检查 | 未开始 | 当前规则仍以 AI 行为约束为主 |

当前只完成基础层，不等于整套开发规范已经完成。下一阶段应先用真实项目填写一次项目画像，再根据实际技术栈扩展。

## 已确认决策

| 编号 | 决策 | 状态 |
|---|---|---|
| D-001 | 生产运行环境以 Ubuntu 为基线 | 已确认 |
| D-002 | 本地完成构建和打包，再将产物部署或安装到目标 Ubuntu 环境 | 已确认 |
| D-003 | 首版覆盖服务器 Web、纯本地应用两类项目 | 已确认 |
| D-004 | 全局 Markdown 规则是软约束，硬约束交给权限、hooks、CI 和测试 | 已确认 |
| D-005 | 具体 Ubuntu 版本和 CPU 架构按项目填写，不全局写死 | 已确认 |
| D-006 | B 类当前仅指本地应用，不包含自建服务器联动 | 已确认 |
| D-007 | 后端默认使用 Go；使用其他语言必须写明例外理由 | 已被 D-008 取代 |
| D-008 | 后端默认使用 Rust；性能和安全优先，非 Rust 必须记录例外 | 已确认 |
| D-009 | 前端默认使用 React + TypeScript + Vite + Tailwind CSS + shadcn/ui | 已确认 |
| D-010 | 服务器 Web 默认 PostgreSQL + SQLx 编译期检查；本地应用默认 SQLite + SQLx | 已确认 |
| D-011 | 使用短分支和任务分支 WIP 检查点，经验证后 squash 进入始终保持可发布的 `main` | 已确认 |
| D-012 | Web 项目编码前必须确定仓库和 Ubuntu 验证 VM；生产环境可标记未确定但禁止部署 | 已确认 |
| D-013 | 手工生产源码默认不超过 300 行，函数/组件不超过 60 行，并按业务 feature 隔离 | 已确认 |
| D-014 | 根目录使用白名单，临时文件进入 `.scratch/`，死代码和无效依赖由机器检查 | 已确认 |
| D-015 | React 文件/目录使用 kebab-case，组件导出 PascalCase；数据库/Rust 使用 snake_case | 已确认 |
| D-016 | API 成功使用 `data/meta`，错误使用 RFC 9457 Problem Details | 已确认 |
| D-017 | 已共享或已部署迁移不可修改，只能新增迁移 | 已确认 |
| D-018 | 配置仅在启动边界集中读取、校验和脱敏 | 已确认 |
| D-019 | Rust 服务使用 `tracing` 结构化日志，审计日志与普通日志分离 | 已确认 |
| D-020 | Conventional Commits 保留 test/build/ci/perf/revert 等语义类型 | 已确认 |
| D-021 | 规范仓库本身作为单一 Agent Skill 发布，并复制到工具特定目录 | 已确认 |
| D-022 | 新项目通过初始化脚本部署规则和项目级 Skill | 已确认 |
| D-023 | Skill 发布到私有 GitHub 仓库 `yushenzang-art/ai-dev-standard` | 已确认 |
| D-024 | 安装器同时部署 Codex/dsh 当前路径和兼容路径，避免新会话无法发现 | 已确认 |
| D-025 | 仓库公开，Codex 使用 `$skill-installer`，其他 Agent 按 `INSTALL_FOR_AGENTS.md` 安装 | 已确认 |
| D-026 | 默认只安装一个 Codex/dsh 共享副本和一个 Claude 副本，兼容路径仅按需启用 | 已确认 |
| D-027 | 新项目按实际检测到的 Agent 创建规则目录，`--tool` 可显式覆盖 | 已确认 |
| D-028 | 新项目默认使用精简根目录，长期文档收纳到 `docs/` | 已确认 |
| D-029 | 默认 UI 采用轻量 B2B SaaS Dashboard，并使用统一语义 tokens | 已确认 |

## 待确定事项

| 编号 | 待确定内容 | 影响范围 | 下一步 |
|---|---|---|---|
| O-001 | 常用 Ubuntu 版本与架构 | 构建、测试、打包 | 在真实项目中填写并验证 |
| O-002 | React SPA 是否需要 SSR、状态管理和鉴权模式 | 页面架构与构建产物 | 结合第一个 Web 项目确认 |
| O-003 | 本地应用的打包、安装、升级和卸载方式 | 单机交付与本地数据兼容 | 建立第二套本地应用专项模板 |
| O-004 | 配置、密钥和持久化数据的管理方式 | 安全与部署 | 单独制定配置规范 |
| O-005 | 发布、监控与回滚工具 | 上线质量 | 在 CI/CD 阶段制定 |
| O-006 | PostgreSQL 备份恢复、零停机迁移和最小权限数据库角色 | 数据安全与发布 | 在第一个 Web 项目中落地 |
| O-007 | Tauri + React 在目标 Ubuntu 上的 WebKitGTK、安装包和资源占用 | 本地 GUI 交付 | 用第一个本地应用验证 |
| O-008 | 是否在小型无关卡或 unsafe 边界试点 Anneal | 形式化验证范围 | 等出现合适模块后再评估 |
| O-009 | 自动检查点提交、Git hooks 和远程分支保护 | 日常 AI 开发流程 | 在首个应用仓库中启用并验证 |
| O-010 | Biome、Knip、Clippy 阈值和模块边界检查的具体配置 | 架构与保洁自动门禁 | 在首个应用仓库中落地并验证 |
| O-011 | OpenAPI 生成、Problem Details 中间件和前端错误映射 | API 契约一致性 | 在首个 Web 项目中实现 |
| O-012 | 配置校验、日志字段和 Commitlint 的具体实现 | 配置/日志/提交门禁 | 在首个应用仓库中验证 |

## 修改记录

| 编号 | 日期 | 版本 | 修改内容 | 涉及文件 | 验证 |
|---|---|---|---|---|---|
| CR-001 | 2026-12-11 | v0.1-draft | 建立首版全局规则、项目画像、README 和进度台账 | `README.md`、`PROGRESS.md`、`ai-dev-standard/rules/AGENTS.md`、`ai-dev-standard/templates/PROJECT_PROFILE.md`、`ai-dev-standard/templates/project-AGENTS.md` | 5 个文件齐全；内部链接有效；代码围栏成对；全局规则 147 行、7.5 KB |
| CR-002 | 2026-12-11 | v0.2-draft | 将 B 类从“服务器 + 本地应用”修订为“纯本地应用”，删除双端协议与兼容要求 | `README.md`、`PROGRESS.md`、`ai-dev-standard/rules/AGENTS.md`、`ai-dev-standard/templates/PROJECT_PROFILE.md`、`ai-dev-standard/templates/project-AGENTS.md` | 内部链接和代码围栏有效；B 类范围一致性检查通过；全局规则 149 行、8.0 KB |
| CR-003 | 2026-12-11 | v0.3-draft | 将 Go 设为后端默认，新增前端、数据库和 Go 基础栈参考 | `README.md`、`PROGRESS.md`、`ai-dev-standard/rules/AGENTS.md`、`ai-dev-standard/references/tech-stack.md`、`ai-dev-standard/templates/PROJECT_PROFILE.md`、`ai-dev-standard/templates/project-AGENTS.md` | 内部链接和代码围栏有效；Go 默认、非 Go 例外及前端/数据库字段一致性检查通过；全局规则 174 行、9.5 KB |
| CR-004 | 2026-12-11 | v0.4-draft | 将后端默认切换为 Rust，加入 Tauri/Vue、SQLx 安全栈和 Anneal 边界 | `README.md`、`PROGRESS.md`、`ai-dev-standard/rules/AGENTS.md`、`ai-dev-standard/references/tech-stack.md`、`ai-dev-standard/references/rust-safety.md`、`ai-dev-standard/templates/PROJECT_PROFILE.md`、`ai-dev-standard/templates/project-AGENTS.md` | 内部链接和代码围栏有效；Rust 默认、unsafe 门禁、Anneal 边界及模板字段一致性检查通过；全局规则 188 行、10.3 KB |
| CR-005 | 2026-12-11 | v0.5-draft | 将 React + Vite + Tailwind + shadcn/ui 设为前端默认并加入性能视觉规范 | `README.md`、`PROGRESS.md`、`ai-dev-standard/rules/AGENTS.md`、`ai-dev-standard/references/tech-stack.md`、`ai-dev-standard/references/frontend-react.md`、`ai-dev-standard/templates/PROJECT_PROFILE.md`、`ai-dev-standard/templates/project-AGENTS.md` | 内部链接和代码围栏有效；React 路线、构建预算、可访问性、图片和动效规则一致性检查通过；全局规则 188 行、10.4 KB |
| CR-006 | 2026-12-11 | v0.6-draft | 固定 PostgreSQL + SQLx 强类型数据层并加入编译期、离线和迁移门禁 | `README.md`、`PROGRESS.md`、`ai-dev-standard/rules/AGENTS.md`、`ai-dev-standard/references/tech-stack.md`、`ai-dev-standard/references/database-postgres.md`、`ai-dev-standard/templates/PROJECT_PROFILE.md`、`ai-dev-standard/templates/project-AGENTS.md` | 内部链接和代码围栏有效；SQLx 编译期、离线、迁移、本地 SQLite 边界及模板字段一致性检查通过；全局规则 198 行、10.7 KB |
| CR-007 | 2026-12-11 | v0.7-draft | 建立 AI 项目 Git 高频检查点、短分支、diff 审查和发布版本规范 | `README.md`、`PROGRESS.md`、`ai-dev-standard/rules/AGENTS.md`、`ai-dev-standard/references/git-workflow.md`、`ai-dev-standard/templates/PROJECT_PROFILE.md`、`ai-dev-standard/templates/project-AGENTS.md`、`.gitignore`、`.gitattributes` | 文档、忽略规则和密钥扫描通过；基线提交 `26a9af6` 已建立 |
| CR-008 | 2026-12-11 | v0.8-draft | 增加 Web 项目仓库、Ubuntu 验证 VM 和生产环境开工门禁 | `README.md`、`PROGRESS.md`、`.gitignore`、`ai-dev-standard/rules/AGENTS.md`、`ai-dev-standard/references/git-workflow.md`、`ai-dev-standard/references/web-project-kickoff.md`、`ai-dev-standard/templates/PROJECT_PROFILE.md`、`ai-dev-standard/templates/project-AGENTS.md` | 文档链接与代码围栏有效；仓库、VM、生产环境门禁一致性检查通过；密钥扫描无命中 |
| CR-009 | 2026-12-11 | v0.9-draft | 增加架构防腐红线、决策日志、根目录白名单和机器保洁工具链 | `README.md`、`PROGRESS.md`、`DECISIONS.md`、`.repo-allowlist`、`.gitignore`、`scripts/check_repository.py`、`ai-dev-standard/rules/AGENTS.md`、`ai-dev-standard/references/architecture-guardrails.md`、`ai-dev-standard/references/cleanliness.md`、`ai-dev-standard/references/frontend-react.md`、`ai-dev-standard/references/git-workflow.md`、`ai-dev-standard/references/tech-stack.md`、`ai-dev-standard/templates/DECISIONS.md`、`ai-dev-standard/templates/PROJECT_PROFILE.md`、`ai-dev-standard/templates/project-AGENTS.md` | 仓库检查脚本和 Python 语法通过；Markdown 链接、围栏、尾随空白、根目录白名单和密钥扫描通过 |
| CR-010 | 2026-12-11 | v0.10-draft | 增加命名、API、迁移、配置、日志和 Commit 六套工程约定 | `README.md`、`PROGRESS.md`、`DECISIONS.md`、`ai-dev-standard/rules/AGENTS.md`、`ai-dev-standard/references/naming-conventions.md`、`api-contract.md`、`migration-conventions.md`、`configuration.md`、`logging.md`、`git-workflow.md`、`database-postgres.md`、`frontend-react.md`、`tech-stack.md`、`ai-dev-standard/templates/PROJECT_PROFILE.md`、`ai-dev-standard/templates/project-AGENTS.md` | 仓库检查脚本和 Python 语法通过；Markdown 链接、围栏、尾随空白、API/迁移/配置/日志/Commit 关键规则一致性检查通过 |
| CR-011 | 2026-12-11 | v0.11.0 | 打包为可移植 Agent Skill，增加跨工具安装和新项目初始化脚本 | `README.md`、`PROGRESS.md`、`DECISIONS.md`、`.repo-allowlist`、`.gitignore`、`SKILL.md`、`VERSION`、`agents/openai.yaml`、`scripts/skill_deploy.py`、`scripts/init_project.py`、`ai-dev-standard/templates/PROJECT_README.md`、`PROJECT_PROGRESS.md`、`project-repo-allowlist`、`ai-dev-standard/rules/AGENTS.md` | Skill validator、Python 语法、仓库检查、临时 HOME 安装、覆盖备份、Type B 项目初始化、当前用户双目录安装、GitHub 私有仓库、`v0.11.0` tag 与 Release 通过 |
| CR-012 | 2026-12-11 | v0.11.1 | 修复新会话 Skill 发现并增加面向 Agent 的一句话安装协议 | `README.md`、`PROGRESS.md`、`DECISIONS.md`、`.repo-allowlist`、`VERSION`、`SKILL.md`、`INSTALL_FOR_AGENTS.md`、`scripts/skill_deploy.py`、`scripts/check_repository.py`、`ai-dev-standard/templates/project-repo-allowlist` | 四路径临时 HOME 安装、doctor、Type A/B 项目初始化、项目目录白名单、Skill validator、全新 Codex CLI 会话发现、公开仓库匿名读取和 `$skill-installer` 安装 `v0.11.1` 通过 |
| CR-013 | 2026-12-11 | v0.11.2 | 修复备份和兼容路径导致的同名 Skill 重复显示 | `README.md`、`PROGRESS.md`、`DECISIONS.md`、`VERSION`、`SKILL.md`、`INSTALL_FOR_AGENTS.md`、`scripts/skill_deploy.py` | 默认双路径与可选四路径安装通过；备份移出扫描区；全新 Codex CLI 会话统计 `ai-dev-standard` 为 1 个 |
| CR-014 | 2026-12-11 | v0.12.0 | 安装器改为自动检测 Agent，并按检测结果创建项目 Skill 目录 | `README.md`、`PROGRESS.md`、`DECISIONS.md`、`VERSION`、`SKILL.md`、`INSTALL_FOR_AGENTS.md`、`scripts/skill_deploy.py`、`scripts/init_project.py`、`ai-dev-standard/templates/PROJECT_README.md` | 自动检测 Codex/Claude；默认安装仅生成 `.agents`、`.claude`；新项目未生成 `.dsh`；Skill validator、仓库检查和全新 Codex CLI 同名计数为 1 通过 |
| CR-015 | 2026-12-11 | v0.13.0 | 精简新项目根目录并将进度、决策、项目画像收纳到 `docs/` | `README.md`、`PROGRESS.md`、`DECISIONS.md`、`VERSION`、`SKILL.md`、`INSTALL_FOR_AGENTS.md`、`scripts/init_project.py`、`scripts/check_repository.py`、`ai-dev-standard/templates/PROJECT_README.md`、`project-AGENTS.md`、`project-repo-allowlist` | 临时 Type A 项目仅生成精简根目录；未生成根级进度/决策文件、`.scratch`、`.dsh`；项目保洁检查和 Skill validator 通过 |
| CR-016 | 2026-12-11 | v0.14.0 | 将附件视觉风格提炼为默认 B2B SaaS UI 规范 | `README.md`、`PROGRESS.md`、`DECISIONS.md`、`VERSION`、`SKILL.md`、`INSTALL_FOR_AGENTS.md`、`ai-dev-standard/references/ui-style.md`、`ai-dev-standard/references/frontend-react.md`、`ai-dev-standard/templates/PROJECT_PROFILE.md`、`project-AGENTS.md` | UI 文档链接、代码围栏、Skill validator 和项目保洁检查通过；临时 Type A 项目已包含默认 UI tokens 与验收字段 |

## 下一步

1. 用一个真实的 A 类或 B 类项目完成 `PROJECT_PROFILE.md`。
2. 对首个 Web 项目创建远程仓库并登记最终 URL。
3. 创建干净 Ubuntu 验证 VM，记录快照并执行一次恢复验证。
4. 完成自动检测、默认双路径和可选兼容路径的安装回归测试。
5. 安装到当前用户全部兼容目录并重启后验证新对话可发现 Skill。
6. 根据首个应用项目确定 Rust workspace、React feature 目录、shared 边界和产物格式。
7. 实现 OpenAPI、Problem Details、集中配置和 `tracing` 日志。
8. 配置 Biome、Knip、Clippy 阈值、cargo-machete、Commitlint 和仓库检查脚本。
9. 建立 Rust、React、SQLite/PostgreSQL 和 SQLx 的完整 CI 门禁。
10. 实际执行一次本地打包和 Ubuntu 验证。

## 同步约定

- 修改规则、模板或关键决策时，必须在“修改记录”中新增一行。
- 完成待确定事项时，必须同时更新对应决策和当前进度。
- 每次开始新一轮规范工作前，先读取本文件，从“下一步”中选择一项。
- 不得只修改规则而不更新本文件。
