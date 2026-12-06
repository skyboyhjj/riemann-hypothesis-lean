# 读解：Google DeepMind「Formal Papers」近 3 万篇论文 Lean 4 形式化核实

> 核实对象：news.html 2026-12-06 收录的 DeepMind Formal Papers 动态（自动化跟踪任务，用户只选第①条，忽略中介转述）
> 核实方式：GitHub REST API 实测仓库元数据 + 读 `README.md` 原文（raw），不 clone 42 个分片仓库
> 核实日期：2026-12-06

## 锁定锚点

| 字段 | 值 | 来源 |
|------|----|------|
| 仓库 | [google-deepmind/formal-papers](https://github.com/google-deepmind/formal-papers) | GitHub API |
| 描述 | Open collection of machine-checked mathematical and computer science formalizations in Lean 4 | GitHub API |
| 默认分支 | `main` | GitHub API |
| 最新 commit | `91adefe6461210c45db016e24d90cbff62062886` | GitHub API（`commits/main`） |
| commit 信息 | Add GitHub Pages deploy workflow | GitHub API |
| committer 时间 | 2026-12-05T22:52:02Z（北京 12-06 06:52） | GitHub API |
| 仓库创建时间 | 2026-12-04T17:14:54Z | GitHub API |
| 许可证 | Apache-2.0 | GitHub API |
| 主语言 | Lean | GitHub API |

## 核实过程

### 1. 仓库定位 —— 主仓库 ≠ 论文本体 ✓

README 明确：`formal-papers` 是**单个 Lake 包，只定义共享库 PaperLib，不含形式化论文本身**。论文实际分布在 **42 个** `formal-papers-*` 分片仓库（按出版时期：`formal-papers-2026` … `formal-papers-2000` 单年，`formal-papers-1990s` … `formal-papers-pre1500` 多年，README 逐条列出 42 个链接）。

PaperLib 构建于 Mathlib、TauCeti、cslib、cslib-frontier 之上，README 自述「broader and less curated」。

### 2. megatheorem 机制 —— 私有 axiom 支撑的未证明声明 ✓

README 原文（第 4 段）逐句核实：

> When a paper invokes a well-known theorem whose proof would require substantial missing theory, PaperLib states it as a **megatheorem**: a tagged declaration backed by a **private Lean axiom** (`@[megatheorem]`, with transitive PaperLib dependents tagged `@[megatheorem_corollary]`). Because the backing axiom is visible to Lean's kernel, `lake exe axioms` and `#print axioms` track exact dependencies per paper (recorded automatically in `formalization.yaml`). When a megatheorem is later proved, its axiom is discharged and downstream theorems automatically drop the dependency.

即：引用文献中「缺失大量背景理论」的已知定理时，用 `@[megatheorem]` 标签 + 一条私有 `axiom` 兜底，`formalization.yaml` 自动记录依赖；日后证出即可「放电」（移除该 axiom）。

### 3. Expect Mistakes 声明 ✓

README 明示：形式化、文档、逐篇注释均为 AI 自主生成，**「we expect there to be mistakes」**：

- 证明经 Lean 4 内核检查（无 `sorry`），但**定义与定理陈述仍可能误述、过度简化、特化或偏离原意**；
- megatheorem 声明是「文献结果的未证明形式陈述」，**其误述不会被 proof checking 捕获**，可能影响下游；
- 逐篇 `README.md` 记录翻译歧义（遗漏默认约定、隐式域假设、AI 非形式化→形式化翻译错误），不读作「源论文有错」；
- 若作品存在多版本，可能未形式化最新版。

### 4. 论文总数 —— 未核实，标注第三方计数

README **未列论文总数**。二手报道数字不一致：

| 来源 | 数字 | 口径 |
|------|------|------|
| i10x.ai | 27,939 篇（42 仓库） | 自称数文件 |
| officechai | ≈27,940 | 转述 |
| fourweekmba | 27,940 | 自称计数 |

本站**未独立逐仓计数**（42 个分片仓库逐个遍历代价过高、且主仓库本身 1.2 GB）。故条目采用「近 2.8 万篇」，并标注「README 未列总数，数字引自第三方报道」。

## 判定

动态核心事实经 GitHub API + README 原文核实**属实**：
1. 仓库存在、Apache-2.0、Lean 4，创建于 12-04、最新 commit 12-05（北京 12-06 06:52）；
2. 定位准确：主仓库只含 PaperLib 共享库，论文在 42 个分片仓库；
3. megatheorem = 私有 axiom 支撑的未证明声明，机制描述与 README 逐句一致；
4. 「Expect Mistakes」声明确实存在，且明确承认「证明通过 ≠ 语句名副其实」。

「近 2.8 万篇」为第三方计数，README 无总数，如实标注、不写实测值。

## 与 RH/VERIFY 的关系

megatheorem 机制与本项目「定义层验证」的核心关切**同构**，但对象不同，须严格区分：

| 维度 | Alpöge×Claude RH 证明（本项目） | DeepMind Formal Papers（本次） |
|------|------------------------------|------------------------------|
| 公理兜底 | 争议焦点 `anyGeometry`（方向 A/B）；Sernau 精简版仅 3 标准公理 | 明示 `@[megatheorem]` 私有 axiom 兜底 |
| 机器核验 | 多内核交叉重放通过 | Lean 4 内核检查（无 sorry）通过 |
| 项目自述 | 未明确承认「语句可能误述」 | **主动承认**「Expect Mistakes」+「megatheorem 误述不被捕获」 |
| 本站判定 | 「短版不依赖 anyGeometry」已坐实，原版 (A)/(B) 悬置 | 仅收录为「待观察」动态，不背书 |

意义：DeepMind 以 README 主动声明「**机器核验通过 ≠ 定义/语句名副其实**」——这正是本项目方向 B/C/D 一贯强调、且被部分外部报道回避的边界。Formal Papers 与 RH 证明**是两个独立项目**，前者的诚实披露不构成对后者的任何论断，但可作为「形式化工程应如何声明公理兜底与误述风险」的正面参照。

本站仅收录为「待观察」动态，不背书其 2.8 万篇中任何单篇的正确性。
