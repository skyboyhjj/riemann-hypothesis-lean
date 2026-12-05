# 黎曼猜想 · 证明内容与 Paper 跟踪表

**v2.0　2026-11-30 汇总**　｜　覆盖 Alpöge（11-20）与 Axiom（11-29）两次事件

> 用途：跟踪这轮 RH 进展的**数学内容**与**可读文献**，不重复新闻、不重复读解里的论证展开。
> 每一条内容都标出处；每一篇 Paper 都标「读到哪、值不值得读、缺什么」；§4 给可直接复制的引用。

---

## §0 怎么用这份表

| 想知道 | 看哪一节 |
| :-- | :-- |
| 两次事件的证明结构分别是什么 | §1.1、§1.5 |
| 底层方法是不是同一个 | §1.7 |
| 每一条数学内容的出处与可靠性 | §2 |
| 现在有哪几篇能读的东西 | §3 |
| 引用怎么写（BibTeX 原文） | §4 |
| 先读什么、哪些不必读 | §5 |
| 哪些还没核 | §6 |

**v1.0 到 v2.0 的变化**：新增第二主线（全实域 ERH）整节；Paper 清单由 15 篇增至 21 篇（含 6 篇 Axiom 侧与 3 篇新揭示的经典来源）；新增 §4 引用速查（BibTeX 直接取自预印本 `references.bib`，101 条中抽出 16 条关键条目）；删去一条已判不可信的二手说法。

---

## §1 证明内容地图

### 1.1 第一主线：ℚ 上的 RH（Alpöge，2026-11-20）

`grh/src/Main.lean` 只有五行（commit `72fead10`）：

```lean
theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := riemannHypothesis
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := New.grh
theorem LFunction_eq_zero_re : DirichletLZerosOnLine := New.zeros_on_line New.grh
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine :=
  fun N _ χ _ ↦ LFunction_eq_zero_re N χ
```

**四行归约到同一个项 `New.grh`，第五行由第四行得出。**

> **`New.grh : DirichletLNonvanishingRightOfHalf`**
> 所有模 N ≥ 1、所有特征 χ，Dirichlet L 函数在 re s > 1/2 无零点（主特征在 s = 1 的极点除外）。

其余四个是形式推论，靠函数方程对称 $s \mapsto 1-s$。

**边界（README 明写）**：后三个定理关于 `re s ≤ 0` 的零点什么都没说。

### 1.2 核心的三个主定理与主不等式

`GUIDE.md` 给的读法顺序：

| 记号 | Lean 名 | 内容 |
| :-- | :-- | :-- |
| **Theorem A** | `D.span_short_integralRamified_eq_top`、`D.indexLe_normalizedPoincare` | short forms（短形式张成） |
| **Theorem B** | `D.enough_forms` | enough forms（形式足够多） |
| **Theorem C** | `D.integral_forms_long` | integral forms are long（整形式足够长） |
| **主不等式** | `star_inequality` | 把 A、B、C 合成 |

`New/Reduction/MainInequality.lean` 的头部列出「输入、什么相消、误差项」——**这是全篇最值得先读的一节**。

### 1.3 方法：用 theta lift 链模拟 Stepanov 的重数

Alpöge 自己在 `remark.pdf` 里写下的那句（一手原文）：

> In Stepanov's argument resolving Riemann over function fields one uses a divisor involving multiplicity. This argument is a descendant of Stepanov's, but multiplicity is hard to find over the integers, corresponding to something like differentiating whole numbers. The simple, new, Fourier-analytic ideas in the toy setting led us to examine chaining theta lifts … for the von Mangoldt sum of length X, Claude's suggested length of chain of theta lifts, in view of each mimicking multiplicity, was √X.

**直白版**：Stepanov 在函数域用的手段靠「重数」（一个除子的重数），整数上没有重数这个东西；于是用**一串 theta lift**来充当「重数」的替身，链长取 $\sqrt{X}$。

配套参数（`GUIDE.md` 的表）：

| 符号 | 含义 | 范围 |
| :-- | :-- | :-- |
| m | lift 的个数，2 的幂 | $[\sqrt{x},\,2\sqrt{x}]$ |
| r, k | 秩，r 为 3 的幂，k = r + 1 − m | r ∈ $[x^5, 3x^5]$，k ∈ [r/2, r] |
| t | 相邻秩差 $n_j = k + j(t+1)$ | 5r |
| s | q₁/q₀ 中 2 的指数，$2^s = m^{22}$ | ≤ 32 log x |
| T | a-位的个数，$3 l_0 2^s = q_1/q_0$ | $[x^{11}, x^{11}(\log b)^{1/5}]$ |

`New/` 的七个目录就是把这条路线实现出来（commit `72fead10` 全量 `wc -l`）：

| 目录 | 行数 | 角色 |
| :-- | --: | :-- |
| `Spanning` | 59,251 | 张成（short forms / enough forms） |
| `UpperBound` | 35,318 | 上界（行、列、链、Poincaré 映射） |
| `Congruences` | 34,811 | 同余 |
| `Determinant` | 21,707 | 行列式（integral forms are long） |
| `OneLift` | 17,323 | 单次提升 $W_j \to V_j$ |
| `Derivatives` | 12,391 | 导数（a-位处的阶） |
| `Reduction` | 6,153 | 化归（数据、格、高度、主不等式） |

### 1.4 旁支：脚注 3 里的 Deligne 界

