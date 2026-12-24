# 读解：Anthropic × David Jordan 发布量子拓扑 Lean 4 库（"golden library" 工具链）

> 对象：David Jordan 客座博文《Tools for building a golden library for all of mathematics》+ 对应仓库 `formal-math-library/quantum-topology`
> 博文 URL：https://www.anthropic.com/research/tools-for-a-golden-library
> 仓库 URL：https://github.com/formal-math-library/quantum-topology
> 发布：2026-12-23（commit 4934c65，作者 Shayne Longpre，12-23 15:46 UTC / 北京 23:46）
> 读解日期：2026-12-24 · 核实方式：GitHub API（仓库元数据 / commit 详情）+ `git ls-remote` + `raw.githubusercontent` README / audit 全文

## §0 定性 + 一句话结论

**体裁**：量子拓扑学家 David Jordan（与 Anthropic 工程师 Shayne Longpre 等合作）发布的**客座博文 + 开源 Lean 4 库**，提出「golden library」（金库）概念与配套四件套工具链（cataloger / author / referee / auditor），并用它形式化量子拓扑。不是数学论文、不是 Anthropic 官方产品（README 明示 "Not an officially supported Anthropic product"），而是「AI 生成数学可信度」方法论的实践样板 + 一份对外部 AI 数学库的审计披露。

**一句话**：仓库自报 421 个 pinnacle（380 已证，含几何 Langlands 特征零情形的自有 formulation）、1,819 条结果、356,343 个 Lean 文件、约 7,700 万行，仅依赖 `propext`/`Classical.choice`/`Quot.sound` 三条标准公理；博文同时披露对含 **RH、FLT、Hironaka 的 Lean 证明**在内的 11 个 AI 数学库的对抗审计发现 **3,916 处「关键/重大」定义错误（2,037 critical + 1,879 major，未人工确认）**，核心立场——Lean 内核只能保证「某语句被证」，**定义是否名副其实**才是 AI 形式化证明的可信度盲区。

## §1 锁定锚点

| 项 | 值 | 核实 |
| :-- | :-- | :-- |
| 仓库 | `formal-math-library/quantum-topology`（org `formal-math-library`） | ✓ GitHub API |
| HEAD commit | `4934c65b02a1a91fbdcd7ddc4a69bfd1e335ccbf` | ★ `git ls-remote` 实测 |
| commit 作者 | Shayne Longpre（shayne@anthropic.com） | ✓ GitHub API commit 详情 |
| commit 时间 | 2026-12-23T15:46:53Z（北京 12-23 23:46） | ✓ GitHub API |
| pushed_at | 2026-12-23T18:45:22Z | ✓ GitHub API |
| 语言 / 默认分支 | Lean / main | ✓ GitHub API |
| license | Apache-2.0（代码）+ CC BY 4.0（非代码文本） | ✓ GitHub API + README |
| 维护者 | David Jordan + Shayne Longpre | ✓ README |
| 工具链 | Lean 4.33.1（elan），Mathlib pinned v4.33.1 | ◐ README 自报 |
| 仓库规模 | size 1,344,365 KB（git 对象 ≈1.28 GB），stars 22 | ✓ GitHub API |

## §2 独立核实过程（本次实际做的）

1. `git ls-remote` 锁定 HEAD commit SHA = `4934c65…`。
2. GitHub API 拉取仓库元数据（size / language / license / default_branch / pushed_at）与 commit `4934c65` 详情（作者 / 时间 / SSH 签名 verified / message "Quantum topology in Lean 4"）。
3. `raw.githubusercontent` 抓取 README.md 全文与 `audit/README.md` 全文，逐项核对规模数字、pinnacle 切分、公理口径、审计表结构。
4. **未**执行 `clone` + 数 `.lean` 行 + `grep axiom`：仓库 git 对象 1.28 GB、356,343 个 Lean 文件、约 7,700 万行，超出本站核验能力（完整 clone 需本地代理且耗时巨大）。规模数字以仓库 README 自报为准，如实标注。

## §3 数字核实表

