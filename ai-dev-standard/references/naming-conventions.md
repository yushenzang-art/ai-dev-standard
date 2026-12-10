# 命名规范

> 版本：`v0.1`
> 原则：同一层只使用一种风格；文件系统命名必须兼容 Windows、macOS 和 Linux。

## 1. 前端

| 对象 | 规范 | 示例 |
|---|---|---|
| 组件文件名 | kebab-case | `user-card.tsx` |
| 普通 TS/JS 文件和目录 | kebab-case | `use-auth.ts`、`api-client.ts`、`date-utils/` |
| React 组件导出 | PascalCase | `export function UserCard()` |
| 类型、接口和 enum | PascalCase | `type UserProfile`、`enum OrderStatus` |
| 变量和函数 | camelCase | `loadUser`、`createdAt` |
| 布尔值 | `is`、`has`、`can`、`should` 前缀 | `isLoading`、`hasPermission` |
| hooks | `use` 前缀 + camelCase | `useCurrentUser` |
| 常量和环境变量 | UPPER_SNAKE_CASE | `MAX_RETRY_COUNT`、`VITE_API_BASE_URL` |
| 事件处理 | `handle` + 动作 | `handleSubmit`、`handleUserSelect` |

规则：

- 文件使用小写 kebab-case，避免大小写不敏感文件系统产生 Git 幽灵重命名。
- 组件文件使用 kebab-case，但组件本身仍使用 PascalCase。
- 禁止同时出现 `UserCard.tsx` 和 `user-card.tsx` 风格的混用。
- 布尔值禁止命名成 `loading`、`permission` 这类无法看出类型的形式。
- `index.ts` 只用于公开 feature API，不承载大量业务实现。

## 2. Rust

| 对象 | 规范 | 示例 |
|---|---|---|
| 模块文件和目录 | snake_case | `user_service.rs`、`user_profile/` |
| 函数、方法和变量 | snake_case | `load_user`、`created_at` |
| 结构体、enum、trait | PascalCase | `UserProfile`、`OrderStatus` |
| 常量 | UPPER_SNAKE_CASE | `MAX_RETRY_COUNT` |
| 泛型参数 | 简短 PascalCase | `T`、`TError` |
| crate 名 | 小写 snake_case 或 kebab-case | `user_service`、`user-service` |

crate 名遵循 Cargo 生态实际约定；跨 crate 引用时记录 package 与 crate identifier 的差异。

## 3. 数据库

| 对象 | 规范 | 示例 |
|---|---|---|
| 表名 | 小写复数 snake_case | `users`、`order_items` |
| 字段名 | 小写 snake_case | `created_at`、`display_name` |
| 主键 | `id` | `users.id` |
| 外键 | `<单数实体>_id` | `user_id`、`order_id` |
| 唯一约束 | `uq_<table>_<columns>` | `uq_users_email` |
| 普通索引 | `idx_<table>_<columns>` | `idx_users_created_at` |
| 外键约束 | `fk_<table>_<target>` | `fk_orders_users` |
| 检查约束 | `ck_<table>_<rule>` | `ck_orders_total_nonnegative` |

- 表名只使用一种单复数策略；全项目固定为复数。
- 禁止使用数据库保留字作为对象名。
- JSONB 字段使用能表达业务含义的名词，不使用 `data`、`json` 等空泛名称。

## 4. REST API

| 对象 | 规范 | 示例 |
|---|---|---|
| 版本前缀 | `/api/v<major>` | `/api/v1` |
| 资源路径 | kebab-case、名词复数 | `/api/v1/user-profiles` |
| 路径参数 | camelCase | `{userId}` |
| 查询参数 | camelCase | `pageSize`、`createdAfter` |
| JSON 字段 | camelCase | `createdAt`、`displayName` |
| HTTP Header | 标准名称 | `Content-Type`、`Idempotency-Key` |
| 错误码 | UPPER_SNAKE_CASE | `USER_NOT_FOUND` |

- 路径使用 `/users/{userId}`，不使用 `/getUser` 或 `/user_profile`。
- Rust/SQL 的 snake_case 在 API 边界通过 Serde 映射为 camelCase。
- API 字段重命名必须按兼容性变更处理，不能静默改名。

## 5. 环境变量与配置

- 环境变量统一 UPPER_SNAKE_CASE。
- 前端只允许暴露 `VITE_` 前缀的公开配置。
- `VITE_` 配置会进入浏览器产物，禁止存放密钥。
- 后端配置键与结构体字段明确映射，例如 `DATABASE_URL` -> `database_url`。
- 新增环境变量必须同步 `.env.example`。

## 6. 文件和测试命名

- Rust 单元测试通常位于同模块 `tests`；集成测试文件使用 snake_case。
- React 测试文件使用 `<subject>.test.tsx`，subject 为 kebab-case。
- Playwright 测试使用 `<flow>.spec.ts`。
- 迁移文件使用时间戳 + snake_case 描述。
- 禁止 `new.rs`、`old.ts`、`temp.ts`、`final-final.ts` 等无语义名称。

## 7. 评审红线

- 同一功能域混用多种命名风格。
- 仅大小写不同的文件和目录。
- 文件重命名与功能修改混在同一提交。
- API、数据库和代码边界没有显式转换，导致 camelCase/snake_case 泄漏。