与主线**并行**的一支，独立成篇。Alpöge 在 `remark.pdf` 的**脚注 3** 里给出思路：

> 对 h 先求 $\sum_{h,x_1,\dots,x_k} t(x_1)\cdots t(x_k)\, e_q\bigl(h(x_1 x_2+\cdots+x_{k-1}x_k)\bigr)$ 的和……二次型系数由 Bertini 从中同调给出确定符号，正好对上右边的零模 M^k，而余项 R 是「平方根量级」——如 Katz 所说，把 Parseval 迭代 k 次；符号相反意味着逆根不相消，QED；再向量化以升维。

时间线条目（同一文件）：

> 3. 10/19/26+: qN = M^k + R, using x_1 x_2 + ... + x_{k-1} x_k
> 4. 10/6/26+: W(1_S) ≥ 0 via a determinant, **interpret as Stepanov with multiplicity one again**; bootstrap!!

Zhang 的 5 页论文把这个展开成正式证明，主定理是 A¹ 情形：

> 设 E 是 A¹ over F_q 上点态权 ≤ w 的 lisse Q̄_ℓ-层，则 H¹_c(A¹ over F̄_q, E) 上每个 Frobenius 特征值 α 满足 $\lvert\iota(\alpha)\rvert \le q^{(w+1)/2}$。

**关键限定（Zhang 原话）**：「elementary」只修饰**解析核心**；ℓ-adic 上同调、迹公式（Grothendieck–Lefschetz）、Artin 消失定理、Deligne 的 perverse weak Lefschetz **一件都没省**。

### 1.5 第二主线：全实域与 CM 域的 ERH（Axiom，2026-11-29）

这是 11-29 新增的一支，**与 Alpöge 那条不是同一条线**。它不是把 ℝ 上那个证明改几个变量，而是把方法搬到无穷多个代数数域上。

**结论（预印本 `paper.pdf` 摘要逐字）**：

> Let k be a totally real number field. We prove that the Dedekind zeta function ζ_k(s) has no zeros in the half-plane Re s > 1/2, **so that all of its zeros in the critical strip lie on the line Re s = 1/2**.

同一条断言还覆盖：$\chi \circ N_{k/\mathbb{Q}}$ 的 L 函数（任意 Dirichlet 特征 χ）、k 上在所有实位符号相同的有限阶 Hecke 特征、以及**每个 CM 域**的 Dedekind ζ。

**从「右半平面无零点」到「全部零点在临界线上」这一步，靠的是函数方程对称 ρ ↔ 1−ρ**。论文用 "so that" 一笔带过，是把它当标准事实——技术上成立，但读者要知道有这么一步。

**方法（摘要原话）**：

> One determinant of iterated unitary theta lifts is bounded from above and from below; the main terms agree, and what remains is a one-sided estimate for a sum over primes, to which a theorem of Landau applies. Over k the comparison takes place on abelian varieties with complex multiplication by a suitably chosen totally imaginary quadratic extension of k.

拆成四句：

1. 取**迭代酉 theta 提升**的行列式，夹在上下界之间；
2. 上下界的主项相消；
3. 剩下的是一侧的素数求和估计，交给 **Landau 定理**（1903）；
4. 在全实域 k 上，比较发生在「以 k 的适当全虚二次扩张为复乘域」的**阿贝尔簇**上。

**三条外部输入**（预印本与 Lean 仓库两侧都明列，且用途清楚）：

| 输入 | 用途 | 出处 |
| :-- | :-- | :-- |
| averaged Colmez 公式 | 评出主项所依赖的周期 | Yuan–Zhang（+ Andreatta–Goren–Howard–Madapusi Pera） |
| Brumer–Stark 定理（away from 2） | 给误差项里的 Selmer 群上界 | Dasgupta–Kakde |
| Brumer–Stark 定理（at 2） | 同上，补素数 2 处 | Dasgupta–Kakde–Silliman–Wang |

**底垫**：全程用 **Cureton–Thorner 的零自由区 Re s > 31/32** 替代经典零自由区。

**Lean 侧（`erh-totally-real`，2,613 个 `.lean`，80.3 MB）**：

- `external.lean`（4,725 字符）是仓库唯一允许声明数学公理的文件，只声明三条，每条附刊名、卷期、页码、定理号、DOI；并注明 2023 年勘误被修的是定理 2.7、此处假定的是定理 1.1。
- `main.lean` 七条公开定理，结论全部形如 `1/2 < ρ.re → entireRayHeckeL k χ ρ ≠ 0`——**范围被参数化，不是一句「我们证了 ERH」**。
- 七条定理分三组：全实域（norm twist / 去极点的 ζ / 统一符号的 ray class 特征）、CM 域（norm twist / 去极点的 ζ）、以及「每个嵌入下都有复共轭型自同构」的数域（同上两条）。

### 1.6 第二主线的算术推论：ICARM 曲线 4239 的秩恰为 32

`erh-preprint` 的 README 另有一节，新智元那篇报道完全没提：

> Application: a curve of rank 32 —— uses the theorem for totally real fields, together with a published class-group certificate, to show that the Elkies–Klagsbrun–Li curve (ICARM curve 4239) has Mordell–Weil rank exactly 32, **without assuming BSD or the finiteness of the Tate–Shafarevich group**.

**为什么这一项最值得跟踪**：前两项的可验证性是间接的（要懂整套 theta 提升与 Brumer–Stark）；而这一项是一个**具体的算术断言**，可以被人用下降计算独立攻击。**它是整批材料里最容易在几周内收到外部意见的一块。**

