# 项目 AI 开发规则

> 本文件只保存当前项目特有的信息。通用规则由全局 `AGENTS.md` 提供。

## 项目入口

- 首先阅读：`README.md`
- 项目画像：`docs/PROJECT_PROFILE.md`
- 决策日志：`docs/DECISIONS.md`
- 进度记录：`docs/PROGRESS.md`
- 任务规格：`docs/tasks/`
- 架构决策：`docs/adr/`

## 项目类型

- 类型：A 服务器 Web / B 纯本地应用 / C 其他
- 说明：待填写

## 开工门禁

- Git 托管平台：待填写
- 仓库所有者/名称：待填写
- 仓库 URL：待填写；未创建时标记“未创建”
- 本地路径：待填写
- 默认分支：`main`
- Web 验证 VM：待填写
- VM Ubuntu 版本与架构：待填写
- VM 干净快照：待填写
- Web 生产环境：已知 / 未确定
- 生产环境未确定时：禁止部署和真实生产配置接入

## 目录职责

| 目录 | 职责 | 禁止事项 |
|---|---|---|
| 待填写 | 待填写 | 待填写 |

## 技术栈与边界

- 后端语言与版本：Rust（默认）；其他语言必须填写例外理由
- 非 Rust 例外理由：不适用 / 待填写
- 后端框架或核心库：Axum / Actix Web / 其他
- 前端语言与框架：React + TypeScript + Vite + Tailwind CSS + shadcn/ui
- 数据库/本地存储：PostgreSQL / SQLite / 其他
- 数据库访问：SQLx（默认）；其他方案必须填写例外理由
- SQLx 离线元数据：`.sqlx/`
- 迁移工具与命令：SQLx migrations；待填写
- 进程或窗口管理：待填写
- 安装范围：用户级 / 系统级 / 不适用
- 不得跨过的模块边界：待填写

## 架构防腐

- 手工生产源码文件不得超过 300 行。
- 单个函数、方法或 React 组件不得超过 60 个非空非注释行。
- generated、migrations、vendor、fixtures、snapshots 等豁免范围：待填写。
- 业务代码按 feature 组织，跨 feature 只能通过公开 API。
- shared 只放至少两个业务域稳定复用的代码。
- 新建工具、类型或组件前必须先搜索现有实现。
- 架构采用或被拒绝的方案记录在 `docs/DECISIONS.md`。
- 高影响架构变化另建 `docs/adr/`。

## 机器保洁

- 根目录只允许 `.repo-allowlist` 中的文件和目录。
- 临时脚本、调试数据和输出只能放在 `.scratch/`。
- 仓库检查：`python scripts/check_repository.py`
- 前端：`biome check .`、`tsc --noEmit`、`knip`。
- Rust：`cargo fmt`、`cargo clippy`、`cargo machete`、`cargo audit`、`cargo deny`。
- 每个阶段性功能完成后创建独立 `chore/cleanup-*` 分支执行 Cleanup Pass。

## 工程约定

- UI 默认遵循 `ai-dev-standard/references/ui-style.md` 的轻量 B2B SaaS Dashboard 风格。
- 默认使用蓝色主色、冷灰背景、白色卡片、系统中文字体和 lucide-react 图标。
- 卡片用于独立信息单元，禁止卡片套卡片和把所有页面区块都变成浮动卡片。
- 颜色、圆角、阴影、间距和状态必须使用统一语义 tokens。
- 禁止 `transition-all`、负字距、大面积蓝紫渐变和无语义装饰动画。
- 命名遵循 `ai-dev-standard/references/naming-conventions.md`。
- API 成功响应使用 `{ data, meta? }`；错误使用 RFC 9457。
- OpenAPI 是接口事实来源，前后端类型从契约生成。
- 已共享或已部署迁移禁止修改，只能新增迁移。
- 配置只在启动边界集中读取和校验。
- 新增配置必须同步 `.env.example`。
- Rust 服务使用 `tracing` JSON，禁止 `dbg!` 和生产调试打印。
- 日志禁止记录密钥、Token、Cookie、完整请求体和连接串。
- `main` 使用 Conventional Commits，保留 `test/build/ci/perf/revert`。

