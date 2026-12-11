# 技术选型参考

> 版本：`v0.7`
> 状态：Rust 后端、React 前端和 SQLx 强类型数据层已确认；具体部署与运维参数仍需按项目确认。

## 1. 选型原则

当前项目优先级如下：

1. 正确性、内存安全和可验证性。
2. CPU、内存、启动时间和尾延迟。
3. Ubuntu 上的构建、安装、部署和回滚成本。
4. AI 生成代码的可检查性，以及后期维护成本。
5. 开发时间和 token 成本。

项目不因赶时间而退回弱类型、隐式行为多或难以验证的技术方案。一个项目原则上只保留一门后端主语言。

## 2. 后端默认：Rust

除明确例外外，所有后端逻辑默认使用 Rust：

- A 类服务器 Web 的 HTTP/API、任务、网关和后台服务。
- B 类本地应用的 CLI、后台进程、本地服务和业务核心。
- B 类需要 GUI 时，使用 Rust 作为 Tauri 本地后端。

Rust 用于换取更严格的类型约束、内存安全、并发安全和可预测资源占用。AI 可以承担更多编译迭代，但不能代替规格、测试和人工审查。

### 允许的例外

| 语言 | 触发条件 | 边界要求 |
|---|---|---|
| Python | AI、数据分析、科学计算，或关键库没有可接受的 Rust 绑定 | 作为独立任务或 sidecar，不成为默认 Web/常驻后端 |
| Go | 只用于低风险辅助工具，且 Rust 明显不适合 | 必须记录为何不采用 Rust，不得作为主后端 |
| Java | 必须接入既有 JVM/企业系统或不可替代的企业组件 | 明确接口和运行边界，不扩散为新主语言 |

例外不是永久规则。技术条件变化后应重新评估。

## 3. Rust 安全基线

默认安全要求：

- 普通应用 crate 使用 `#![forbid(unsafe_code)]`。
- 确需 `unsafe` 时，隔离到最小模块或独立 crate，并写明安全不变量、调用前提和 `SAFETY` 注释。
- 禁止用 `unsafe`、强制转换或复杂生命周期技巧掩盖建模错误。
- 优先简单所有权和具体类型，不为“看起来高级”提前引入泛型、trait 对象、宏或异步复杂度。
- 生产路径不得用 `unwrap`/`expect` 处理来自用户、网络、文件或数据库的可恢复错误。
- 异步代码不得执行阻塞 I/O；必要时使用专用阻塞线程池。
- SQL 使用参数化查询；尽量使用编译期检查。
- 固定 Rust toolchain 和 `Cargo.lock`，构建使用 `--locked`。
- 使用 `cargo fmt`、`cargo clippy`、`cargo test`、`cargo audit` 和 `cargo deny` 作为基础门禁。
- 涉及 `unsafe`、并发或不变量时，按风险增加 Miri、属性测试和模糊测试。

详细规则和 Anneal 的适用范围见[Rust 安全与 Anneal](rust-safety.md)。

## 4. 前端默认：React 技术栈

除项目明确例外外，前端默认使用：

> React + TypeScript + Vite + Tailwind CSS + shadcn/ui

默认视觉系统采用[轻量 B2B SaaS Dashboard](ui-style.md)，统一使用其中的色彩、布局、组件和动效 tokens。

补充基线：

- 多页面使用 React Router。
- 服务端状态使用 TanStack Query。
- 表单使用 React Hook Form + Zod。
- 图标使用 lucide-react。
- 测试使用 Vitest、React Testing Library 和 Playwright。
- 格式和 lint 使用 Biome，死代码与无用依赖使用 Knip。
- B 类本地 GUI 使用 Tauri + Rust + React。

shadcn/ui 组件源码进入项目仓库，必须统一维护和审查，不能把复制后的组件当成不可修改的黑盒，也不能在多个页面重复复制相同组件。

完整视觉、性能和测试规则见[React 前端规范](frontend-react.md)。

## 5. 数据库参考

### A 类服务器 Web

默认使用 PostgreSQL + SQLx：

- 事务、约束、并发和复杂查询能力完整。
- 静态 SQL 使用 `query!`/`query_as!` 编译期检查。
- 提交 `.sqlx/` 离线元数据，支持无数据库编译。
- 数据库迁移使用 SQLx migrations 并纳入版本控制。
- CI 必须在真实 PostgreSQL 上执行迁移和集成测试。
- 动态 SQL 使用 `QueryBuilder` 并增加真实数据库测试，不能声称具备完整编译期检查。
- 复杂 SQL 必须可审查，不能由 ORM 隐藏关键性能和约束。

MySQL/MariaDB 只用于维护既有系统或托管平台强制要求，不作为新项目默认。

### B 类纯本地应用

默认推荐 SQLite：

- 适合单机、单用户、离线和本地配置数据。
- 优先使用 `sqlx` 统一数据库访问和迁移方式。
- 必须明确数据库文件位置、备份、升级迁移和损坏恢复。

如果本地应用需要多用户、多节点或集中并发访问，应重新评估为服务器 Web，而不是共享 SQLite。

完整查询、迁移、离线模式和事务规则见[PostgreSQL 与 SQLx 数据层规范](database-postgres.md)。

### 其他数据组件

- Redis：只有缓存、锁或队列收益可测量时引入。
- OpenSearch/Elasticsearch：用于搜索，不替代事务数据库。
- ClickHouse 等分析数据库：用于分析负载，不用于普通业务主数据。

## 6. Rust 基础参考栈

| 能力 | 默认参考 | 采用其他方案的条件 |
|---|---|---|
| 异步运行时 | Tokio | 已有兼容运行时或平台约束 |
| HTTP/路由 | Axum | 基准测试证明 Actix Web 更适合且团队能维护 |
| 中间件 | Tower / tower-http | 与所选 HTTP 框架保持一致 |
| 序列化 | Serde | 平台协议有明确替代 |
| 数据校验 | Garde、Validator 或类型化构造器 | 优先让非法状态无法构造 |
| 配置 | Serde + Envy，或多层配置使用 Figment/Config | 项目只选一种，启动时 Fail-Fast |
| 错误 | `thiserror` | 应用边界可使用 `anyhow` 汇总上下文 |
| PostgreSQL/SQLite | SQLx，静态查询编译期检查 | Diesel/ORM 属于项目例外，需记录理由 |
| 迁移 | SQLx migrations | 其他迁移工具需明确批准，不混用 |
| API 文档 | OpenAPI + `utoipa`/`aide` | 内部 RPC 可评估 gRPC/Connect |
| 日志与追踪 | `tracing` + `tracing-subscriber` | 统一接入 OpenTelemetry 时从其标准 |
| 安全测试 | Miri、Proptest、cargo-fuzz | 按 unsafe 和并发风险启用 |
| 未使用依赖 | `cargo machete` | 生成或平台专用依赖需显式说明 |
| 架构防腐 | Clippy `too_many_lines` + 仓库检查脚本 | 按项目调整但不得关闭 |

具体框架和库必须记录在项目画像中，不能只存在于 AI 对话里。

## 7. 项目必须记录

每个项目至少记录：

- 是否使用 Rust 默认栈，以及非 Rust 例外理由。
- unsafe 是否允许，允许时对应模块和安全不变量。
- 前端渲染方式、语言和框架。
- 初始 JavaScript/CSS、字体和图片预算。
- 数据库、查询方式、迁移工具和备份策略。
- SQLx 编译期查询、`.sqlx` 离线元数据和迁移验证方式。
- 是否启用 Anneal、Miri、属性测试或模糊测试。
- 最终产物、运行时依赖和 Ubuntu 打包方式。