### 1.7 两条主线的共同骨架

把两次事件的方法各写成一句话，会看到同一件事：

| | Alpöge（ℚ） | Axiom（全实域 / CM） |
| :-- | :-- | :-- |
| 夹逼对象 | theta lift 链的行列式（`Determinant` 21,707 行） | 迭代酉 theta 提升的行列式 |
| 主项 | 相消 | 相消 |
| 余项 | 一侧素数求和 → Landau 型 | 一侧素数求和 → Landau 定理 |
| 底垫 | 经典零自由区 | Cureton–Thorner 的 Re s > 31/32 |
| 补的算术输入 | Stepanov 重数的替身（链长 √X） | averaged Colmez + Brumer–Stark |

**结论：这不是两族方法，是同一族「行列式夹逼 + 零自由区」被搬到了更大的域上。** 「9 天」的真实含义不是 AI 变快，是**骨架不变、只换域与输入**——这是一种工程化的推进节奏。

由此可预判下一步的边界：**凡能用「CM 阿贝尔簇高度公式 + Selmer 群上界」控制误差项的域，都可以试；不能用这两块输入的域，就搬不过去。**

> **方向 C/D 读解（2026-11-30）把这条骨架严格化**：「行列式夹逼」已从 △ 升级到 ★——核心下界 `covolume_add_index_nonneg` 只用「非零 Gram 行列式 + 乘积公式」两件平凡事实闭合，不依赖任何深正性（见 `读解_方向C_行列式夹逼机制_严格化.md`）；但「夹逼」所依赖的 Lib 几何（Shimura / étale / Galois / Kisin）是**自建函子上同调上的弱化替身**，与标准 étale/晶体上同调的比较同构在库里缺席（见 `读解_方向D_Lib几何定理名副其实性.md`），这是下一处待闭环。

---

## §2 逐条出处与可靠性

| 内容 | 出处 | 可靠性 |
| :-- | :-- | :-- |
| 五个定理归约到一个 `New.grh` | `grh/src/Main.lean`（五行可肉眼核） | ★ 严格 |
| 三个主定理 A/B/C 与 `star_inequality` | `grh/GUIDE.md`、`INDEX.md` | ★ 严格 |
| 参数范围表（m、r、t、s、T） | `grh/GUIDE.md` | ★ 严格 |
| `New/` 七个目录的行数 | 全量 `wc -l`（commit `72fead10`） | ★ 严格 |
| 「用 theta lift 链模拟 Stepanov 重数、链长 √X」 | Alpöge `remark.pdf` 正文 | ★ 严格（一手） |
| 「Stepanov with multiplicity one」 | `remark.pdf` 时间线条目 4 | ★ 严格（一手） |
| 脚注 3 的 Deligne 界骨架 | `remark.pdf` 脚注 3 | ★ 严格（一手） |
| Zhang 主定理陈述与限定 | `arXiv:2611.30749` Theorem 1.1 + 引言 | ★ 严格 |
| Schoenfeld 界与 RH 等价 | `schoenfeld-rh-lean` + `shortgrh` 页 | ★ 严格 |
| 界的最紧点在 x = 96 | 实算筛法（$x \le 10^6$） | ★ 严格（数值） |
| 全实域 ζ_k 在 Re s > 1/2 无零点（条件于三条已发表定理） | `erh-preprint` paper.pdf 摘要 + `erh-totally-real` main.lean | ★ 严格（作为「仓库与论文的宣称」，其成立须外部重编译） |
| 七条定理结论只在 `1/2 < ρ.re` 内 | `main.lean` 逐条签名 | ★ 严格 |
| 三条外部公理的书目细节 | `external.lean` 注释（含 DOI 与勘误） | ★ 严格 |
| 2,613 / 1,261 / 3,874 个 `.lean` | GitHub tree 快照实算（truncated=False） | ★ 严格 |
| 「超 130 万行」 | 抽样外推 130–185 万（区间） | ◐ 中（区间估计，非精确值） |
| ICARM 4239 秩恰为 32 | `erh-preprint/README.md` + rank32 论文 | ◐ 中（未见独立复核） |
| Cureton–Thorner 的 31/32 零自由区 | `references.bib` 条目 CuretonThorner（Hexagon `2610.00200v2`，2026） | ◐ 中（预印本，非期刊） |
| 「预印本名为 ERH Hexagon」 | 媒体说法 | ✗ 错（论文标题为 Report: …，hexagon 在 LaTeX 源出现 0 次） |
| 「零 sorry 且无任何隐藏假设」 | 媒体说法 | ✗ 错（零 sorry 为真，但有三条 axiom） |
| Deligne「一般情形并不比这难多少」 | 媒体引语 | 未确证（未见原文对应句） |
| 「150 页压成 6 页」 | 低权威自媒体 | 已判不可信 |

---

## §3 Paper 清单

编号沿用 v1.0（[1]–[15]），新增自 [16] 起。按「一手材料 → 可读论文 → 经典来源 → 平行进展」排。

### 3.1 一手声明、仓库与形式化

**[1] Alpöge, L.** *A remark on the Riemann hypothesis*（4 页，2026-11-20）. `https://alpo.ge/remark.pdf`
- **内容**：自述发现经过 + 核心思路（theta lift 链 / √X）+ 20 条时间线 + 7 条脚注（含 Deligne 界）。
- **读解**：全篇最值钱的是**正文第三段**与**脚注 3**。
- **注意**：不是论文，没有定理陈述，也没有参考文献体例。

