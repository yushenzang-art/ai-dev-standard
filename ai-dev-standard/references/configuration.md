# 配置与启动校验

> 版本：`v0.1`
> 目标：所有配置在启动边界集中读取、类型化、校验和脱敏。

## 1. 集中配置模块

- 业务模块禁止直接读取环境变量。
- Rust 后端只在 `config` 模块读取环境变量、配置文件或密钥。
- React 只在 `app/config.ts` 或等价边界读取 `import.meta.env`。
- Tauri 本地应用通过受控配置模块读取环境、配置文件和命令行参数。

推荐 Rust：

- 环境变量为主：`serde` + `envy`。
- 多层配置文件：`figment` 或 `config`，项目只选一种。
- 校验失败时输出字段名和原因，不输出 secret 值。

推荐 React：

- 使用 Zod 校验 `import.meta.env`。
- 只暴露 `VITE_` 前缀的公开配置。
- 前端构建时缺失必填配置直接失败。

## 2. 配置分类

每个配置必须标记：

| 分类 | 示例 | 是否可进入前端 |
|---|---|---|
| 公开配置 | API 地址、应用名称 | 可 |
| 内部非敏感配置 | 端口、超时、日志级别 | 否 |
| Secret | 数据库密码、令牌、私钥 | 绝对禁止 |
| 文件引用 | 证书路径、挂载路径 | 否 |

## 3. Fail-Fast

- 启动时一次性读取全部必填配置。
- 缺失、格式错误或范围错误时立即失败。
- 不允许运行到首次使用时才因配置崩溃。
- 可选配置必须有显式默认值和安全范围。
- 生产环境禁止回退到开发默认 secret。

## 4. 环境隔离

- development、test、production 使用不同配置来源。
- `.env` 只用于本地，不提交真实值。
- `.env.example` 必须包含字段名、是否必填、说明和安全的示例值。
- 生产配置由部署平台、secret manager 或受控环境注入。
- 测试不得读取真实生产 secret。

## 5. `.env.example`

新增或删除配置时必须同步 `.env.example`。

示例：

```dotenv
# Required. PostgreSQL connection string. Never commit real credentials.
DATABASE_URL=postgres://app:password@localhost:5432/app

# Required. Server bind address.
APP_BIND_ADDRESS=127.0.0.1:8080

# Optional. One of: trace, debug, info, warn, error.
RUST_LOG=info
```

前端示例只能放公开值：

```dotenv
# Required. Public API base URL. Do not place secrets in VITE_ variables.
VITE_API_BASE_URL=http://localhost:8080/api/v1
```

## 6. 脱敏

- Secret 类型默认不实现可直接打印的 Debug。
- 日志中显示 `***redacted***` 或完全不显示。
- 配置启动摘要使用 allowlist 字段，不整对象序列化。
- 错误信息不得包含连接串中的密码。

## 7. 变更流程

1. 更新配置结构体和校验。
2. 更新 `.env.example`。
3. 更新项目画像和部署说明。
4. 增加缺失、非法和有效配置测试。
5. 更新 secret、部署平台和回滚步骤。

## 8. 禁止项

- 在 feature、service 或 repository 中直接读取环境变量。
- 把 secret 放进 `VITE_` 配置。
- 缺失必填配置时使用空字符串继续启动。
- 把完整配置对象写入日志。
- 新增环境变量但不更新 `.env.example` 和部署文档。
