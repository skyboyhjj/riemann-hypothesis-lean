# 读解：方向 D · Lib 几何定理的「名副其实」性

> 归档日期：2026-11-30 · 对象：`lsernau/grh-lean` @ `72fead102f663d5c7a407964a13dc0cf9d977207`（`grh/` 可读版）· 同日经第三方复核（`读解_方向D复核_完整包_20261130.zip`），四处已修正：行数口径／量词／举证位置／SiegelWeil 覆盖
> 判断对象：`Lib/Shimura`（Shimura 均匀化 / 整模型 / Galois 表示）、`Lib/Cohomology`（étale 上同调 / Woods Hole）、`Lib/GaloisRep`（附着 Galois 表示）、`Lib/PadicHodge/Kisin`（Kisin 模）、`Lib/PadicComparison`（晶体比较）。判据：文件名/定理名与其实际证明的内容是否「名实相符」。

---

## §0 定性 + 一句话结论

体裁：对 Lean 形式化仓库 `Lib/` 几何层**逐文件的"名副其实"审计**（不是重跑编译，是读文件头的自述 + 主定理签名）。

**一句话：方向 D 的结论是"替身式名副其实"——`Lib/` 的几何定理名（Shimura / étale 上同调 / Woods Hole / Galois 表示 / Kisin 模 / 晶体比较）是"角色标签"，不是"定理宣称"；每个文件头都诚实写明自己只证了标准定理的**弱化部分**，而连接自建体系与标准 étale/晶体上同调的**比较同构在库里全部缺席**。这不构成"✗ 错"（没有冒充），而是整条证明链里**一处很深、最需要单独评估的未闭环**。**

---

## §1 本体卡

| 目录 | 文件数 | 行数 | 自述角色 |
| :-- | --: | --: | :-- |
| `Lib/Shimura` | 43 | 26,968 | Shimura 簇 / PEL 整模型 / 复均匀化 / Galois 表示 |
| `Lib/Cohomology` | 30 | 18,705 | étale / Hodge 上同调 / Woods Hole / 正常基变换 |
| `Lib/GaloisRep` | 31 | 17,701 | 附着 Galois 表示 / Taylor–Wiles / 伪特征 |
| `Lib/SiegelWeil` | 27 | 13,674 | Siegel–Weil / Rallis 公式 |
| `Lib/PadicHodge` | 24 | 15,246 | p-adic Hodge / Kisin 模 |
| `Lib/PadicComparison` | 18 | 10,686 | 晶体比较 / de Rham |
| `Lib/CM` | 16 | 7,843 | CM 域 / Chowla–Selberg / Kronecker 极限 |

行数 = 非空行（含注释行），`Measure-Object -Line` 实测 @ `72fead10`（与 §4 的总行口径并列，两处都标清）。五定理仅 3 条标准公理（P0 审计已坐实），**Lib 几何无自定义公理**。

---

## §2 逐条核验（每条附一手原文）

### 2.1 Shimura 簇 + 附着 Galois 表示（`Lib/Shimura/Eigenspace.lean`）

主定理 `New.Variety.Model.exists_galois_rep` 的头部自述（★ 字面）：

> there is a continuous `ρ : Gal(Ē/E) → GL_m(ℚ̄_ℓ)` of **undetermined dimension `m`**; … At safe places `ρ` is unramified or crystalline, and the Hecke polynomial of `ιℓ ∘ θ` kills geometric Frobenius. … the jumps of `ρ` at that embedding include the given weights. **Other embeddings and multiplicities are not controlled.**

以及方法定位（★）：

> This theory proves the cases that are used of PEL integral models (Kottwitz) and of the geometric step in the Galois representations of cuspidal forms on `GL_n` (Shin). **A direct comparison of two finite counts replaces the description of automorphic forms on unitary groups via `GL_n` (Labesse).**