**[2] Alpöge, L. × Claude.** *riemann-hypothesis-lean*（14 卷，175,187 个 `.lean`，1,737 万行，零注释）
- **读解**：**不建议通读**。入口是 `Main.lean`（五行）与 `#print axioms`。
- **状态**：已做结构测绘（203 层、753,261 边、0 环、闭包 175,186/175,187）。

**[3] Sernau, L. × Claude.** *grh-lean*（commit `72fead10`，2026-11-25）
- **内容**：同一批定理的**重写版**。可读版 803 文件 / 299,899 行 code；紧凑版 794 文件 / 76,147 行 code。
- **读解**：**目前最值得读的形式化产物**。入口 `grh/GUIDE.md`（27 KB）、`Statements.lean`、`Main.lean`。

**[16] Axiom Math.** *Report: The Extended Riemann Hypothesis for Dedekind zeta functions of totally real fields*（2026-11-29）. 仓库 `github.com/AxiomMath/erh-preprint`（paper.pdf 874 KB + 完整 LaTeX 源 + rank32 子目录）
- **内容**：全实域与 CM 域上 ERH 的完整推导，**条件于三条已发表定理**；另附 ICARM 4239 秩 32 的应用论文。
- **读解**：**自陈是 Report，不是 Proof**。全文结构 = introduction / overview / literature / inputs / reduction / scope / certificate 七个 `.tex`；最值得先读 `sections/scope.tex`（界定适用范围与假设）。
- **注意**：`sections/inputs.tex` 有 150,570 字节，是三条输入的内部化陈述——这是全文最易藏漏洞的地方。

**[17] Axiom Math.** *rank32_paper*（`erh-preprint/rank32/`，33 万字符 PDF + 20 KB LaTeX）
- **内容**：用全实域定理 + 已发表的类群证书，证 ICARM 曲线 4239 的 Mordell–Weil 秩恰为 32，**不假设 BSD 或 Tate–Shafarevich 有限性**。
- **读解**：**整批材料里最可独立验证的一篇**。建议优先找人看这一篇。

**[18] AxiomMath/erh-totally-real**（Lean 4 仓库，2,613 个 `.lean`，80.3 MB，Apache-2.0，commit 见 `ERHLiteratureInputs` 条目 `c578e9b`）
- **内容**：把 [16] 的推导形式化。
- **读解**：**只读三个文件**——`README.md`（2,897 B）、`external.lean`（4,725 B）、`main.lean`（4,471 B）。这三个读完，整件事的性质就定了。

**[26] Holtz, O.** *The Riemann Hypothesis for humans*（6 页，arXiv:2612.03144，2026-12-02 提交）
- **内容**：把 RH 归约到「惰性素数四次方取样的加权和单边不等式」，用 Mellin 变换 + 二次大筛 + Landau 定理搭「不等式 ⇒ 猜想」骨架。
- **读解**：**归约不是证明**——带符号有限位算术界明确 `not derived here`；全文（含写作）由 ChatGPT Astra 6.2 Max 完成。与 Alpöge/Sernau/Rubinstein 同一根线的人类可读压缩版（读解见 `读解_Holtz_给人类看的黎曼猜想_归约提纲.md`）。

**[27] Rubinstein, M. O.** *An Outline of the Shortened Proof of the Riemann Hypothesis*（49 页，expository manuscript，v1.5.7，2026-11-29）
- **内容**：把缩短版 RH 证明写成 15 步大纲（Landau 准则 → 惰性素数求和 → 正性 → 零密度 → 切比雪夫 → CM 整除 → Chowla–Selberg → Gram 行列式 → 三定理 → 主不等式 → seesaw → 二阶矩 → 乘积公式/Euler 系 → Dirichlet L）。
- **读解**：**整条证明链的第一份「人类可读完整地图」**，与方向 A/C/D 逐环对上；「永不求值的主项」「Gram 行列式」两处正是方向 C 的协体积下界与行列式夹逼（读解见 `读解_Rubinstein_缩短版RH证明大纲_15步.md`）。
- **URL**：https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf

**[19] AxiomMath/RamanujanPetersson**（Lean 4 仓库，1,261 个 `.lean`，11.5 MB）＋ *TechnicalReport.pdf*（10 页）
- **内容**：全纯尖点形式（权 k ≥ 2、任意级与特征）的 Ramanujan–Petersson 界，给出**新证明路线**（不走 Deligne 的 Kuga–Sato 紧化，改在开模曲线上走四步捷径）。
- **读解**：仓库含 `Challenge/`（只依赖 Mathlib 的证明声明，proof 处写 `sorry`）与 `Comparator/`，可用 Lean comparator 独立挑战。这是**唯一自带可复现挑战机制**的一项。
- **注意**：Abhishek Saha 的限定要记住——准确而言是「全纯尖点形式德利涅界的一条全新完整证明」，不含非全纯 Maass 形式的缓增性。

**[20] AxiomMath/DedekindZetaZeroFree**（Lean 4 仓库）
- **内容**：Cureton–Thorner 拟黎曼猜想零自由区的形式化底座。**[16] 的论证全程踩在它上面。**
- **读解（已核 ★ 2026-11-30）**：媒体所称「自研系统此前证出的戴德金 ζ 无零点区底座」——**「自研」混淆了「数学发现」与「形式化验证」**。数学判断由 Cureton 与 Thorner 做出（`README.md` / `formalization.yaml` 一手声明），Axiom 的贡献是 AxiomProver 生成 Lean 证明，不是原创数学。**[16] 经 `lakefile.toml` 声明 `require "dedekind_zeta"` 依赖本仓库（@`15f9d0d3`），并被 `main.lean`、`Lib/Analytic/*`、`New/BrumerStark/*` 等大量模块 import，全程踩在它上面已坐实。**

