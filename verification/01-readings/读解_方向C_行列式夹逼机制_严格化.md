# 读解：方向 C · 行列式夹逼机制（从 △ 到 ★ 的严格化）

> 归档日期：2026-11-30 · 对象：`lsernau/grh-lean` @ `72fead102f663d5c7a407964a13dc0cf9d977207`（`grh/` 可读版）· 同日经第三方复核（`读解_方向C复核_完整包_20261130.zip`），已修正：§2.4 代码块改逐字、正定→半正定、谱系降 ◐
> 本文把旧读解《新路为什么不需要正性——行列式方法的替代机制》（2026-11-28，△ 级推断，读的是 compact 版 spine）**严格化到 ★**：逐行读通「主不等式 → Theorem C → 行列式夹逼 → 乘积公式」整条链，并对旧文的一处不精确（把"正型 Θ ≥ 0"当核心非负输入）作出修正。

---

## §0 定性 + 一句话结论

体裁：对 Lean 形式化证明的一段**逐行读解**（不是新证明）。

**一句话：方向 C 的"行列式方法替代正性"现在可以写到 ★ 级——核心下界 `covolume_add_index_nonneg` 不依赖任何"深正性"，只依赖两件平凡事实：① Gram 行列式非零（线性无关 + 提升单射）；② 乘积公式 `height(1) ≥ 0`（非零代数数的高度非负）。经典 Weil/Siegel 的"正定型 theta 级数"在这里被"非退化 Gram 行列式"取代，"正性被计数取代"由推断变成字面可核。**

---

## §1 本体卡

| 项 | 值 |
| :-- | :-- |
| 仓库 | `lsernau/grh-lean`（重写版），`grh/` 可读版 |
| 锁定 SHA | `72fead102f663d5c7a407964a13dc0cf9d977207` |
| 全库规模 | 805 个 `.lean` / 477,151 总行（含注释，含顶层 `Challenge.lean`、`Statements.lean`；仅 `src/` 为 803 / 477,124）；与文献表 §1.3 的 New/ 分目录行数**完全吻合** |
| 本次读的文件 | `New/Reduction/MainInequality.lean`（158 行）、`New/Determinant/Twist/LongForms.lean`（250 行）、`New/Reduction/Lattices/TwistedLattice.lean`（516 行）、`New/Reduction/Lattices/Heights.lean`（234 行）、`New/Determinant/Chain/NormOfChain.lean`（528 行） |
| 五定理公理 | 仅 `propext` / `Classical.choice` / `Quot.sound`（P0 审计已坐实，无自定义公理） |

---

## §2 逐条核验（核心机制链，全 ★ 字面可核）

### 2.1 收口处：`star_inequality`（MainInequality.lean）

头部「spine of the proof」原文（行 14–16）：

```
mainAmount ≤ (V + 2 δ) / dim ≤ mainAmount - (n / dim) m rem,
where the lower bound is Theorem C. The main amount cancels.
```

`star_inequality`（行 87）的结论是 `D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5`。证法（行 88–156）：

1. Theorem B `enough_forms` 给出一族 `n ≥ (1 − 4/b²)·dim` 个独立的 short 像（`y`）。
2. 上界：`CovolumeLe`（Hadamard，`covolumeLe_of_normSqAt_le`）+ `IndexLe`（`indexLe_normalizedPoincare`）。
3. 下界：`integral_forms_long`（Theorem C）。
4. 主项 `mainAmount` 在两侧相消（行 130–141），剩 `n·(m·rem) ≤ dim·err`，除以 `n ≥ dim/2` 得结论。

**★**：`mainAmount ≤ (V+2δ)/dim ≤ mainAmount − (n/dim)·m·rem` 是字面夹逼，主项相消在行 130–141 显式完成。

### 2.2 Theorem C：`integral_forms_long`（LongForms.lean，行 214–248）

结论：`d·(mainAmount − 3·f·a·log⁴b) ≤ c + 2δ`，其中 `c` = covolume 上界、`δ` = index 上界。

证法：把独立族 `y` 用辅助形式 `z` 补成基（`exists_extend_basis_of_span_eq_top`），对每个素数位 `ι` 选一个 twist `ξ_ι = θ ι`（`exists_hasSmallRatios_heightLe_liftDeterminant_div`），然后调用 `covolume_add_index_nonneg`，最后把补基成本 `n'·(…) ≤ d·b` 吸收进误差（行 243–248）。

