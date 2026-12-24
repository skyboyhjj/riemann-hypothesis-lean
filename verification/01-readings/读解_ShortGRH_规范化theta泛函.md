# 读解：ShortGRH 的「规范化 theta 泛函」

> 对象：TauCeti 源码 `TauCeti/NumberTheory/NumberField/CMField/UnitaryGroup/SpaceOfData/CanonicalTheta.lean`（24,781 字节）及邻近 4 个文件 + `umbrellas/GRH.toml`。
> 抓取：2026-12-24，回原始仓库 main（当次核对 main commit `5006ff29`，ShortGRH STATUS to_sha `acc4df3b`）。
> 本读解只回答「这条 `canonicalTheta` 到底证了什么、凭什么成立、代价是什么」，不判断 ShortGRH 路线整体可行性。

## §0 定性 + 一句话结论

**体裁**：上游 Lean 源码单文件精读（含 Provenance 段与 GRH.toml 对照），非论文读解。

**一句话**：这是 Weil「theta 泛函规范归一化」的形式化实现——用一个**相对规范**（gauge 固定在两个一维符号空间的 `θ₁(±1)` 上）替代绝对规范，靠 Landherr 定理把归一化「搬运」到任意 hermitian 空间，唯一性由**格不变性 + 两元素相差 Γ_V** 这一纯代数机制给出；它真正的收益是把此前 ShortGRH 多处「至相差一相位」的恒等式**钉成精确等式**。附带一个对本项目更要紧的发现：该层代码在 Provenance 段逐条标注源自 `leanprover-community/riemann-hypothesis`（即 Alpöge–Sernau 那条线），与 `GRH.toml` 的「the formal Lean proof is not to be copied」需要分辨着读。

## §1 本体卡

| 项 | 值 |
| :-- | :-- |
| 文件 | `SpaceOfData/CanonicalTheta.lean` |
| 字节 / 抓取 | 24,781 / 2026-12-24 |
| 依赖（public import） | `Landherr`、`SignedSpace`、`SpaceOfData/MovedFrame`、`SpaceOfData/ProductsAndTransport/WeilRep`、`SpaceOfData/RationalInvariance` |
| 主定义 | `TauCeti.WeilData.canonicalTheta`（1 个） |
| 主定理 | `existsUnique_isThetaFunctional_normalized`（存在且唯一） |
| 附带律 | 5 条：transport / moved-frame / vacuum-translate / rank-one / boxProd |
| 性质 | `noncomputable`，经 `.choose` 定义（存在性 + 唯一性保证良定义） |
| 自述对应 | 「which is Weil §5.6 (d)」（见 12-22→12-23 段 PROGRESS） |

## §2 逐条核验