**[26] leanprover-community/riemann-hypothesis**（社区清理工程，2026-11 起）
- **内容**：把 Alpöge 那套 1,737 万行**改写成人类可读可维护**的版本。约 9.25 天内 1,107 个 PR、约 1,200 PR/天、1,060 open、90 贡献者（kim-em、rohanarun、Deicyde）。
- **读解**：想知道「可读版本长什么样、社区怎么分工」看这个。它的 `AGENTS.md` 有四条硬规矩：不内联只用一次的 lemma（"A lemma used once still tells the reader what that step proves"）、不砍 iff、不用长 `simp only` 换行数、不未经核对加引用。
- **状态**：读解与快照已入库。

**[27] TauCetiProject/TauCeti ＋ TauCetiRoadmap**（Lean FRO + Mathlib Initiative 孵化）
- **内容**：不是证明，是**基建**。规矩只有一条：代码全部由 AI 写，路线图与评审标准由人写，AI 之间对抗式互审。其 `ShortGRH` 路线是对 RH 证明的**重做**——配置里明写「the formal Lean proof is not to be copied」。
- **进度**：**3,799 个待证目标、0 个完成、131 个数学领域**；analytic frame 的两端（低端与高端）在 11-26 / 11-27 就位。
- **读解**：这回答了梅纳德那个问题——「能不能从证明里提炼出思想」——方式很硬：**要写路线图，就必须真的把论证拆成数学步骤，一步都蒙不过去。**

### 3.2 可读论文

**[4] Zhang, D.** *Notes on an elementary proof of Weil II from Hexagon*. arXiv:2611.30749 [math.NT], 5 页, 2026-11-23.
- **读解**：**性价比最高**——5 页，结构清楚，作者自己交代边界（无原创、elementary 只指解析核心）。

**[5] Alderliefste, F.（上传）.** *A short proof of Deligne's bound for Frobenius eigenvalues, after Alpöge*. Hexagon `2611.00789v1`, 2026-11-20.
- **读解**：作者自评「AI-generated and not well-polished」。**只作对照，不作引用依据**——要引就引 [4]。

**[6] OpenAI.** *The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane ℜs > 7/8*（199 页，2026-09-30 手稿，10-06 公布）及 11/12 短版
- **读解**：方法学源头。Alpöge 是从这批手稿里的一篇（西格尔零点插值行列式）认出「不带重数的 Stepanov 方法」。

**[21] Cureton, D. & Thorner, J.** *Report: A Quasi-Riemann hypothesis for Dedekind zeta functions*（Hexagon `2610.00200v2`，2026；Lean 化见 [20]）
- **内容**：Dedekind ζ 的零自由半平面 **Re s > 31/32**。[16] 全程用它当底垫。
- **读解**：**这条是理解 [16] 的门槛**——不知道 31/32 从哪来，就看不懂「用行列式把它推到 1/2」到底在推什么。

### 3.3 经典来源（读 [16] 必须查的原典）

**[22] Yuan, X. & Zhang, S.-W.** «On the averaged Colmez conjecture». *Ann. of Math. (2)* **187** (2018), no. 2, 533–638. DOI: 10.4007/annals.2018.187.2.4
- **勘误**：同刊 **198** (2023), no. 2, 867–878——修的是定理 2.7；`external.lean` 注明此处假定的是**定理 1.1**。
- **用途**：给主项所依赖的周期赋值（高度估计）。

**[23] Andreatta, F.; Goren, E. Z.; Howard, B.; Madapusi Pera, K.** «Faltings heights of abelian varieties with complex multiplication». *Ann. of Math. (2)* **187** (2018), no. 2, 391–531. DOI: 10.4007/annals.2018.187.2.3
- **用途**：averaged Colmez 的第二条来源。**已核（★ 2026-11-30）：** 论文侧（摘要 + `introduction.tex` L90 + `literature.tex` L15）并列引 [22] 与 [23]，但 [23] 是同一公式的**独立证明**（原话 `proved independently by`）；Lean 侧 `external.lean` 只声明 [22] Theorem 1.1 作公理，因两来源证同一公式、取其一即充分——**非缺口、非漏引用，是严谨的并列挂名**。

**[24] Dasgupta, S. & Kakde, M.** «On the Brumer–Stark conjecture». *Ann. of Math. (2)* **197** (2023), no. 1, 289–388. DOI: 10.4007/annals.2023.197.1.5
- **用途**：误差项里 Selmer 群的上界（away from 2）。

**[25] Dasgupta, S.; Kakde, M.; Silliman, J.; Wang, J.** «The Brumer–Stark conjecture over Z». arXiv:2310.16399 (2023).
- **用途**：同上，补素数 2 处。**注意：这是预印本，不是期刊论文**——媒体称「三项顶刊定理」时，这一条口径不合。

**[7] Deligne, P.** «La conjecture de Weil. I». *Publ. Math. IHÉS* **43** (1974), 273–307. DOI: 10.1007/BF02684373
- **注意**：**35 页**（不是 150 页）。[19] 给出的就是它的一条新证明路线。

