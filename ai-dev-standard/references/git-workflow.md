# AI 项目 Git 与版本管理规范

> 版本：`v0.1`
> 模式：trunk-based 短分支 + 任务分支高频检查点 + 验证后 squash 合并

## 1. Git 的目标

纯 AI 开发中，Git 主要承担：

- 高频保存可恢复状态。
- 控制一次 AI 变更的爆炸半径。
- 隔离失败实验。
- 审查 AI 实际删改的内容。
- 追踪代码、规范、迁移和 AI 指令的变化。
- 把已验证版本映射到最终产物。

Git 不是自动安全网。未提交的改动、强行覆盖、错误忽略规则和盲目 `git add .` 仍可能造成损失。

新项目在写业务代码前必须确定 Git 托管平台、所有者、仓库名称、远程 URL、本地路径和默认分支。远程仓库尚未创建时，至少先固定最终 URL 和仓库身份，并完成本地仓库初始化。

## 2. 分支模型

### main

`main` 必须保持：

- 可编译。
- 自动检查通过。
- 数据库迁移可执行。
- 前端生产构建成功。
- 能生成可部署或可安装产物。

AI 不得直接在 `main` 上开展跨文件重构、大功能或依赖升级。

### 任务分支

使用短生命周期分支：

```text
feat/<topic>
fix/<topic>
refactor/<topic>
docs/<topic>
experiment/<topic>
chore/<topic>
```

任务分支允许 WIP 检查点。完成后 squash 为少量清晰提交进入 `main`。

### 分支切换

开始任务前：

```text
git status --short
git switch main
git pull --ff-only
git switch -c feat/<topic>
```

没有远程仓库时省略 `git pull`。不得用强推覆盖共享的 `main`。

## 3. 高频检查点

提交频率按“一个可理解的步骤”划分，不按文件数量或时间划分。

推荐检查点：

- 风险改动开始前。
- 测试从红变绿后。
- 一个小功能路径完成并验证后。
- 数据库迁移和对应代码同时可用后。
- 前端页面和核心交互完成并通过构建后。
- AI 连续失败并准备切换思路前。

不建议：

- 代码无法解析时提交到 `main`。
- 把无关功能、格式化和依赖升级混在同一提交。
- 为了让工作区干净而提交来源不明的用户改动。

任务分支可使用：

```text
wip(<scope>): checkpoint before auth refactor
```

进入 `main` 前必须整理成正式类型：

```text
feat(auth): add session refresh
fix(api): reject expired tokens
refactor(db): isolate transaction boundary
perf(query): reduce dashboard latency
test(auth): cover concurrent refresh
docs(ai): clarify checkpoint policy
style(ui): align form spacing
build(rust): pin release profile
ci(deps): add cargo-deny check
chore(repo): update toolchain
revert(api): restore previous pagination contract
```

允许的正式类型：

- `feat`：新功能。
- `fix`：修复缺陷。
- `refactor`：不改变行为的重构。
- `perf`：性能优化。
- `test`：测试变更。
- `docs`：文档和规范。
- `style`：纯格式或样式调整。
- `build`：构建系统、依赖和产物。
- `ci`：CI 和自动检查。
- `chore`：不属于以上类型的维护。
- `revert`：撤销既有提交。

`main` 提交的 scope 应简短、使用 kebab-case，并表达功能域，例如 `auth`、`db`、`ui`、`repo`。描述优先使用一致的英文祈使句。

## 4. 提交内容

- 只暂存明确文件，优先使用 `git add <path>`。
- 禁止无审查执行 `git add .`。
- 提交前查看 `git diff --stat` 和 `git diff`。
- 暂存后再查看 `git diff --cached`。
- 依赖清单和 lockfile 放在同一提交。
- 数据库迁移、对应 SQLx 查询和 `.sqlx/` 元数据保持一致。
- 规范、模板和 `PROGRESS.md` 的同步修改放在同一提交。

必须进入版本控制：

- `Cargo.lock`、前端 lockfile、`rust-toolchain` 文件。
- `.sqlx/` 离线元数据和数据库迁移。
- 项目 `AGENTS.md`、架构文档、ADR、任务规格。
- 可复现构建所需配置。

不得进入版本控制：

- `.env` 和真实密钥。
- 本地 SQLite 数据库和 `-wal`/`-shm` 文件。
- `target/`、`node_modules/`、`dist/`、覆盖率报告。
- 日志、临时文件和本地 worktree。

## 5. AI 提交信息

