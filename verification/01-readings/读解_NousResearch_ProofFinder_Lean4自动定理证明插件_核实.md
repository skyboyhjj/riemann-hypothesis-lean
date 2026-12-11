# 读解：Nous Research「Proof Finder」Lean 4 自动定理证明插件核实

> 核实对象：news.html 2026-12-10 收录的 Nous Research Proof Finder 动态（用户只选第①条，严守 24 小时窗口）
> 核实方式：GitHub REST API 实测仓库元数据 + 读两个仓库 `README.md` 原文（raw），不 clone
> 核实日期：2026-12-11

## 锁定锚点

### 插件仓库

| 字段 | 值 | 来源 |
|------|----|------|
| 仓库 | [NousResearch/proof-finder](https://github.com/NousResearch/proof-finder) | GitHub API 搜索 `proof-finder org:NousResearch` |
| 描述 | Autonomous Lean 4 theorem proving, counterexample disproof, and multi-kernel verification plugin for Hermes Agent | GitHub API |
| 许可证 | MIT | GitHub API |
| 主语言 | Python | GitHub API |
| 默认分支 | `main` | GitHub API |
| 最新 commit | `fed1efe2537010f8a50c6b71565f850816c7f023` | GitHub API（`commits/main`） |
| commit 信息 | Declare requires_hermes >=1.0.0 in plugin.yaml | GitHub API |
| committer 时间 | 2026-12-10T19:36:04Z（北京 12-11 03:36） | GitHub API |
| 仓库创建时间 | 2026-12-02T23:21:42Z | GitHub API |
| topics | ai-agents / formal-verification / hermes-agent / lean4 / mathlib / theorem-proving | GitHub API |

### 配套结果仓库

| 字段 | 值 | 来源 |
|------|----|------|
| 仓库 | [NousResearch/math-and-science](https://github.com/NousResearch/math-and-science) | proof-finder README 指向 |
| 描述 | Math and science results from Nous Research | GitHub API |
| 许可证 | MIT | GitHub API |
| 主语言 | Lean | GitHub API |
| 最新 commit | `37014c85289b06c448eabad5d7d0b00dadfdbc60` | GitHub API（`commits/main`） |
| commit 信息 | Publish certified primal-dual Clifford+T phase-polynomial bounds paper and 6 Lean 4 workspaces | GitHub API |
| committer 时间 | 2026-12-10T20:30:33Z（北京 12-11 04:30） | GitHub API |
| 结果数 | **11 个**（README「Results」按 Nov 30–Dec 10 分日列出） | README raw 逐条数 |

## 核实过程

### 1. 仓库定位 ✓

GitHub API 搜索 `proof-finder org:NousResearch` 命中唯一公开仓库 `NousResearch/proof-finder`（非 hermes-agent 主仓内的子目录，而是独立仓库）。描述确认为「Autonomous Lean 4 theorem proving, counterexample disproof, and multi-kernel verification plugin for Hermes Agent」。

proof-finder README 首段自述：`proof-finder` 是一个 Hermes Agent 插件，用于自主 Lean 4 定理证明、反例证伪、机器验证与对抗式论文写作，配「常驻 warm Lean LSP + SQLite 证明台账 + 多轮 Kanban 战役 + 实时 Desktop UI」。README 指向 `NousResearch/math-and-science` 存放「formal Lean 4 proofs、six-kernel verification receipts、companion papers」。

### 2. 数字核实 —— 「10 篇论文」与实测 11 个结果不符 ⚠️

二手报道（worldnl / tokenpost / aicrier）一致称「十篇论文（ten research papers）」。**实测 math-and-science README 的「Results」表，按日期列出 11 个结果**：

| 日期 | 结果数 | 备注 |
|------|--------|------|
| 2026-12-10 | 1 | Certified Primal–Dual Bounds for Clifford+T（本 commit 新增） |
| 2026-12-08 | 2 | Uniform Exterior-Quotient Instanton Symbols；Unconditional Spread-Bounded Gap-Embedding Barrier |
| 2026-12-07 | 1 | Instanton Symbols for Twelve Exceptional Compact Symmetric Pairs |
| 2026-12-06 | 3 | MSRD dim4；Spectral Turán icosahedron；Spectral Wegner 3/√2 |
| 2026-12-03 | 2 | Gaia DR4 compact-object binaries；Rendezvous k-sets |
| 2026-12-02 | 1 | F₄-Equivariant Instanton Elliptic Symbol Complex |
| 2026-11-30 | 1 | Deterministic L_N[1/2] Integer Factoring under GRH |

合计 **11 个结果**。每个结果目录含 `paper.pdf` + `paper.tex` + Lean 4 形式化（多数含 6-check receipt / Palomar 注册号）。**「10 篇论文」为二手媒体数字，与实测不符，本站以实测 11 个结果为准**（可能媒体统计时点早于 12-10 的 Clifford+T 结果入库）。

### 3. 验证机制 —— 零信任验证链 ✓

proof-finder README「How it works」与「Zero-trust verification」逐句核实：

- `Challenge.lean` 在项目创建时以 **SHA-256 锁定**；
- `proof_submit_lemma` 强制 `lake build` + `#print axioms`（仅标准公理：`propext` / `Classical.choice` / `Quot.sound`）；
- `proof_verify` 跑 `lake comparator`（`plain` 或 `--paranoid`），在隔离 `bubblewrap`（`bwrap`）沙盒内执行；
- 阶段分 P0（起草/锁定）→ A（研究 + 跨模型评审）→ B（批量 Lean 蓝图 + 并行 worker）→ V（门禁：lake build + axioms + comparator）→ C（对抗式 LaTeX 论文 + 评审）。

即：与 RH 证明被「多内核交叉重放 + 断网沙盒复现」核验的方法论**同构**——锁定陈述、限制公理、隔离复现。

### 4. 结果注册 —— 独立机械验证队列 ✓

math-and-science README「Verification & Registries」：形式化 Lean 4 证明提交 **Palomar Registry** 做独立机械验证与公开索引，论文发 **Hexagon**。README 已列出 4 条 Palomar 永久 ID（`PALOMAR-2026-12-10-000030/000040/000041/000043`），并注明「Additional formalizations are in Palomar's verification and registration queue」（其余仍在排队）。

## 判定

动态核心事实经 GitHub API + 两个仓库 README 原文核实**属实**：

1. 插件仓库存在、MIT、Python，最新 commit `fed1efe`（12-10 19:36Z）；
2. 配套结果仓库存在、MIT、Lean，最新 commit `37014c8`（12-10 20:30Z）；
3. 零信任验证链（SHA-256 锁定 + 仅 3 标准公理 + lake comparator + bubblewrap 沙盒）与 README 逐句一致；
4. **结果数为 11 个（实测），非二手报道的「10 篇论文」**，已在条目与 changelog 中如实修正标注。

本站对 11 个数学/科学结果的**数学正确性不背书**：它们是 AI 生成的、经 Lean 内核检查（无 `sorry`）但多数仍处 Palomar 验证队列，人类评审与独立复现尚未完成。

## 与 RH/VERIFY 的关系

Proof Finder 属「Lean 社区重要事件」，与本项目「独立复现 RH 证明」无直接依赖。但其「锁定陈述 → 限制公理 → 隔离复现」的零信任验证方法论，与本项目核验 RH 证明所用的「断网沙盒复现 + PrintAxioms 仅 3 公理 + 多检查器交叉重放」**同构**，可作旁证参考——两者都试图回答同一问题：机器检查「通过」能否保证「名副其实」。这正是本项目「定义层验证」的立足点。