| # | 说法 | 判定 | 依据 |
| :-- | :-- | :-- | :-- |
| 1 | 存在**唯一**的规范化 theta 泛函 | ★ 已核源码 | `CanonicalTheta.lean` L173–211，`∃! θ : W.spaceOfData s →L[ℂ] ℂ, …` |
| 2 | 归一化条件的形式 | ★ | L185–187：`θ(ω_V(g) ϱ(y) vac) = ∏ i, θ₁ (s i) (ϱ(y_i) vac)`，对「把 `Λ_{Σ_s}` 映入 `Λ_V`」的任一 `g` 成立 |
| 3 | 需要的假设 | ★ | L157–165：`E` 含**本原四次**与**本原七次**单位根（`h₄ h₇`）、`ν : 𝔸ᶠ[E]` 满足 `star ν * ν = -1`、`Fintype.card k = 1`（秩一） |
| 4 | 五条律 | ★ | `canonicalTheta_apply_eq_canonicalTheta_dataWeilRep`(L275)、`canonicalTheta_smul`、`canonicalTheta_dataHeisenbergRep_dataVacuum_of_le`、`canonicalTheta_signed_const`(L332)、`canonicalTheta_boxProd`(L348) |
| 5 | 唯一性的证明机制 | ★ | L208–211：存在性由 Landherr 取 `g₀` 搬运；唯一性用 `hom_ext_dataWeilRep`（由 `{ω(g)ϱ(y)vac}` 张成决定）+ `apply_dataWeilRep_eq_of_mapsTo_rationalVectors`（择 `g` 无关） |
| 6 | 「择 `g` 无关」本身是一条独立结果 | ★ | `RationalInvariance.lean`：`g₁, g₂` 均把 `Λ_{V'}` 映入 `Λ_V` ⇒ `θ(ω(g₁)f) = θ(ω(g₂)f)` |
| 7 | 对应 Weil §5.6 (d) | ◐ | 上游 PROGRESS 自述「which is Weil §5.6 (d)」；**未对 Weil 原书正文** |
| 8 | 解除了此前的「至相差一相位」 | ★（口径已核） | 前置 PROGRESS（12-21→12-22）明写「only up to a phase, because the canonical normalisation of `θ_V` (Weil §5.6 (d)) is not in」；12-22→12-23 段改为「It comes with its transport, product and moved-frame laws, which is Weil §5.6 (d)」 |
| 9 | Provenance 指向 Alpöge–Sernau 线 | ★ | 模块 doc L67–76：「Adapted from `New.Space.…` in `src/Lib/Weil/Construction/CanonicalTheta.lean` of `leanprover-community/riemann-hypothesis`（revision `bc0e48a9c6`，descended from `lsernau/grh-lean`，Copyright 2026 Anthropic, PBC）」 |
| 10 | 该 provenance 是普遍现象而非孤例 | ★（抽样 9/9） | 抽 9 个 ShortGRH 相关文件，9 个均含 `grh-lean` / `riemann-hypothesis` 溯源（见 §4） |
| 11 | `IsThetaFunctional` 的定义体 | 未确证 | 定义文件未定位（GitHub code search 需认证）；仅由上下文知其义为「对有理向量不变的连续线性型」 |

### 不实清单

**硬错**：无。

**表述偏差**：

| # | 我上一轮的表述 | 更准确的说法 |
| :-- | :-- | :-- |
| 1 | 「长期缺失的 canonical normalisation 落地」 | ○ 遗漏一层：归一化**不是绝对的**，它相对「两个一维符号空间上 `θ₁(±1)` 的选择」而定；换 `θ₁` 会整体改标度 |
| 2 | 「规范化 theta 泛函」 | 易被读成给唯一的绝对对象；实为「**相对**规范」（gauge fixing），其价值在**跨空间一致**，不在绝对唯一 |

**已被推翻**：无。

**未确证**：① Weil 原书 §5.6 (d) 是否恰为此命题；② `IsThetaFunctional` 定义体；③ Provenance 普遍性的全仓比例（仅 9 个文件抽样）。

## §3 三个要害

### 3.1 归一化是「相对的」，这是设计的核心而非缺陷

看 `canonicalTheta` 的签名：它接受 `hθ₁ : ∀ ε, IsThetaFunctional …(θ₁ ε)`——即**先给定两个一维符号空间 `Σ_{+1}`、`Σ_{-1}` 上的 theta 泛函**。全部 `n` 维空间的 `θ_V` 都是从这两个「基准」搬运出来的。

因此「canonical」的含义不是「天下唯一」，而是「**一旦钉死两个基准，其余全部被唯一确定**」。这在数学上正是 Weil 的做法：theta 泛函本身只在相差标量意义下自然，必须人工选一个标度，Weil 用「真空上的取值」固定它。

**读法与影响**：任何声称「ShortGRH 已给出绝对规范的 theta 泛函」的说法都过头了。正确说法是「给出了相对两个一维基准的、跨空间一致的规范」。

### 3.2 唯一性的来源是代数机制，不是分析估计

`existsUnique` 的证明骨架（L188–211）：

