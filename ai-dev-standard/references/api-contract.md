# API 契约与错误处理

> 版本：`v0.1`
> 传输：HTTPS + JSON
> 错误格式：RFC 9457 Problem Details

## 1. 单一契约

所有对外 API 必须由同一份 OpenAPI 契约定义。Rust handler、前端客户端和测试不得各自维护不同版本。

成功响应：

```json
{
  "data": {
    "id": "019..."
  },
  "meta": {}
}
```

- 有响应体的成功结果统一使用 `data`。
- 分页、游标或统计信息放入 `meta`。
- `meta` 没有内容时可以省略。
- `204 No Content` 不返回 JSON body。
- 不在不同接口间混用“直接返回对象”和“data 包装”。

分页示例：

```json
{
  "data": [],
  "meta": {
    "page": 1,
    "pageSize": 50,
    "total": 0
  }
}
```

## 2. 错误格式

错误响应使用 `application/problem+json`，遵循 RFC 9457：

```json
{
  "type": "https://errors.example.com/user-not-found",
  "title": "User not found",
  "status": 404,
  "detail": "No user exists for the supplied ID.",
  "instance": "/api/v1/users/019...",
  "code": "USER_NOT_FOUND",
  "traceId": "4bf92f3577b34da6"
}
```

字段：

| 字段 | 要求 |
|---|---|
| `type` | 稳定错误文档 URI；没有专用 URI 时使用 `about:blank` |
| `title` | 简短、稳定的错误类别 |
| `status` | 与 HTTP 状态码一致 |
| `detail` | 当前请求的安全可读说明 |
| `instance` | 本次请求资源路径 |
| `code` | UPPER_SNAKE_CASE，供客户端程序判断 |
| `traceId` | 服务端追踪 ID |

参数校验可增加 `errors` 数组，但不得改变基础字段。

## 3. HTTP 状态码

- `200 OK`：查询或更新成功。
- `201 Created`：创建成功。
- `204 No Content`：成功但没有响应体。
- `400 Bad Request`：请求格式错误。
- `401 Unauthorized`：未认证或凭据无效。
- `403 Forbidden`：已认证但无权限。
- `404 Not Found`：资源不存在。
- `409 Conflict`：唯一约束、并发版本或业务状态冲突。
- `422 Unprocessable Content`：格式正确但语义校验失败。
- `429 Too Many Requests`：限流。
- `500 Internal Server Error`：未预期服务端错误。
- `503 Service Unavailable`：依赖或服务暂不可用。

禁止所有错误都返回 `200` 再依赖业务码判断。

## 4. 错误泄露边界

客户端错误响应不得包含：

- SQL、表名、字段名和数据库驱动错误。
- 文件系统绝对路径。
- 堆栈、源码行或内部主机名。
- Token、Cookie、密钥和完整请求体。
- 其他用户是否存在等敏感枚举信息。

内部错误只在服务端结构化日志中记录，客户端得到稳定 `code` 和 `traceId`。

## 5. 验证

- `400`：JSON 无法解析、Content-Type 错误、字段类型错误。
- `422`：格式正确但业务约束不满足。
- 校验错误使用稳定字段路径，例如 `email`、`items[0].quantity`。
- 错误 code 在 OpenAPI 中枚举，前后端共享生成类型。

## 6. 认证与授权

- 未登录返回 `401`，不要用 `403` 代替。
- 已登录但权限不足返回 `403`。
- 避免通过 `404` 和 `403` 的差异泄露无权查看资源的存在性。
- 认证中间件不能把底层 token 错误原样返回。

## 7. 幂等与并发

- 可安全重试的创建或支付类接口评估 `Idempotency-Key`。
- 更新操作使用版本号或 `If-Match` 时，冲突返回 `409`。
- 客户端不得无限重试 `4xx` 错误。
- 服务端重试必须有上限、退避和追踪。

## 8. OpenAPI 要求

- OpenAPI 是接口事实来源。
- 所有请求、响应和错误 schema 必须进入契约。
- CI 检查 Rust handler 与 OpenAPI 的契约一致性。
- 前端 API 类型从 OpenAPI 生成，不手写重复接口类型。
- 破坏性变更增加 API major 版本或提供兼容窗口。
- 错误示例和 `application/problem+json` 必须被契约覆盖。

## 9. 禁止项

- 混用 `{ "err": ... }`、`{ "message": ... }`、纯字符串等错误格式。
- 把数据库原始错误传给客户端。
- 同一路径同时接受多种不一致的 JSON 字段命名。
- 未记录契约就修改公共响应字段。
- 用 HTTP 200 表示所有业务失败。