提交标题使用 Conventional Commits。重要 AI 提交推荐添加 trailer：

```text
feat(auth): add session refresh

AI-Assisted: Codex
Verified: cargo test --workspace --locked; pnpm build
```

`Verified` 只记录实际执行并通过的检查。没有执行时不得写“通过”。

AI 生成的提交信息必须根据真实 diff 生成并接受人工检查，不能只复述用户提示词。

## 6. 失败循环处理

同一问题连续 2 到 3 轮没有改善，或 AI 开始删除测试、扩大修改范围、增加无依据依赖时：

1. 停止继续修改。
2. 执行 `git status --short`。
3. 查看 `git diff --stat`、`git diff` 和 `git log --oneline -5`。
4. 有保留价值的中间结果先提交到任务分支。
5. 无价值时只恢复明确受影响的文件。
6. 新开上下文清晰的任务，并补充复现和验收标准。

安全恢复单个文件：

```text
git restore --source=HEAD -- path/to/file
```

不要默认使用：

```text
git checkout -- .
git reset --hard HEAD
```

这些命令会丢弃整个工作区或索引中的改动，可能包括用户或其他 Agent 的未提交工作。只有用户明确要求、目标路径已核对且没有需要保留的改动时才能使用。

需要保留失败方案时，优先创建实验分支或 worktree，而不是覆盖当前任务。

## 7. Diff 审查重点

提交前重点检查 AI 是否：

- 删除、注释或跳过测试。
- 把错误处理改成 panic、`unwrap`、`expect` 或静默忽略。
- 用 `unsafe`、强制转换或类型技巧绕过编译错误。
- 把业务规则从数据库或类型系统移回散落的条件判断。
- 引入无依据依赖、远程脚本或大体积资源。
- 修改 CI、hooks、部署脚本或权限配置。
- 包含密钥、真实连接串、个人路径或调试日志。
- 产生无关格式化、批量重命名或生成文件噪声。

## 8. 多 Agent 与 worktree

不同 Agent 不得同时修改同一个工作树。

并行任务使用独立 worktree：

```text
git worktree add .worktrees/<topic> -b feat/<topic>
```

规则：

- 一个 worktree 对应一个分支和一个任务。
- 本地 worktree 目录加入 `.gitignore`。
- 每个 worktree 独立运行格式、测试和数据库迁移。
- 合并前先同步或 rebase 最新 `main`，确认迁移和 lockfile 冲突。
- Agent 之间不得擅自切换到对方分支或覆盖对方工作区。

## 9. AI 指令与决策管理

以下文件与代码同等管理：

- 根目录和子目录 `AGENTS.md`。
- 项目任务规格和验收标准。
- `docs/adr/` 中的架构决策。
- 根目录 `DECISIONS.md` 中的采用/放弃方案。
- `PROGRESS.md` 或项目变更记录。
- hooks、CI、部署脚本和数据库迁移。

发现 AI 重复犯错时：

1. 新增或修改最小规则。
2. 如果能够自动检查，同步增加 CI/hook。
3. 更新进度或变更记录。
4. 单独提交规范变化，便于回溯。

阶段功能完成后，使用独立 `chore/cleanup-*` 分支执行 Cleanup Pass。清理提交不得夹带新功能或业务行为变化。

## 10. 版本与发布

- 产品版本使用 SemVer：`MAJOR.MINOR.PATCH`。
- Git tag 使用 `vMAJOR.MINOR.PATCH`。
- 只有通过完整验证的 `main` 才能创建发布 tag。
- 已发布 tag 不得移动或覆盖。
- 构建产物记录版本号、Git commit SHA 和校验值。
- 数据库迁移必须在 tag 前验证升级和回滚/前滚方案。
- 草稿规则版本可以保留 `-draft`，不创建正式发布 tag。

## 11. 每日 AI 开发检查表

任务开始：

- [ ] 工作树状态已检查。
- [ ] 当前任务有验收标准。
- [ ] 已创建短分支或 worktree。
- [ ] 大改前已形成可恢复检查点。

任务进行：

- [ ] 每次只完成一个可说明的步骤。
- [ ] 测试通过后形成检查点。
- [ ] AI 连续失败时停止并缩小问题。

合并前：

- [ ] 已查看完整 diff。
- [ ] 没有密钥、数据库文件或构建产物。
- [ ] 格式、类型、测试、构建和数据库检查通过。
- [ ] `PROGRESS.md` 和规范已同步。
- [ ] 提交信息与实际变更一致。
- [ ] 合并到 `main` 后仍可构建和发布。