## Rust 安全边界

- 普通 crate 默认使用 `#![forbid(unsafe_code)]`。
- 允许的 unsafe 模块：无 / 待填写。
- unsafe 安全不变量：不适用 / 待填写。
- 需要运行的额外检查：Miri / Proptest / cargo-fuzz / Anneal / 无。
- 无实际验证回执时，不得声称已形式化验证。

## 常用命令

```text
安装依赖：待填写
Rust 格式化：cargo fmt --all -- --check
Rust 静态检查：cargo clippy --workspace --all-targets --all-features -- -D warnings
Rust 单元测试：cargo test --workspace --locked
Rust 数据库迁移：sqlx migrate run
Rust SQLx 元数据：cargo sqlx prepare --workspace
Rust 离线检查：SQLX_OFFLINE=true cargo check --workspace --all-targets
Rust 依赖审计：cargo audit
Rust 依赖策略：cargo deny check
Rust 构建：cargo build --release --locked
Unsafe 专项：cargo miri test（适用时）
Rust 无用依赖：cargo machete
前端类型检查：待填写
前端格式与 lint：biome check .
前端静态检查：待填写
前端死代码与依赖：knip
前端测试：待填写
前端构建：待填写
前端体积检查：待填写
前端端到端测试：待填写
打包：待填写
安装验证：待填写
卸载验证：待填写
Ubuntu 产物冒烟测试：待填写
Git 状态：git status --short
Git 差异统计：git diff --stat
```

## Git 工作流

- `main` 必须保持可编译、可测试、可发布。
- 当前任务使用短分支：`feat/`、`fix/`、`refactor/`、`docs/` 或 `experiment/`。
- 任务分支允许 WIP 检查点，合并前 squash。
- AI 自动检查点提交：启用 / 禁用。
- 合并前查看 `git diff` 和 `git diff --cached`。
- 提交规范使用 `feat(scope): ...`、`fix(scope): ...`、`docs(scope): ...` 等。
- 重要 AI 提交添加 `AI-Assisted` 和实际 `Verified` trailer。
- 不提交密钥、本地数据库、构建产物、日志和本地 worktree。
- `.sqlx/`、数据库迁移、lockfile、项目规范和 ADR 必须提交。

## 完成标准

- 所有声明的静态检查和测试通过。
- 最终产物已生成并记录版本与校验值。
- A 类型使用最终服务产物完成 Ubuntu 部署和核心路径冒烟。
- B 类型使用最终安装包完成安装、启动、核心功能、升级和卸载冒烟。
- 文档、项目画像和变更记录已同步。
- 无法执行的验证已明确列出。

## 禁止事项

- 禁止直接修改生产服务器或目标设备上的已安装文件来替代重新打包。
- 禁止把密钥、生产配置或用户数据提交到仓库。
- 禁止跳过失败测试或降低断言来制造通过结果。
- 禁止未经明确要求执行生产部署、安装、重启或数据迁移。
- 禁止默认执行 `git checkout -- .`、`git reset --hard` 或强推 `main`。
- 禁止无审查执行 `git add .`、提交密钥或提交构建产物。
- B 类禁止自行增加自建服务端、远程 API、账号系统或双端协议。
- 禁止无说明地引入 `unsafe`、FFI 或其他绕过 Rust 安全检查的路径。
- 禁止用 `unsafe`、强制转换或复杂类型技巧掩盖建模和所有权问题。
- 禁止用 Anneal 实验结果替代测试、依赖审计和人工验收。
- 禁止字符串拼接 SQL 参数，禁止把真实 `DATABASE_URL` 或生产凭据提交到仓库。
- 禁止只凭 SQLx 编译通过声称数据库约束、权限、事务或业务规则正确。
- 禁止在生产环境手工修改 schema 替代版本化迁移。
- 禁止使用 `transition-all`、负字距、未经子集化的完整中文字体包或装饰性大型位图背景。
- 禁止未经测量声称样式“零运行时成本”或前端“性能最优”。
- 禁止在根目录创建临时脚本、调试数据或一次性输出。
- 禁止通过删除 lint 规则、Knip 配置或测试来绕过保洁检查。

## 项目特有规则

- 待填写。
