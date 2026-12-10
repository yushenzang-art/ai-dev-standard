# 机器强制保洁

> 版本：`v0.1`
> 目标：让 AI 产生的临时文件、死代码、无用依赖和格式漂移在提交前被发现。

## 1. 根目录白名单

项目根目录只允许 `.repo-allowlist` 中列出的文件和目录。

默认允许：

- `.gitattributes`
- `.gitignore`
- `.repo-allowlist`
- `DECISIONS.md`
- `PROGRESS.md`
- `README.md`
- `ai-dev-standard/`
- `scripts/`
- `.scratch/`
- 应用仓库后续明确批准的 `Cargo.toml`、`Cargo.lock`、`package.json`、`src/`、`migrations/`、`docs/` 等。

禁止在根目录随手创建：

- `test_api.sh`
- `temp.json`
- `debug.py`
- `check.sql`
- `output.txt`
- 其他一次性脚本、调试数据或临时日志。

临时验证统一放入 `.scratch/`，并确保 `.scratch/` 已加入 `.gitignore`。

## 2. 仓库检查脚本

当前规范仓库提供：

```text
python scripts/check_repository.py
```

检查内容：

- 根目录是否符合允许列表。
- 必需文件是否存在。
- 手工源码是否超过 300 行。
- 是否存在只差大小写的路径冲突。
- 是否存在 Rust `dbg!` 或生产前端 `console.log`。
- Markdown 代码围栏是否成对。
- Markdown 本地链接是否有效。
- 文本文件是否包含行尾空白。

应用仓库可以扩展同一脚本，但不得删除现有检查来让 CI 变绿。

## 3. 前端保洁

默认工具：

| 工具 | 用途 |
|---|---|
| Biome | 格式化、lint 和 import 组织 |
| TypeScript `tsc --noEmit` | 类型检查 |
| Knip | 未使用文件、导出和依赖 |
| Vitest + React Testing Library | 单元和组件测试 |
| Playwright | 核心端到端测试 |

前端基线检查：

```text
biome check .
tsc --noEmit
knip
vitest run
pnpm build
playwright test
```

Knip 发现动态导入、路由或运行时注册的误报时，使用显式配置说明原因，不得直接关闭整个检查。

## 4. Rust 保洁

默认工具：

| 工具 | 用途 |
|---|---|
| `cargo fmt` | 格式 |
| `cargo clippy` | 静态检查和 `too_many_lines` |
| `cargo machete` | 未使用依赖 |
| `cargo audit` | 已知漏洞 |
| `cargo deny` | 许可证、来源和依赖策略 |
| `cargo test` | 测试 |

建议 Clippy 配置：

```toml
# clippy.toml
too-many-lines-threshold = 60
```

```toml
# Cargo.toml
[lints.clippy]
too_many_lines = "warn"
```

项目应在 CI 中把警告升级为失败，并为确有必要的高复杂度函数保留经过审查的最小豁免。

## 5. 生成代码与豁免

生成代码必须满足至少一项：

- 由固定命令生成。
- 生成命令和输入已提交。
- 文件头标记 generated。
- CI 能验证文件没有手工漂移。

禁止手工编辑生成文件。需要修正时修改生成器或输入定义。

文件体积豁免必须有明确理由，不能只添加 lint 忽略注释。

## 6. Cleanup Pass

每完成一个阶段性功能，在开始新功能前执行一次只做清理的独立任务：

1. 从干净 `main` 创建 `chore/cleanup-<topic>` 分支。
2. 检查最近一个功能区间内的重复类型、未使用导入、死代码和多余依赖。
3. 运行 Knip、Clippy、cargo-machete、类型检查、测试和构建。
4. 不改动业务行为。
5. 如发现业务问题，单独记录并另开修复任务。
6. 清理与验证通过后 squash 合并。

清理任务不应由正在实现新功能的同一上下文顺便完成，避免把行为变化和删除混在一起。

## 7. 删除前检查

删除文件、导出或依赖前必须：

- 全文搜索静态引用。
- 检查动态导入、路由、插件注册和配置引用。
- 检查构建产物和运行时加载。
- 确认不是公开 API 或迁移依赖。
- 运行相关测试和完整构建。

Knip 或静态搜索结果只能作为证据，不能单独成为删除生产代码的依据。

## 8. 提交门禁顺序

推荐顺序：

1. 格式和行尾。
2. 根目录与临时文件检查。
3. 类型和静态检查。
4. 未使用文件/导出/依赖。
5. 单元、集成和端到端测试。
6. 生产构建和体积预算。
7. 安全与依赖审计。
8. Git diff 人工检查。

任何一步被跳过时，必须记录原因和未覆盖风险。
