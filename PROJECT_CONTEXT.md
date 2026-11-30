# RH/VERIFY 项目上下文

> 黎曼猜想（Riemann Hypothesis）Lean 证明的**第三方复现与验证**，核心已从「验证」转入「理解」。
> 新会话打开本仓库时先读本文件；工作区根目录另有 `AGENTS.md`（精简版）与 `START.md`（启动引导）。

## 1. 项目概述

仓库 fork 自 [CocoSgt/riemann-hypothesis-lean](https://github.com/CocoSgt/riemann-hypothesis-lean)（上游 = Alpöge × Claude 的证明，175,187 模块 / 47.7 万行）。

- 仓库：[skyboyhjj/riemann-hypothesis-lean](https://github.com/skyboyhjj/riemann-hypothesis-lean)
- 验证站点：<https://skyboyhjj.github.io/riemann-hypothesis-lean/>
- 上游 `main` SHA：`7cbf7a0c32fca1badf05931879a37c3f8a2b03b4`
- 理解对象：短版 [lsernau/grh-lean](https://github.com/lsernau/grh-lean) @ `72fead102f663d5c7a407964a13dc0cf9d977207`（794 模块 / 7.6 万行，短 220 倍）

两条主线：

| 主线 | 对象 | 状态 |
|------|------|------|
| 验证侧 | 原版 175,187 模块 | **已终态** |
| 理解侧 | 短版 grh-lean | 进行中 |

核心问题：**复现答「验不验得过」，读解答「懂不懂得了」**。验证侧已收官，理解侧围绕 grh-lean 逐层读解。

## 2. 三条铁律（违反即中止）

1. **`main` 永不提交**，恒等于上游 SHA `7cbf7a0c…`。若不等就 `git reset --hard` 回上游。
2. **一切自撰材料**（读解 / 附录 / 脚本 / 规划 / artifact）都在 `custom` 分支的 `verification/` 下。
3. **`src/` 永不改动**（任何分支都不碰）——一改，哈希变，「复现前提」就塌了。

验证这三条（一条命令）：

```bash
git ls-remote --heads https://github.com/skyboyhjj/riemann-hypothesis-lean.git   # main 应 = 7cbf7a0c
git ls-remote --heads https://github.com/CocoSgt/riemann-hypothesis-lean.git      # 两侧 main SHA 应相同
git diff main custom -- src/                                                      # 应为空
```

## 3. 关键文件

| 文件 | 用途 |
|------|------|
| `verification/README.md` | 三条铁律 + 目录结构 + 核心结论 + 隐私红线 |
| `verification/01-readings/` | 读解：对证明各环节的逐层核验结论 |
| `verification/02-grh-lean/README.md` | 理解专区：锁定 grh-lean SHA + 读解路线 |
| `verification/04-scripts/` | 可复算脚本（Lean 审计 + leanchecker 重放 + grh-lean 算据） |
| `verification/09-knowhow/` | 方法论与经验沉淀 |
| `README.md` | 根 README，已加「本仓库有两部分」（镜像区 / 自撰区） |
| 工作区 `AGENTS.md` | 精简版项目上下文（自动加载的工作区规则） |
| 工作区 `START.md` | 启动引导 |
| 工作区 `方案_GitHub集中管理_双轨分支版.md` | 完整双轨分支方案（阶段 0–6） |

> 站点源在工作区 `E:\00-TRAEWK10-GRH\site\`，走 `gh-pages` 分支部署，不在 `custom`。

## 4. 目录结构（verification/）

| 目录 | 内容 |
|------|------|
| `01-readings/` | 读解文档（读解_* / 综述_* / 文献跟踪表） |
| `02-grh-lean/` | **理解 grh-lean 专区**（新增，锁 SHA `72fead10`） |
| `04-scripts/` | 可复算脚本 + 算据汇编 + 数据文件 |
| `09-knowhow/` | 方法论 / SOP / 复盘 |

## 5. 分支管理

| 分支 | 内容 | 规则 |
|------|------|------|
| `main` | 上游镜像 | **永不提交**，恒 = `7cbf7a0c` |
| `custom` | 自撰材料（默认分支） | 只加 `verification/` 与 `PROJECT_CONTEXT.md`，不碰 `src/` |
| `gh-pages` | 验证站点 | 从工作区 `site/` 复制部署 |

## 6. 核心结论

### 验证侧（已终态）

| 层 | 结论 |
|----|------|
| 全量编译 | 175,187 模块（5,927 + 169,260）0 错误，61.54h |
| 公理审计 | 五终定理仅依赖 `propext` / `Classical.choice` / `Quot.sound` |
| 语句审计 | `RiemannHypothesis` ≡ `RiemannZetaZerosOnLine` → 所证即 RH |
| 内核重放 | leanchecker 30/30 通过 |
| 双机交叉 | 14/14 逐字节一致 |
| 定义层 | `anyGeometry` 恒真且在链上；真实几何 `IsGeoOf` 从不进链（**本项目相对内核检查的增量价值**） |

### 理解侧（进行中）

| 方向 | 结论 | 状态 |
|------|------|------|
| A 上界链 vs Paley–Wiener | 同一临界线 c=1/2 的两条路 | ✓ |
| B anyGeometry 替代物语义层 | 短版 New/ 无恒真占位替代，真实几何进链 | ✓ |
| C 正性替代严格化 | 当前 △ 推断 | 待做（最重） |
| D Lib 几何定理名副其实性 | 未逐行审 | 待做 |

另有「leanprover 社区可读化仓库」读解（上万个 PR 把 grh-lean 清理成 Mathlib 风格）。

## 7. 部署（gh-pages）

站点源在工作区 `site/`，PowerShell 部署：

```powershell
cd E:\00-TRAEWK10-GRH\riemann-hypothesis-lean
if (Test-Path _ghpages_tmp) { git worktree remove _ghpages_tmp --force }
git worktree add _ghpages_tmp gh-pages
Copy-Item E:\00-TRAEWK10-GRH\site\* _ghpages_tmp -Recurse -Force
cd _ghpages_tmp; git add -A; git commit -m "..."; git push origin gh-pages; cd ..
git worktree remove _ghpages_tmp --force
```

删除被合并页面时，`site/` 源文件与 gh-pages 上要**同步删**（`Copy-Item` 不删多余文件）。

## 8. 版本控制约定

- 提交信息中文，一句话说清改了什么；前缀 `docs(verification):` / `feat(verification):` / `fix(verification):` / `chore(verification):`。
- 提交前确认：不在 `main` 上、`git diff main -- src/` 为空。
- 站点版本号在 footer（数据版本），改站点内容时同步 `changelog.html` 与版本号。
- 隐私红线：产物只写 `IP47 / IP121` 代号，不落真实 IP、城市、云厂商实例规格串。

## 9. 待办 / 已完成 工作流

- 新任务 → 先加入 **待办**。
- 完成 → 移入 **已完成**，标注编号与产出文件。
- 读解新增时同步：读解文档入 `01-readings/` 或 `02-grh-lean/` → 更新文献表 → 更新站点读解日志 → 登记 changelog。

## 10. 待办

1. **方向 C**：正性替代机制的严格化（数学攻坚，最重）。
2. **方向 D**：Lib 几何定理（Shimura 均匀化 / étale 上同调 / Galois 表示 / Kisin 模）的「名副其实」性。
3. **依赖图测绘**：grh-lean 的 import DAG（对标原版 203 层）。
4. **与原版对照**：794 模块相对 175,187 模块保留/简化了什么、为什么。
5. 文献表 §6 前 6 个琐碎核对缺口（卷页号等）。

## 11. 已完成（里程碑）

1. 建 `custom` 分支 + `verification/` 骨架，改根 README「两区说明」+ 改默认分支为 `custom`。
2. 全量编译验证收官（175,187 模块 0 错误 61.54h）+ 公理/语句/内核重放审计。
3. 双机交叉 14/14 逐字节一致。
4. 定义层发现 `anyGeometry` 恒真占位（增量价值）。
5. 站点建设：12 页 → 7 页精炼，验证侧合并为「验证档案」，开放问题独立清单。
6. 读解方向 A（上界链 vs Paley–Wiener）✓、方向 B（anyGeometry 替代物语义层）✓。
7. leanprover 社区可读化仓库读解 + 三件套归档（读解 / 算据汇编 / 脚本+repo.json）。
8. 新增 `02-grh-lean/` 理解专区，锁定 grh-lean SHA `72fead10`。