**★**：这里证明了"存在一个 Galois 表示"（维数不定、重数不受控），Hecke 多项式在 safe 位**杀死**几何 Frobenius（是"被杀"，不是"等于特征多项式"）；Labesse 的 GL_n 描述被"两个有限计数直接比较"替代。这是 Shimura 方向最硬的一条——**标准 Shimura 簇理论的几个深结论（泛性质、Labesse、完整特征多项式匹配）被降格为"够用即可"的弱版本。**

### 2.2 ℓ-adic 上同调（`Lib/Cohomology/Etale/EllAdicCohomology.lean`）

头部（★）：

> ℓ-adic cohomology is defined as **Ext on test rings**, with coefficients in the **Witt vectors of the locally constant `𝔽_ℓ`-valued functions** on the spectrum.

WoodsHole.lean 头部补一句（★）：

> These replace proper base change (SGA 4, XII) and smooth base change (SGA 4) … **No comparison with étale or coherent cohomology is stated.**

**★**：这里的"ℓ-adic 上同调"是**自建的函子上同调**（test 环上的 Ext，系数取局部常值函数层的 Witt 向量），**不是**标准 étale 上同调（étale 位上的层上同调）。标准 étale 上同调与这个自建体系的**比较同构被明确声明"未陈述"**。

### 2.3 Woods Hole（`Lib/Cohomology/WoodsHole.lean`）

头部（★）：

> Woods Hole (**half** of Atiyah–Bott) … These replace … **half** of the holomorphic Lefschetz (Woods Hole) formula of Atiyah and Bott, for `h`-forms and correspondences. **No comparison with étale or coherent cohomology is stated.**

「Relation to the literature」段（★）：

> **No trace is computed here.** The statement is that if a combination of pull-backs kills the Hodge classes … under the Hodge–Tate map `λ_h`, then the `z^h` [coefficient of the local terms] … add up to zero.

**★**：文件名 "WoodsHole" 只兑现了 Atiyah–Bott 全纯 Lefschetz 公式的**一半**（`λ_h` 零化 ⟹ h-权局部项和为零），**不算迹、不做与 étale/相干上同调的比较**。

### 2.4 附着 Galois 表示（`Lib/GaloisRep/Main/AttachedRepresentations.lean`）

`Attached` 结构（★ 字面，行 62–74）：

> `ρ` is continuous with non-degenerate trace form, `j` is open, and for every `η > 0` the coefficients of `det (X − ρ x) − ιℓ (P w)` have norm at most `η` for **most Frobenius data** `(w, A, s)` …

GUIDE.md 的概括（★）：

> Galois representations match the Hecke polynomials for **most Frobenii only, up to each `η > 0`** … local polynomials only **kill** and need not be **characteristic**, and no Weil–Deligne representation is built.

**★**：附着表示是"**大多数** Frobenius、**逼近到 η**"意义上的匹配（不是逐点精确），局部多项式只"杀死"、不必是特征多项式，不构造 Weil–Deligne 表示。

### 2.5 Kisin 模（`Lib/PadicHodge/Kisin/FrameTheorem.lean`）

头部（★）：

> This is a **substitute, in the form needed here, for part of Kisin's theorem** on the module of a crystalline lattice (Kisin 2006; Bhatt–Morrow–Scholze 2018). **The inclusion `E^n N ⊆ S φ N` and an equivalence of categories are not stated.**

**★**：只证 Kisin 理论的**框架定理（frame theorem，一个张成关系 `FrameProperties`）**，不证 `E^n N ⊆ S φ N` 包含、不证范畴等价。文件名叫 "FrameTheorem"，名副其实到"只证 frame"这个精确程度。

### 2.6 晶体比较（`Lib/PadicComparison/Crystalline/ComparisonMap.lean`）

头部（★）：

> Known result: Crystalline comparison for p-adic étale cohomology with good reduction. **Only crystallinity is proved here. It is for cohomology on p-adic test rings, which is not identified with étale cohomology. There is no filtration and no identification with crystalline cohomology.**

