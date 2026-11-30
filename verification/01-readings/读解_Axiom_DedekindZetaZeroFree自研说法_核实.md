# 读解：Axiom「自研系统证出 31/32 零自由区」说法核实

> 结论先行：**「自研」混淆了「数学发现」与「形式化验证」。** DedekindZetaZeroFree 是 Cureton–Thorner 论文的 Lean 形式化——数学判断由两位人类数学家做出，Axiom 的贡献是 AI（AxiomProver）生成证明，不是原创数学。

## §0 定性

- 体裁：针对文献表 §3.2 [20] 的定向核实（媒体「自研系统」说法）。
- 一句话结论：零自由区 Re s > 31/32 的数学原创是 Cureton–Thorner；Axiom 做了它的 Lean 形式化。「自研证出」把「形式化」误说成「证出」，把「工具」误归成「发现者」。

## §1 本体卡

| 项 | 值 |
| :-- | :-- |
| 仓库 | AxiomMath/DedekindZetaZeroFree @ `15f9d0d3` |
| 主结果 | `DedekindZetaZeroFree.main`（Theorem 1.1）+ `heckeCorollary`（Corollary 1.2） |
| 公理 | 仅 propext / Quot.sound / Classical.choice，sorry 0 |
| 依赖 | Mathlib + TauCeti + FiniteAbelianGlobalReciprocityv2 |

## §2 证据链

1. **README L5–10**：`This is a Lean formalization of Theorem 1.1 and Corollary 1.2 of [A quasi-Riemann hypothesis...]`；`investigators Dean Cureton and Jesse Thorner directed the research and made the mathematical judgments. AxiomProver generated the proofs and Lean formalization`。
2. **formalization.yaml**：`authors: ["Dean Cureton"]`；`sources` 主来源 = Cureton & Thorner（relationship `formalizes`）；`automation` = AxiomProver（agent）在 investigators 指导下生成证明。
3. **erh-totally-real `lakefile.toml`**：`[[require]] name="dedekind_zeta" git=…/DedekindZetaZeroFree rev=15f9d0d3…`。
4. **import 命中**：`main.lean`、`Lib/Analytic/*`（AbelianDedekindZeta / HalfPlane / HeckeHalfPlane / QuadRayChar / TotientBound）、`New/BrumerStark/*` 等大量模块 import。

## §3 判定

| 结论 | 分级 |
| :-- | :-- |
| 31/32 零自由区的数学原创 = Cureton–Thorner | ★ 严格 |
| Axiom 的实际贡献 = AxiomProver 生成 Lean 形式化 | ★ 严格 |
| [16] 全程依赖 DedekindZetaZeroFree | ★ 严格（lake require + 大量 import） |
| 「自研系统证出」是把「形式化」误作「证出」 | ◐ 中（取决于「自研」的所指） |

## §4 三句话

1. 给读者：31/32 零自由区的数学是 Cureton–Thorner 的，Axiom 做的是 Lean 形式化。
2. 给决策：媒体「自研证出」把「形式化」误作「证出」，Axiom 的强项是 AI 形式化能力，不是这个数学结果的原创。
3. 给后续：这解释了为何 DedekindZetaZeroFree 与 Axiom 其他仓库（erh-totally-real / RamanujanPetersson）同构——都是「AI 形式化已发表数学」的流水线，不是「AI 独立发现」。