1. 用 **Landherr 定理**（`exists_mapsTo_rationalVectors`）找 `g₀ ∈ G(s)` 把 `Λ_{Σ_s}` 映入 `Λ_V`；
2. 定义 `θ := θ_{Σ_s} ∘ ω_V(g₀⁻¹)`——**搬运**，不构造；
3. 存在性：`IsThetaFunctional.comp_dataWeilRep_of_mapsTo` 保持「是 theta 泛函」；
4. 唯一性：任取另一个满足归一化条件的 `θ'`，因 `{ω_V(g₀)ϱ(y)vac}` 张成整个 `𝒮(V)`（`hom_ext_dataWeilRep`），只需在这些点上比较，而 `θ` 与 `θ'` 在这些点上都等于 `∏ᵢθ₁(s i)(ϱ(y_i)vac)`。

关键在「若有两个 `g`，则 `g₂g₁⁻¹ ∈ Γ_V`」（`mul_inv_mem_rationalPoints_of_mapsTo_rationalVectors`），配合**有理性不变性**，搬运结果与 `g` 的选择无关。**整条链没有一个解析估计**，纯表示论 + 格不变性。

这解释了为什么能用 `.choose`：唯一性一旦证成，非构造性选择就是合法的定义。

### 3.3 真正的收益：把「相位」钉死——这是解阻点

前置各段 PROGRESS 反复出现同一句免责：「only up to a phase, because the canonical normalisation of `θ_V` is not in」。至少三处：

- pair theta 核平移「至相差一相位」；
- theta lift 的伴随「是到取负源的 lift，至相差一相位」；
- 取负源共轭 theta 核「至相差一相位」。

相位不定的直接后果：**seesaw 链恒等式（roadmap §3.20）与 Siegel–Weil 泛函方程无法陈述为等式**，只能陈述为「相差一个模 1 常数」。归一化落地后，`canonicalTheta_smul`（`θ_{V·γ}(f) = θ_V(ω_V(γ)f)`）与 `canonicalTheta_boxProd`（`θ_V(f₁⊠f₂) = θ_V₁(f₁)·θ_V₂(f₂)`）是**精确等式**，相位项被吸收进基准 `θ₁`。

**这就是为什么这一条值得单列里程碑**：它不是「又证了一个引理」，而是把一批只能用「相差常数」表述的结论升级为可用等式。

## §4 算据（不联网亦可复算的关键量）

| 检查项 | 做法 | 结果 |
| :-- | :-- | :-- |
| 主定理存在 | grep `existsUnique_isThetaFunctional_normalized` | 命中 L173 |
| 主定义 | grep `def canonicalTheta` | 命中 L216 |
| 五条律齐备 | grep `theorem canonicalTheta_` | 5 条（L226/275/332/348 + `smul`、`_of_le`） |
| 假设清单 | 读 L157–165 | `h₄ h₇ hν hk hθ₁`，card k = 1 |
| Provenance | grep `grh-lean\|riemann-hypothesis` | CanonicalTheta 命中 2 处 |
| 抽样普遍性 | 9 个文件逐一 grep | 9/9 含溯源（`FourierInversion` `RationalInvariance` `MovedFrame` `SignedTheta` `ConstantTerm` `WittOrbit` `Trace` `FiniteTateIntegral` + 本体） |
| 溯源措辞分档 | 逐文件读 Provenance 段 | 三档并存：**Ported from**（RationalInvariance）、**Adapted from**（CanonicalTheta / MovedFrame 的 CoordChange 条）、**Compare**（MovedFrame 主条、WittOrbit、ConstantTerm、FiniteTateIntegral） |
| GRH.toml 原文 | grep `copied` | `umbrellas/GRH.toml` L40：`… the formal Lean proof is not to be copied. Only where a roadmap of that family is demonstrably wrong or misses a step, and the formal proof shows what is right, correct it …` |

## §5 文本问题（作为可读性/自洽性）

模块 doc（L18–76）质量高，`Main definitions` / `Main results` / `Provenance` 三段式清楚。仅一处小摩擦：doc 说「`θ₁ ε` of the signed space `Σ_ε`」，但「rank-one」这件事要读到 L159 的 `hk : Fintype.card k = 1` 才落实；`ν` 的条件 `conj ν * ν = -1` 也在 L158。**概念叙述顺序与变量声明顺序不一致**，顺读易漏。