**★**：只证"晶体性"，对象是 **p-adic test 环上的上同调**，**不**与 étale 上同调等同，**无** filtration、**不**与晶体上同调等同。

### 2.7 复均匀化（`Lib/Shimura/Uniformisation/ModelExists.lean`）

头部（★）：

> Every full complex object is modelled on a point `(g, ℓ)` … a complex torus described by an adelic frame `g` and a reflection `ℓ`. … **Known**; see `Lib.Shimura.Uniformisation.AppellHumbert`.

**★**：这一支**名副其实**——复点的环面均匀化（Appell–Humbert 定理的显式形式）是真正的标准结论，没有弱化。这提示：Lib 的"弱化"**集中在需要与标准 étale/晶体上同调对接的环节**，纯解析/算术的环节（复均匀化、Chowla–Selberg、Artin 互反律）是实的。

### 2.8 Siegel–Weil / Rallis（`Lib/SiegelWeil`，27 文件）

头部（★ 字面，`Formula/StrongApproximation.lean` L37）：

> A **weak substitute for strong approximation** for special unitary groups. Only the constancy of a continuous function `D` … is proved, under three hypotheses.

**★**：Siegel–Weil/Rallis 这一支（27 文件）同样落在「弱替身」模式——强逼近被「弱替身」替代，只证一个连续函数在三个假设下的常值性（Kneser、Platonov）。全库「替身式」（substitute for / is a substitute）表述仅 5 处，`SiegelWeil` 占 2 处。此前 §2 覆盖差集漏了这一目录，此处补齐。

---

## §3 要害（3 条）

1. **统一"替身模式"（近半数，231/495）**：Lib 里最大的一块自建地基是**"函子上同调"（test 环上的 Ext）**，其总纲在 `Lib/Cohomology/Etale/Basic.lean`——「**a scheme is replaced by its functor of points**」。从 `Basic` 出发的传递依赖是 **231/495 = 46.7%**，故正确量词是"近半数"而非"所有"。`EllAdicCohomology` 只是它的 ℓ-adic 实例，**仅被 2 个文件 import**（`ProperFunctors`、`Periods`），是叶子不是枢纽。标准 étale / 晶体 / de Rham 上同调与这套自建体系的**比较同构（Artin / 晶体 / de Rham 比较）在库里一条都不存在**（`WoodsHole`、`EllAdicCohomology`、`ComparisonMap` 三个文件头明写 "No comparison … is stated" / "not identified with étale/crystalline cohomology"）。

2. **诚实披露，而非冒充**：每个文件头（`-/! #` 块 + `Relation to the literature` 段）都**主动**写清 "substitute / replace / only … is proved / not stated / undetermined / not controlled"。这是把"替身"**讲明**，不是把替身当原定理——所以判 **◐（弱化、已披露）**，**不判 ✗（未冒充）**。

3. **名副其实的精确定义**：字面层——文件名（WoodsHole / EllAdicCohomology / GaloisRep / Kisin / ComparisonMap）**名大于实**（不证全定理）；语义层——作为"证明所需事实的角色标签"**名副其实**（弱化版正是主证明要用的那个事实，且证明真实成立、零自定义公理）。**判定落在"字面已核"这一层：弱化是字面坐实的，是否"够用"（即主证明无需退出自建体系）属语义层，需另立方向单独评估，不在本文下结论。**

---

## §4 先算后说（算据）

Lib 几何目录规模见 §1 表（§1 表为非空行；本表单文件为**总行**，两处口径并列 @ `72fead10`）。关键文件：

