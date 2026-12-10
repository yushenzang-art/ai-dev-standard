# 架构防腐红线

> 版本：`v0.1`
> 目标：限制 AI 修改的爆炸半径，防止后期出现巨型文件、跨域耦合、重复实现和架构反复横跳。

## 1. 文件与函数体积

手工维护的生产源码默认限制：

| 对象 | 默认上限 | 计数方式 |
|---|---:|---|
| 单个源码文件 | 300 行 | 物理行 |
| 单个函数、方法或 React 组件 | 60 行 | 非空且非纯注释行 |

适用范围：

- Rust：`.rs`
- TypeScript/JavaScript：`.ts`、`.tsx`、`.js`、`.jsx`
- Python：`.py`
- Go：`.go`

默认豁免：

- 生成代码。
- 数据库迁移。
- vendor 和第三方源码。
- lockfile。
- 大型测试 fixture、快照和纯数据文件。
- 类型声明和协议生成文件。

超过红线时：

1. 禁止继续向该文件追加新功能。
2. 先提出按职责拆分的方案。
3. 拆分不得改变业务行为，并应保持测试通过。
4. 无法立即拆分时，记录技术债和拆分计划，不能静默豁免。

行数不是架构目标。优先按职责和内聚性拆分，禁止为了满足数字制造无意义的小函数。

## 2. 业务域目录

默认采用 feature-based 结构，把同一业务域的入口、状态、类型、服务和 UI 放在一起。

React 示例：

```text
src/
├── app/
├── features/
│   ├── auth/
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── api/
│   │   ├── types.ts
│   │   └── index.ts
│   └── billing/
└── shared/
    ├── ui/
    ├── lib/
    └── types/
```

Rust 示例：

```text
src/
├── app/
├── features/
│   ├── auth/
│   │   ├── mod.rs
│   │   ├── api.rs
│   │   ├── service.rs
│   │   ├── repository.rs
│   │   ├── model.rs
│   │   └── error.rs
│   └── billing/
└── shared/
```

规则：

- 一个业务域只能通过明确 public API 暴露能力。
- React feature 使用受限 `index.ts` 导出，其他 feature 禁止深入导入其内部文件。
- Rust feature 使用 `mod.rs` 或 crate 边界限制可见性。
- `shared/` 只接收至少两个业务域稳定复用且无业务语义的内容。
- `shared/` 不是杂物间，不得把尚未归类的代码先塞进去。
- 删除业务功能时，应能整体删除对应 feature 目录。

## 3. 依赖方向

允许的主要依赖方向：

```text
app/entrypoint -> features -> shared
feature API -> feature service -> feature repository
```

禁止：

- shared 反向依赖具体 feature。
- 一个 feature 深度导入另一个 feature 的内部文件。
- UI 组件直接访问数据库。
- repository 层调用 HTTP 处理或 UI。
- 跨域共享可变全局状态。
- 创建循环依赖。

跨域协作通过公开 API、领域事件或明确应用服务完成。

## 4. 重复实现控制

创建新的工具函数、类型、组件变体或请求封装前，必须：

1. 使用代码搜索检查现有实现。
2. 检查 `shared/`、当前 feature 和相邻 feature 的 public API。
3. 确认现有实现不能安全扩展。
4. 在变更说明中记录复用或新建的原因。

默认策略：

- 第一次出现时允许局部实现。
- 第二次出现时评估抽象。
- 第三次出现前必须合并或说明不能复用的原因。

禁止为了消除少量巧合重复而创建含糊的万能工具。

## 5. 决策日志

项目根目录维护 `DECISIONS.md`，记录短小的“已决定”和“已放弃”方案：

- 日期。
- 决策。
- 原因。
- 被拒绝方案。
- 何时需要重新评估。

以下情况必须新增决策：

- 引入或替换核心框架。
- 改变分层、跨域边界或公共 API。
- 从默认技术栈切换语言、数据库或状态管理。
- 允许原本禁止的 `unsafe`、ORM、SSR 或额外运行时。
- AI 多次尝试恢复已放弃方案。

高影响、不可逆决策同时创建 `docs/adr/` ADR；`DECISIONS.md` 是快速索引，不替代 ADR。

## 6. 架构变更流程

1. 先写决策条目或 ADR。
2. 明确旧结构、新结构、迁移步骤和回滚方式。
3. 单独分支执行结构迁移。
4. 不把纯结构迁移和新功能混在同一提交。
5. 更新架构文档、项目画像和 `DECISIONS.md`。
6. 运行完整测试和架构检查。

## 7. 自动检查

- 仓库脚本检查手工源码文件行数。
- Rust 启用 `clippy::too_many_lines`，阈值 60。
- React 使用 lint 的 `max-lines` 和函数/组件行数规则。
- 依赖边界优先通过模块可见性、import 规则或独立 crate 实现。
- 无法自动检查时，在代码评审清单中列为人工阻塞项。