**★**：Theorem C 的下界完全由 `covolume_add_index_nonneg` 承担，四个输入（辅助形式补基 / twist 族 / 提升单射 / `Z(1)/Z(ξ_ι)` 的高度）在头部（行 12–14）明列。

### 2.3 行列式夹逼核心：`covolume_add_index_nonneg`（TwistedLattice.lean，行 477–508）

结论：`0 ≤ c + 2δ + n'·(b_short + b_denom) + b_volume`。

证明的四个动作（★ 逐一可核）：

1. **Gram 行列式**：`Gram ξ = det ⟨Θ_ξ(y,z), Θ_ξ(y,z)⟩`，且 `Gram ξ = Z(ξ) · det⟨y,z⟩`（行 492–493，`det_gram_comp`）。
2. **非零性**：`Gram 1 ≠ 0`（行 504–505）——来自 `h_indep`（`y,z` 线性无关）**加** `h_inj 1`（`Θ₁` 单射）。**这是"正性"被"非退化"替代的精确落点。**
3. **因子分解**（行 494–498）：`Gram 1 = |γ|^(2n')·Gram(ξ_ι) · (|γ|⁻²)^n' · (Z(1)/Z(ξ_ι))`，三项高度分别 ≤ `2δ`（index→divisibility）、`n'·b_denom`（`|γ|⁻²` 的 Hecke 逆比）、`b_volume`（`Z(1)/Z(ξ_ι)`）→ `height(Gram 1) ≤ 2δ + n'·b_denom + b_volume`（行 499–503）。
4. **乘积公式收口**（行 508）：`linarith [h_height.neg_le_of_norm_map_le h_ne h_conj]`。

### 2.4 乘积公式：`neg_le_of_norm_map_le`（Heights.lean，行 225–231）

```lean
lemma neg_le_of_norm_map_le {z : ℂ} (h_height : HeightLe c fun _ : PrimePadicIso ↦ z) (hz : z ≠ 0)
    (h_conj : ∀ σ : ℂ ≃+* ℂ, ‖σ z‖ ≤ exp c') : -c ≤ c' := by
  -- The product of the constant families `z⁻¹` and `z` is the constant family `1`.
  have h_one : HeightLe (c' + c) 1 := by
    simpa [Pi.mul_def, Pi.one_def, hz] using (inv_const hz h_conj).mul h_height
  linarith [h_one.nonneg_of_one]
```

即：**非零的 `z` 若高度 ≤ `c` 且各共轭范数 ≤ `exp c'`，则 `-c ≤ c'`**。这是 `nonneg_of_one`（`HeightLe 1 ≥ 0`，行 191）的直接推论；而 `nonneg_of_one` 是**有理数乘积公式**（`log_product_formula`，行 53）的包装。

**★**：`nonneg_of_one` / `neg_le_of_norm_map_le` 就是"非零代数数高度非负"这个**平凡算术非负**，是夹逼闭合的唯一非负来源，与 Weil 的交形式正定无关。

### 2.5 行列式对象的定义：`chainDeterminant` / `liftDeterminant`（NormOfChain.lean）

`D.liftDeterminant ϑ j = det(u* u)`（行 73），`D.chainDeterminant ξ = Z(ξ) = det(Θ_ξ* Θ_ξ)`（`TwistedLattice.volume`，行 353）。即整个夹逼的行列式**就是 theta 提升链的 Gram 行列式**，其非零性由提升单射给出（`normDet_goodLift_sq_pos`，行 78）。

---

## §3 要害（3 条）

1. **"正性被计数取代"现在有精确落点**：核心下界 `covolume_add_index_nonneg` 的**唯一非负输入**是乘积公式 `height(1) ≥ 0`，其**唯一"非退化"输入**是 `Gram 1 ≠ 0`（线性无关 + 单射）。二者都不涉及任何 theta 级数的正定。

2. **对旧 △ 文档的修正**：旧文把"正型函数 Θ ≥ 0（avoid singular minors）"列为两种非负之一。严格化后：**核心夹逼不依赖 Θ ≥ 0**。唯一的正定性是内积 Gram 矩阵的**半正定**（`posDef_gramMatrix` 声明为正定、上界侧用到其 `.posSemidef`，TwistedLattice 行 132），它只用于**上界侧**的 Hadamard/Fischer 不等式（`covolumeLe_of_normSqAt_le` 行 317、`CovolumeLe.sumElim` 行 330），是"有限个 |·|² 之和"的固有正定，**不是** Weil 的深正性。