## §6 公平：TauCeti 做对了什么

必须说清楚，否则 §3 的溯源发现会被误读成指控：

1. **逐条指名对应声明**。不是笼统「参考了某仓库」，而是写清 `New.Space.theta_omega_rho_vacElem_eq_prod_lineTheta`、`New.Space.theta_move` 等具体名字。
2. **给到 commit**（`bc0e48a9c6` / `72fead1`）与**许可证与版权**（Apache 2.0、Copyright 2026 Anthropic, PBC）。
3. **明说自己加了什么**。「Here the rank-one theta functionals and finite adele `ν` are explicit parameters」；`WittOrbit` 条明说「here the statements are over any field with a nontrivial involution, for frames of any rank」；`FiniteTateIntegral` 条明说「here there is no shift … the exponent is complex」。
4. **至少一处声明独立推导**。`MovedFrame`：「The proof here was derived independently by applying `ReproducingModel.IsThetaFunctional.transport` to the frame coordinates.」

**这是一个可审计的做法**，比静默重写诚实得多。评价应当落在「派生程度与『重做』口径是否匹配」上，而不是「有没有抄」。

## §7 可靠性总表

| 结论 | 等级 |
| :-- | :-- |
| `existsUnique_isThetaFunctional_normalized` 存在且陈述如所述 | ★ |
| 归一化条件形式、五条律、假设清单 | ★ |
| 唯一性由 Landherr + 格不变性给出（无解析估计） | ★ |
| 归一化是「相对两个一维基准」而非绝对 | ★（读签名即得） |
| 「相位被钉死」为解阻点 | ★ 口径已核（前置段与后置段原文对比） |
| 对应 Weil §5.6 (d) | ◐ 仅据上游自述 |
| Provenance 指向 Alpöge–Sernau 线 | ★ |
| 该现象在 ShortGRH 层普遍（非孤例） | ◐ 9 文件抽样，非全仓统计 |
| `IsThetaFunctional` 定义体 | 未确证 |

## §8 三句话

1. **给非专家**：这条把「同一个 theta 函数在不同空间里的标度怎么统一」这件事严格化了——先钉死两个最小基准，其余全部由对称性搬运得到，且证明只有一种搬法。
2. **给决策者**：它本身不推进「目标完成数」（`[x]` 仍为 0），但把一批只能表述为「相差一个相位」的等式升级为精确等式，是 seesaw 与 Siegel–Weil 泛函方程的前置条件。
3. **给本项目**：这条代码及其邻域**明确标注源自 Alpöge–Sernau 那条线的库**（9/9 抽样），措辞分「Ported / Adapted / Compare」三档。判断 ShortGRH 的「重做」成色时，必须区分「roadmap 是新写的」与「基础设施是派生的」，不能只引用 `GRH.toml` 那一句。

## 附录：抓取清单

| 文件 | 字节 | 用途 |
| :-- | --: | :-- |
| `SpaceOfData/CanonicalTheta.lean` | 24,781 | 本体 |
| `SpaceOfData/RationalInvariance.lean` | 8,874 | 择 `g` 无关性 |
| `SpaceOfData/MovedFrame.lean` | 8,887 | 移动框架 + 独立推导声明 |
| `SpaceOfData/FourierInversion.lean` | 12,993 | Layer 4 收官项 |
| `SpaceOfData/SignedTheta.lean` | 6,051 | 符号空间基准 |
| `ThetaKernel/Pair/ConstantTerm.lean` | 27,120 | 抽样溯源 |
| `IsotropicSplitting/WittOrbit.lean` | 14,926 | 抽样溯源 |
| `AutomorphicFunction/Kernel/Trace.lean` | 17,670 | 抽样溯源 |
| `HeckeCharacter/NormOne/FiniteTateIntegral.lean` | 18,383 | 抽样溯源 |
| `umbrellas/GRH.toml` | 60,159 | 「not to be copied」原文 |