| 文件 | 行数 | 自述 |
| :-- | --: | :-- |
| `Lib/Shimura/Eigenspace.lean` | — | `exists_galois_rep`（维数不定、重数不受控） |
| `Lib/Shimura/Uniformisation/ModelExists.lean` | 462 | 复环面均匀化（实） |
| `Lib/Cohomology/WoodsHole.lean` | 294 | 半拉 Woods Hole，不算迹、不比较 |
| `Lib/Cohomology/Etale/EllAdicCohomology.lean` | 203 | 自建 Ext 上同调 |
| `Lib/GaloisRep/Main/AttachedRepresentations.lean` | 433 | 附着表示（most Frobenii、到 η） |
| `Lib/PadicHodge/Kisin/FrameTheorem.lean` | 1,062 | 只证 frame，不证范畴等价 |
| `Lib/PadicComparison/Crystalline/ComparisonMap.lean` | 1,278 | 只证晶体性，不与 étale/晶体等同 |

---

## §5 文本问题

- **文件名与内容的张力**：`WoodsHole.lean`、`ComparisonMap.lean` 等文件名会让不读头部的读者误以为证明的是标准全定理；真实内容要读到头部「Relation to the literature」才看得清。这是形式化仓库的通用问题（文件名取"角色"而非"完整结论"），但此处体量大，张力更明显。
- 好处是：**每个文件头都写了"只证了什么 / 没证什么"**，这在同类仓库里是少见的诚实。负面是：若有人只 grep 文件名做"依赖了 Shimura / étale / Kisin"之类的背书，会被误导。

---

## §6 公平

这套 Lib 是一个**真实、自洽、可编译、零自定义公理**的形式化体系：作者（lsernau）没有假装自建函子上同调等价于标准 étale 上同调，反而在每个文件头**逐个写明弱化边界**。从"形式化一个巨型证明"的工程角度看，这是**正确且诚实**的策略——证明只需要"Hecke 多项式在 safe 位杀死 Frobenius"这类弱事实，就只形式化这个弱事实，不背 Kottwitz/Shin/Labesse/Kisin 的全重量。把"够用"与"完备"分开，恰恰是可信度的来源。

---

## §7 可靠性总表

| 断言 | 级别 |
| :-- | :-- |
| Lib 几何搭在自建"函子上同调（test 环 Ext）"上 | ◐ 中（近半数 231/495；总纲在 Basic.lean「a scheme is replaced by its functor of points」） |
| 与标准 étale/晶体/相干上同调的比较同构缺席 | ★ 严格（三处 "No comparison … is stated"） |
| Galois 表示是"most Frobenii、到 η、维数不定、重数不受控"的弱化 | ★ 严格（Attached + exists_galois_rep 头） |
| Kisin 只证 frame，不证包含与范畴等价 | ★ 严格（FrameTheorem 头） |
| 晶体比较只证晶体性，不识别 étale/晶体上同调 | ★ 严格（ComparisonMap 头） |
| 复均匀化 / CM / 类域论等解析-算术环节是实（非弱化） | ★ 严格（ModelExists / ChowlaSelberg 头） |
| 弱化是否"够用"（主证明无需退出自建体系） | 未确证（语义层，本文未做，需另立方向） |

---

## §8 三句话

1. **给决策者**：方向 D 的答案是"替身式名副其实"——`Lib` 的 Shimura/étale/Galois/Kisin 都是**诚实披露的弱化版**，连接自建体系与标准上同调的**比较同构在库里一条都没有**；这不是造假（没冒充），但意味着"证明跑在一个未与标准 étale 上同调对齐的体系上"。
2. **给读者**：别被 `WoodsHole.lean`、`ComparisonMap.lean` 这类文件名唬住——每个文件头都写着"只证了一半 / 只证了晶体性 / 不识别 étale"，读到头部才知道名大于实到什么程度。
3. **给下一步**：这是整条证明链里**一处很深的未闭环**（"比 A/B/C 都深"是判断性说法，A/B/C 属 `New/` 侧、与 Lib 无可直接比口径，故不作断言）。要判定 RH 证明是否成立，必须单独评估：**主证明是否真的"从不退出"这个自建函子上同调体系**——若退出（即最终需要与标准 étale/晶体上同调对接），则比较同构的缺席就是缺口；若不退出，则体系内部闭合、成立。这一步是方向 E，本文不下结论。