**[8] Deligne, P.** «La conjecture de Weil. II». *Publ. Math. IHÉS* **52** (1980), 137–252.
- **用途**：权重理论；[4] 的 Remark 1.3 指向这里。

**[9] Bombieri, E.** «Counting points on curves over finite fields (d'après S. A. Stepanov)». *Séminaire Bourbaki* **430**，Lecture Notes in Math. **383** (1974), 234–241.
- **用途**：`grh-lean` 里三处引用它（`MainInequality`、`RootLemma`、`DefectCount`）——**「新证明接在旧谱系上」的直接证据**。

**[10] Stepanov, S. A.** «On the number of points of a hyperelliptic curve over a finite prime field». *Izv. Akad. Nauk SSSR Ser. Mat.* **33** (1969).
- **用途**：本次全篇的方法祖先。`grh-lean` 的 `New.stepanov_count` 就是它的形式化。
- **注意**：卷页号需按原文核对。

**[11] Schoenfeld, L.** «Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II». *Math. Comp.* **30** (1976), 337–360, Theorem 10.
- **内容**：$\lvert \psi(x) - x \rvert < \sqrt{x}\log^2 x/(8\pi)$（x ≥ 73.2）与 RH 等价。
- **读解**：把抽象命题锚到一条能在旧论文里逐字查到的显式不等式。数值核过：$x \le 10^6$ 时处处成立，最紧处 x = 96，右边只比左边大 1.24 倍。

**[28] Platt, D. J. & Trudgian, T. S.** «The Riemann hypothesis is true up to $3\cdot 10^{12}$». *Bull. Lond. Math. Soc.* **53** (2021), no. 3, 792–797.
- **用途**：数值验证的当前基准线。任何「证明」都要与它不矛盾。

### 3.4 平行进展与公共表态（跟踪用，不必精读）

**[12] Masullo, A. M.** *The Music of the Primes*（940 页手稿，2026-11-20 由 Vakil 在博客贴出）
- **读解**：**主定理陈述空缺**；另有正性判据自相矛盾。作者自述「远未达投稿状态」。

**[13] Nielsen**（PhilArchive 预印本，2026-11-20，未评审）
- **内容**：主张 Alpöge 证明无效，三条理由：`anyGeometry` 恒真 + `geoDegenerate` + 高度自反。
- **读解**：第一条与独立核查一致（`anyGeometry = fun _ _ _ => True`）；「消融实验」我们未复现。

**[14] Calegari, F.** «Initial Thoughts on RH»（2026-11-23）与 «Some Clarifications»（2026-11-12），`galoisrepresentations.org`
- **读解**：不是数学文献，是**制度与分寸的样本**。「证明与理解已是两回事」这句在 2026 年才成立。

**[15] Maynard, J. / Brady Haran（Numberphile）.** 访谈, 2026-11-27.
- **内容**：确认相信证明成立；「包含一个对德利涅成果的更简单新证明」；「此前没人接近过这条路径」；瓶颈转向人类理解。

**[29] 刘若川**（中科院院士、北大数学科学学院院长）在第 42 届 CMO 闭幕式上的总结发言，2026-11-29，华南师大附中。
- **内容（据南都现场报道）**：「新的研究范式已经产生——**黎曼猜想的解决是人机协作用了一个多月时间完成的**。」并称「未来解题技巧已经变得越来越不重要」。
- **读解**：**不是文献，但是迄今规格最高的一次公开定性**——一位院士、一位院长、p 进霍奇理论的建立者，用「解决」二字，并归因「人机协作」。时长可核：10-06 → 11-20 为 45 天，与「一个多月」相符。
- **注意**：**无讲话全文**，所有引述只能到记者转述层；且元宝的 AI 摘要**完全漏掉了这一句**（见《读解_刘若川CMO闭幕式讲话_元宝摘要核验.md》）。

**[30] Sutherland, A. V.** `math.mit.edu/~drew/shortgrh/`（验证页，2026-11-27 17:27）
- **内容**：对短版（803 / 794 模块）的完整独立验证：双机、三内核、comparator、Schoenfeld 界。
- **读解**：与我方 `skyboyhjj.github.io/riemann-hypothesis-lean`（验原版 175,187 模块）**互补**：他验短版、我们验原版；唯一硬对账点是 compact build 的 **9,843 jobs**，两处一致。

---

## §4 引用速查

以下 BibTeX **逐字取自 `erh-preprint/references.bib`**（101 条中抽出 16 条关键条目），可直接粘贴。

```bibtex
@misc{AlpogeRemark,
  author = {Alp{\"o}ge, Levent},
  title = {A remark on the {R}iemann hypothesis},
  year = {2026},
  note = {Preprint and Lean 4 formalization, \url{https://alpo.ge/remark.pdf}}
}

@misc{AlpogeGRH,
  author = {Alp{\"o}ge, Levent},
  title = {The {G}eneralized {R}iemann {H}ypothesis for {D}irichlet {$L$}-functions, in {L}ean 4},
  year = {2026},
  note = {Readable edition, \url{https://github.com/lsernau/grh-lean}, with Claude}
}

@misc{ERHLiteratureInputs,
  author = {{Axiom Math}},
  title = {The extended {R}iemann hypothesis for totally real fields, in {L}ean~4},
  year = {2026},
  note = {Lean~4 repository, \url{https://github.com/AxiomMath/erh-totally-real}, commit \texttt{c578e9b}}
}

@misc{CuretonThorner,
  author = {Cureton, Dean and Thorner, Jesse},
  title = {Report: {A} {Q}uasi-{R}iemann hypothesis for {D}edekind zeta functions},
  year = {2026},
  note = {Hexagon preprint 2610.00200v2, \url{https://hexagonmath.org/2610.00200v2}; Lean 4 formalization at \url{https://github.com/AxiomMath/DedekindZetaZeroFree}}
}

@article{YuanZhang,
  author = {Yuan, Xinyi and Zhang, Shou-Wu},
  title = {On the averaged {C}olmez conjecture},
  journal = {Ann. of Math. (2)},
  volume = {187},
  year = {2018},
  number = {2},
  pages = {533--638},
  doi = {10.4007/annals.2018.187.2.4},
  note = {Erratum: Ann. of Math. (2) \textbf{198} (2023), no.~2, 867--878}
}

@article{AGHMP,
  author = {Andreatta, Fabrizio and Goren, Eyal Z. and Howard, Benjamin and Madapusi Pera, Keerthi},
  title = {Faltings heights of abelian varieties with complex multiplication},
  journal = {Ann. of Math. (2)},
  volume = {187},
  year = {2018},
  number = {2},
  pages = {391--531},
  doi = {10.4007/annals.2018.187.2.3}
}

@article{DasguptaKakde,
  author = {Dasgupta, Samit and Kakde, Mahesh},
  title = {On the {B}rumer--{S}tark conjecture},
  journal = {Ann. of Math. (2)},
  volume = {197},
  year = {2023},
  number = {1},
  pages = {289--388},
  doi = {10.4007/annals.2023.197.1.5}
}

@misc{DKSW,
  author = {Dasgupta, Samit and Kakde, Mahesh and Silliman, Jesse and Wang, Jiuya},
  title = {The {B}rumer--{S}tark conjecture over {$\mathbb Z$}},
  year = {2023},
  note = {Preprint, \href{https://arxiv.org/abs/2310.16399}{arXiv:2310.16399}}
}

@article{DeligneWeilI,
  author = {Deligne, Pierre},
  title = {La conjecture de {W}eil. {I}},
  journal = {Publ. Math. Inst. Hautes \'Etudes Sci.},
  volume = {43},
  year = {1974},
  pages = {273--307},
  doi = {10.1007/BF02684373}
}

@article{Landau,
  author = {Landau, Edmund},
  title = {Neuer {B}eweis des {P}rimzahlsatzes und {B}eweis des {P}rimidealsatzes},
  journal = {Math. Ann.},
  volume = {56},
  year = {1903},
  pages = {645--670}
}

@incollection{Bombieri,
  author = {Bombieri, Enrico},
  title = {Counting points on curves over finite fields (d'apr\`es {S}. {A}. {S}tepanov)},
  booktitle = {S\'eminaire {B}ourbaki, 25e ann\'ee (1972/1973), {E}xp. {N}o. 430},
  series = {Lecture Notes in Math.},
  volume = {383},
  pages = {234--241},
  publisher = {Springer, Berlin},
  year = {1974}
}

@article{KP,
  author = {Kazhdan, David A. and Patterson, Samuel J.},
  title = {Metaplectic forms},
  journal = {Publ. Math. Inst. Hautes \'Etudes Sci.},
  volume = {59},
  year = {1984},
  pages = {35--142}
}

@article{KatzMessing,
  author = {Katz, Nicholas M. and Messing, William},
  title = {Some consequences of the {R}iemann hypothesis for varieties over finite fields},
  journal = {Invent. Math.},
  volume = {23},
  year = {1974},
  pages = {73--77},
  doi = {10.1007/BF01405203}
}

@article{PlattTrudgian,
  author = {Platt, Dave J. and Trudgian, Timothy S.},
  title = {The {R}iemann hypothesis is true up to {$3\cdot 10^{12}$}},
  journal = {Bull. Lond. Math. Soc.},
  volume = {53},
  year = {2021},
  number = {3},
  pages = {792--797}
}

@article{SillimanHMF,
  author = {Silliman, Jesse},
  title = {Group ring valued {H}ilbert modular forms},
  journal = {Res. Number Theory},
  volume = {10},
  year = {2024},
  number = {2},
  pages = {Paper No. 38},
  doi = {10.1007/s40993-024-00526-5},
  note = {arXiv:2009.14353v2}
}

@misc{OpenAIQRH,
  author = {{OpenAI}},
  title = {The {Q}uasi-{R}iemann {H}ypothesis},
  year = {2026},
  note = {Shorter proof of the $11/12$ region, 5 October 2026}
}
```

**中文行文里的简写格式**（本表内部使用）：

> Alpöge, *A remark on the Riemann hypothesis*（2026）；Axiom Math, *Report: ERH for Dedekind zeta functions of totally real fields*（2026，`erh-preprint`）；Yuan–Zhang, *Ann. of Math.* **187** (2018), 533–638, Thm 1.1（勘误见 **198** (2023) 867–878）；Dasgupta–Kakde, *Ann. of Math.* **197** (2023) 289–388, Thm 1.3；Dasgupta–Kakde–Silliman–Wang, arXiv:2310.16399, Thm 1.1；Cureton–Thorner, Hexagon `2610.00200v2`（2026）。

> 要 ZHANG 那篇：Zhang, D., *Notes on an elementary proof of Weil II from Hexagon*, arXiv:2611.30749 (2026-11-23).

---

## §5 跟踪建议

### 5.1 阅读顺序（按投入产出比）

| 序 | 读什么 | 页数/体量 | 为什么 |
| --: | :-- | :-- | :-- |
| 1 | **[4] Zhang, arXiv:2611.30749** | 5 页 | 最短、最完整、可读的数学证明；一次看懂「极简」到底简在哪 |
| 2 | **[16] paper.pdf 的摘要 + `sections/scope.tex`** | 数页 | 看清全实域 ERH 的适用范围与假设边界；「Report」二字在此 |
| 3 | **[18] 三个文件：README + external.lean + main.lean** | 约 12 KB | 三条公理、七条定理、条件边界，读完这件事的性质就定了 |
| 4 | **[1] remark.pdf 正文第三段 + 脚注 3** | 约 1 页 | 一手思路；比任何转述都硬 |
| 5 | **[17] rank32 论文** | 33 万字符 | **最容易在几周内收到外部意见的一块**，值得找人独立核 |
| 6 | **[11] Schoenfeld 1976 Thm 10** | 1 条定理 | 把 RH 变成一条可查的不等式，便于向非专家解释 |
| 7 | **[3] grh-lean 的 GUIDE + Statements + Main** | 约 30 页 | 看懂五个定理如何归约到一个核心 |
| 8 | **[3] `New/Reduction/MainInequality.lean` 头部** | 数页 | 全篇收口处；输入、相消、误差都在这里 |
| 9 | **[21] Cureton–Thorner 31/32** | — | 不知道 31/32 从哪来，就看不懂 [16] 在推什么 |
| 10 | **[27] TauCetiRoadmap/ShortGRH 的 `GRH.toml` 与 `PROGRESS.md`** | 30 KB | 看「重做」路线怎么拆 3,799 个目标 |

### 5.2 不必读的

| 对象 | 理由 |
| :-- | :-- |
| 原版 1,737 万行 | 零注释，175,187 个文件；结构测绘已给出入口 |
| Masullo 940 页 | 主定理陈述空缺 |
| Hexagon `2611.00789` | AI 生成未打磨，同内容有 [4] 的可读版 |
| `inputs.tex`（150,570 B）通读 | 只在怀疑某条输入陈述不忠实时定向查 |
| 媒体二次解读 | 除本表已核者，其余多为转述 |

### 5.3 待跟踪的问题

| 问题 | 现在的位置 | 下一步看什么 |
| :-- | :-- | :-- |
| 「真实几何」那一环是否真有桥接 | `anyGeometry` 字面 0 次（短版）；`oAt_any` 只要 `Lam3`、`oAt_geoOf` 多要 `IsGeoOf` | 第三方独立审计 `oAt_geoOf` 的构造 |
| [16] 三条输入的 Lean 陈述是否忠实于原文 | `external.lean` 注释齐全，但只核到书目层 | 比对 `sections/inputs.tex` 与原文定理逐条 |
| ~~论文侧引 [22]+[23] 两条，Lean 侧只声明 [22] 一条~~ ✅ 已核（2026-11-30） | AGHMP 是同一公式的**独立证明**（`proved independently by`），Lean 取 Yuan–Zhang Thm 1.1 其一充分 | 非缺口 |
| ICARM 4239 秩恰为 32 | 仅 [17] 一篇 | 找做下降计算的人独立复核 |
| Lib 几何（Shimura/étale/Galois/Kisin）是「弱化替身」，与标准上同调的比较同构缺席 | 各文件头明写 "substitute/replace/only…/not stated"（方向 D 已读） | 判「主证明是否无需退出自建函子上同调体系」（语义层，方向 E） |

### 5.4 「这一族方法能走多远」的判据

三次事件（Alpöge、Axiom 的 ERH、Axiom 的 RP）都落在同一族：**行列式夹逼 + 零自由区**。由此可用的判据是：

> 凡能用「CM 阿贝尔簇高度公式（averaged Colmez 类）+ Selmer 群上界（Brumer–Stark 类）」控制误差项的域，都可以试；不能用这两块输入的域，就搬不过去。

这条判据比任何标题都稳——**它给的是「下一次可能出现在哪」的位置，而不是「AI 又变强了」的情绪。**

---

## §6 尚未核的清单

| 项 | 状态 |
| :-- | :-- |
| [16] 全实域 ERH 的数学正确性 | **未判**。条件于三条已发表定理，须外部独立重编译与同行评审 |
| [17] rank 32 的算术断言 | **未判**。这是最该优先找第三方核的一项 |
| [19] RP 新路线（四步：算术化为幂和 / 开曲线几何匹配 / Weil II 控主项 / Turán 平均反证） | 只读到技术报告与 README 层面，未核细节 |
| [26] 社区的 1,107 个 PR 具体改了什么 | 只核了数量与 `AGENTS.md` 的四条规矩 |
| [27] TauCeti 的 3,799 个目标是否覆盖完整论证 | 只核了数目与状态分布，未核覆盖性 |
| Deligne 1974 是否真有「一般情形并不比这难多少」一句 | **未确证**（媒体引语） |
| 「三位定理」中第三条的发表状态 | arXiv:2310.16399 是预印本；是否已正式发表未核 |
| grh-lean 的 Lib 几何「替身」是否够用（主证明是否在自建函子上同调体系内闭合，无需与标准 étale/晶体上同调对接） | **未判**（方向 D 已读弱化，语义层留待方向 E） |

---

**维护约定**：本表只记「已核到出处」的内容。凡未经一手核对的，一律进 §6，不进 §1–§3。新增条目请沿用编号，不改旧号。
