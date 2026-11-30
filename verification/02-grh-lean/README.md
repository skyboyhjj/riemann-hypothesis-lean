# 02-grh-lean/ — 理解 grh-lean 专区

> 核心工作已从「验证」转到「理解」。本目录承载对短版 [lsernau/grh-lean](https://github.com/lsernau/grh-lean) 的逐层读解与算据。

## 锁定 SHA（读解锚点）

- 仓库：https://github.com/lsernau/grh-lean
- 锁定 commit：`72fead102f663d5c7a407964a13dc0cf9d977207`（HEAD = main，2026-11-30 实测）

所有读解一律锚定此 SHA，不随上游漂移。上游更新时，重新锁新 SHA 并注明。

## 接入原则（三条铁律下的选择）

1. **不接源码**：grh-lean 源码不 fork / 不 submodule / 不 vendor 进本仓库，只锁 SHA + 链接上游。
2. **`src/` 与 `main` 不碰**：本目录只放读解与算据，与根目录 `src/`（原版 175,187 模块）互不相干。
3. **可追溯**：每份读解头部标注「读的是 grh-lean @ <SHA>」。

## 为什么读 grh-lean

| 对象 | 体量 | 角色 |
|------|------|------|
| 原版 `riemann-hypothesis-lean` | 175,187 模块 / 47.7 万行 | 验证侧（已终态） |
| 短版 `grh-lean` | 794 模块 / 7.6 万行 | 理解侧主原料（短 220 倍） |

短版把论证压缩到可逐行读的尺度，是「读懂 RH 证明」的入口。

## 目录

| 文件/目录 | 内容 |
|-----------|------|
| `读解_*.md` | grh-lean 各环节的逐层读解（方向 C/D、结构测绘、对照） |
| `verify_*.py` / `*.json` | 可复算脚本与数据 |

## 读解路线（按优先级）

1. **方向 C**：正性替代机制的严格化（当前为 △ 推断，数学攻坚最重）。
2. **方向 D**：Lib 几何定理（Shimura 均匀化 / étale 上同调 / Galois 表示 / Kisin 模）的「名副其实」性。
3. **依赖图测绘**：grh-lean 的 import DAG（对标原版 203 层）。
4. **与原版对照**：794 模块相对 175,187 模块保留了哪些、简化了哪些、为什么。

## 既有读解索引（在 01-readings/）

方向 A / B 读的正是 grh-lean，已归档于 `../01-readings/`，此处建索引而非物理迁移（避免破坏站点与文献表的既有引用）：

- `读解_方向A_上界链与PaleyWiener墙.md`
- `读解_方向B_anyGeometry替代物语义层.md`