| 说法 | 值 | 分级 | 依据 |
| :-- | :-- | :-- | :-- |
| 总结果数 | 1,819（proved results） | ◐ README 自报 | 未 clone 数 |
| pinnacle 数 | 421 | ◐ README 自报 | — |
| pinnacle 细分 | 380 已证（含几何 Langlands char 0 自有 formulation）+ 34 只陈述猜想 + 5「Lean 与我们的读法矛盾」+ 1 开放 + 1 未证 | ◐ README 自报 | 算术自洽 380+34+5+1+1=421 |
| 未证猜想 | 58 conjectures stated without proof | ◐ README 自报 | — |
| Lean 文件数 | 356,343 | ◐ README 自报 | 与博客 356,248 差 95（口径差异，见 §4） |
| 总行数 | 77 million lines | ◐ README 自报 | 未 clone 数 |
| 公理 | 仅 `propext`/`Classical.choice`/`Quot.sound`，不声明 axiom、不用 `native_decide` | ◐ README 自报 | 未 clone `grep axiom` |
| 审计（本库 known-faults） | 94 minor + 4 major（与源差异，库明示）+ 34 溯源到文献 | ◐ audit/README 自报 | — |
| Lean 矛盾声称 | 44 条已发表声称/猜想被 Lean 反驳其「形式读法」 | ◐ README 自报 | 库明示「不主张作者错」 |
| 跨 11 库审计错误数 | 3,916（2,037 critical + 1,879 major） | ◐ 博文自报 | 未独立坐实（涉及外部库） |

## §4 边界（必须保留）

1. **规模数字未独立坐实**：356,343 文件 / 7,700 万行 / 1,819 结果 / 421 pinnacle / 仅三公理，均为仓库 README 自报；本站未 `clone` 数 `.lean` 行、未 `grep axiom`（仓库 1.28 GB 对象，超核验能力）。数字口径标注「仓库 README 自报」。
2. **博客与 README 两处口径差异**：① 文件数博客 356,248 vs README 356,343（差 95，应为写作快照滞后）；② pinnacle 切分博客「385 landmark 定理 + 36 高调猜想」vs README「380 已证 + 34 猜想 + 5 矛盾 + 1 开放 + 1 未证」，是两种不同切分维度，非矛盾但不可混用。以 README 为最新。
3. **「3,916 处错误」非本库数字**：是博文对 **11 个外部库**（OpenAI、AxiomMath Stacks、DeepMind formal-papers、Math Inc.、Tau Ceti、Prove2Me、Meta Atlas、FLT/RH/Hironaka 的 Lean 证明等）对抗审计的总和，且原文明示「已被工具标记为疑似与文献不符，**尚未经人工确认**」。本站未独立复算该审计。
4. **审查状态自陈**：数学家人工审计了**部分**，**无人 referee 证明**，多数审计由 AI 完成；AI 判断会漏错。
5. **非官方产品**：README 首行即 "Not an officially supported Anthropic product"，不接受外部 PR（当前）。
6. **几何 Langlands 是「自有 formulation」**：README 明确 "in a formulation of our own"，即「证了什么」的边界由作者自定，与本站「陈述语义」关切同构。

## §5 判定

| 结论 | 分级 |
| :-- | :-- |
| 仓库存在、commit `4934c65`、作者/时间/license/规模元数据 | ★ 独立坐实（git ls-remote + GitHub API） |
| 421 pinnacle / 1,819 结果 / 356,343 文件 / 7,700 万行 / 仅三公理 | ◐ 仓库 README 自报，未 clone 复算 |
| 跨 11 库审计 3,916 处错误（含 RH） | ◐ 博文自报，未独立坐实、未人工确认 |
| 「定义是否名副其实」为 AI 形式化核心盲区 | ◐ 方法论论断（本站长期主张一致，但非数学定理） |

## §6 与 RH/VERIFY 的关系

- **直接点名 RH**：博文把「RH 的 Lean 证明」列入被对抗审计标记出疑似错误的 11 库之列。这**不构成**对 RH 证明「有洞」的指控（原文明确 "have not yet been confirmed by human inspection"，且库对自家 audit 一贯声明「不主张作者错」），但它是本站「陈述语义是否名副其实」核心关切的一次第三方呼应，属**争议动态**而非定论。
- **工具链版本交叉印证**：该库锁定 Lean 4.33.1 + Mathlib v4.33.1，与本站复现前提完全一致，可作为「4.33.1 是当前 AI 数学形式化的共同基线」的旁证。
- **公理纪律口径一致**：该库「不声明 axiom、不用 native_decide、仅三标准公理」的纪律，与本站对 RH/GRH 证明的公理审计口径（`#print axioms` 仅三公理）一致，佐证「三公理」是主流 AI 形式化的公共底线。
- **不改变既有定论**：本条不改变本站对 11-20 主线 RH/GRH 证明的既有判定，仅作为「定义层/语义层」争议的最新外部信号记录。