3. **这是 Gelfond–Schnirelman / Bombieri 一脉的"size vs divisibility 行列式方法"**：MainInequality.lean 头部（行 71–75）与 TwistedLattice.lean 头部（行 36–38）已明列出处（Pritsker 2005、Granville–Stark 2000、Bombieri 1973、van Frankenhuijsen 2008、Bost 2001、Laurent 1994）。Stepanov 的"带重数除子"被 √X 条 theta lift 链模拟（方向已另核），"正性"则被"非零 Gram 行列式 + 乘积公式"替代。

---

## §4 先算后说（算据）

读的是 `grh/` @ `72fead10`，行数为总行（含空行与注释），`(Get-Content).Count` 实测：

| 文件 | 行数 | 角色 |
| :-- | --: | :-- |
| `New/Reduction/MainInequality.lean` | 158 | 收口：spine + `star_inequality` |
| `New/Determinant/Twist/LongForms.lean` | 250 | Theorem C `integral_forms_long` |
| `New/Reduction/Lattices/TwistedLattice.lean` | 516 | 行列式夹逼核心 `covolume_add_index_nonneg` |
| `New/Reduction/Lattices/Heights.lean` | 234 | 乘积公式 `nonneg_of_one` / `neg_le_of_norm_map_le` |
| `New/Determinant/Chain/NormOfChain.lean` | 528 | `chainDeterminant` / `liftDeterminant` 定义 |

配套目录（与文献表 §1.3 一致，全量计数）：`New/Determinant` 33 文件 / 21,707 行；`New/Reduction` 17 文件 / 6,153 行。

---

## §5 文本问题

- 旧文（2026-11-28）读的是 compact 版 `src/New/Main.lean` 的 spine 注释，文件名与现在 `grh/` 可读版的文件布局不同（compact 版有 `OneDeterminant.lean` / `Endgame/OneSidedCriterion.lean`，可读版拆成 `Determinant/Twist/LongForms` / `Reduction/OneSidedBound`）。**两版数学一致，但文件粒度不同**，读解需注明版本，否则会误引文件名。
- 核心机制的"正性"与"正定"一词多义：`posDef_gramMatrix`（内积正定）与 Weil/Siegel 的"正定型 theta 级数"不是一回事。旧文未区分，是产生 △ 不精确的根因。

---

## §6 公平

这条行列式夹逼是一个**自洽、可编译、零自定义公理**的完整机制：上界（Hadamard/Fischer）与下界（index + 乘积公式）在 `covolume_add_index_nonneg` 一处严丝合缝闭合，主项相消在 `star_inequality` 显式完成。它把"要证一个二次型正定"这件难事，换成"证一个 Gram 行列式非零 + 用一次乘积公式"这件易事——这是证明能被形式化的关键设计，作者在文件头把引用与分工写得清清楚楚。

---

## §7 可靠性总表

| 断言 | 级别 |
| :-- | :-- |
| spine 是协体积双侧夹逼，主项相消 | ★ 严格（行 14–16、130–141 字面） |
| Theorem C 下界 = `covolume_add_index_nonneg` | ★ 严格（LongForms 行 214–248） |
| 核心夹逼只用「Gram 行列式非零」+「乘积公式」两件平凡事实 | ★ 严格（TwistedLattice 行 477–508、Heights 行 225） |
| 唯一正定性 = 内积 Gram 矩阵半正定（`posDef_gramMatrix.posSemidef`），只用于上界 Hadamard/Fischer | ★ 严格（`posDef_gramMatrix` 行 132、`covolumeLe_of_normSqAt_le` 行 317） |
| 旧文「正型 Θ ≥ 0 是核心非负之一」 | ✗ 不精确（核心夹逼不依赖 Θ ≥ 0） |
| 「行列式方法替代正性」= Gelfond–Schnirelman/Bombieri 一脉 | ◐ 中（六条出处已核，「属于这一脉」是归类判断，非源码事实） |

---

## §8 三句话

1. **给决策者**：方向 C 已从 △ 严格化到 ★——"新路不需正性"不是猜测，是字面可核的：下界靠「非零 Gram 行列式 + 乘积公式」两件平凡事实闭合，不需要任何深正性。
2. **给读者**：旧读解把"正型 Θ ≥ 0"误当核心输入；实际核心夹逼只用"非退化（行列式非零）"，正定性只在内积的平凡意义下用于上界。
3. **给下一步**：方向 C 闭环后，剩下的最深未闭环是方向 D——这条链跑在**自建"函子上同调"**上，它与标准 étale 上同调的比较同构在库里是否缺席、缺席是否构成缺口，是判定整条证明链成立与否的关键。
