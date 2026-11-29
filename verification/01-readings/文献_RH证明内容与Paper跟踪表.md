# 黎曼猜想 · 证明内容与 Paper 跟踪表

**2026-11-29 汇总 · 从本会话十余份读解中抽取**

> 用途：跟踪这次 RH 证明的**数学内容**与**可读文献**，不重复新闻、不重复读解里的论证展开。
> 每一条内容都标出处；每一篇 Paper 都标「读到哪、值不值得读、缺什么」。

---

## §0 怎么用这份表

| 想知道 | 看哪一节 |
| :-- | :-- |
| 这份证明的结构是什么、核心是哪个命题 | §1 |
| 每一条数学内容的出处与可靠性 | §2 |
| 现在有哪几篇能读的东西 | §3 |
| 先读什么、哪些不必读 | §4 |
| 引用格式 | §5 |
| 哪些还没核 | §6 |

---

## §1 证明内容地图

### 1.1 主干：五个定理，一个核心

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

Alpöge 自己在 `remark.pdf` 里写下的那句（本会话核到的一手原文）：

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

`New/` 的七个目录就是把这条路线实现出来：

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

与主线**并行**的一支，独立成篇。Alpöge 在 `remark.pdf` 的**脚注 3** 里给出思路，全文就这一段：

> 对 h 先求 $\sum_{h,x_1,\dots,x_k} t(x_1)\cdots t(x_k)\, e_q\bigl(h(x_1 x_2+\cdots+x_{k-1}x_k)\bigr)$ 的和……二次型系数由 Bertini 从中同调给出确定符号，正好对上右边的零模 M^k，而余项 R 是「平方根量级」——如 Katz 所说，把 Parseval 迭代 k 次；符号相反意味着逆根不相消，QED；再向量化以升维。

时间线条目（同一文件）：

> 3. 10/19/26+: qN = M^k + R, using x_1 x_2 + ... + x_{k-1} x_k
> 4. 10/6/26+: W(1_S) ≥ 0 via a determinant, **interpret as Stepanov with multiplicity one again**; bootstrap!!

**这就是「极简新证明」的全部骨架**：把点数拆成主项与余项，迭代 Parseval 压余项，Bertini 定符号排除相消。

Zhang 的 5 页论文把这个展开成正式证明，主定理是 A¹ 情形：

> 设 E 是 A¹ over F_q 上点态权 ≤ w 的 lisse Q̄_ℓ-层，则 H¹_c(A¹ over F̄_q, E) 上每个 Frobenius 特征值 α 满足：
>
> $$\lvert\iota(\alpha)\rvert \le q^{(w+1)/2}$$

**关键限定（Zhang 原话）**：「elementary」只修饰**解析核心**；ℓ-adic 上同调、迹公式（Grothendieck–Lefschetz）、Artin 消失定理、Deligne 的 perverse weak Lefschetz **一件都没省**。

### 1.5 一个可对照的算术推论

短版之外，Sutherland 另做 `schoenfeld-rh-lean`，证了：

> |ψ(x) − x| < √x·log²x/(8π) 对所有 x ≥ 73.2 成立，与 RH 等价。

我们筛到 $10^6$ 核过：界处处成立，**最紧处 x = 96，右边只比左边大 1.24 倍**（几乎撑满）；故常数不能收紧，写错则最小处立刻暴露。

---

## §2 逐条出处与可靠性

| 内容 | 出处 | 可靠性 |
| :-- | :-- | :-- |
| 五个定理归约到一个 `New.grh` | `grh/src/Main.lean`（五行可肉眼核） | ★ 严格 |
| 三个主定理 A/B/C 与 `star_inequality` | `grh/GUIDE.md`、`INDEX.md` | ★ 严格 |
| 参数范围表（m、r、t、s、T） | `grh/GUIDE.md` | ★ 严格 |
| `New/` 七个目录的行数 | 本会话全量 `wc -l`（commit `72fead10`） | ★ 严格 |
| 「用 theta lift 链模拟 Stepanov 重数、链长 √X」 | Alpöge `remark.pdf` 正文 | ★ 严格（一手） |
| 「Stepanov with multiplicity one」 | `remark.pdf` 时间线条目 4 | ★ 严格（一手，胜过二手报道） |
| 脚注 3 的 Deligne 界骨架 | `remark.pdf` 脚注 3 | ★ 严格（一手） |
| Zhang 主定理陈述与限定 | `arXiv:2611.30749` Theorem 1.1 + 引言 | ★ 严格 |
| 「elementary 只修饰解析核心」 | 同上，逐字 | ★ 严格 |
| Schoenfeld 界与 RH 等价 | `schoenfeld-rh-lean` + `shortgrh` 页 | ★ 严格 |
| 界的最紧点在 x = 96 | 本会话筛法实算（$x \le 10^6$） | ★ 严格（数值） |
| 「历史上这条路已有三种证明，全依赖 tensor power trick」 | 元宝转述，未见原文 | 未确证 |
| 「150 页压成 6 页」 | 低权威自媒体 | 已判为不可信 |

---

## §3 Paper 清单

按「一次性材料 → 可读论文 → 参考专著」排。

### 3.1 原始声明与形式化（必看，但挑着看）

**[1] Alpöge, L.** *remark*（4 页，2026-11-20）. `https://alpo.ge/remark.pdf`
- **内容**：自述发现经过 + 核心思路（theta lift 链 / √X）+ 20 条时间线 + 7 条脚注（含 Deligne 界）。
- **读解**：全篇最值钱的是**正文第三段**与**脚注 3**，其余是个人叙述与致谢。
- **状态**：我们已逐段核（`pdftotext` 抽出 13,094 字符），正文与脚注均引用过。
- **注意**：不是论文，没有定理陈述，也没有参考文献体例。

**[2] Alpöge, L. × Claude.** *riemann-hypothesis-lean*（仓库，14 卷，175,187 个 `.lean`，1,737 万行，**零注释**）
- **内容**：完整的 RH + GRH 形式化。
- **读解**：**不建议通读**。唯一入口是 `Main.lean`（五行）与 `#print axioms`。
- **状态**：我们做过结构测绘（203 层、753,261 边、0 环、闭包 175,186/175,187）。

**[3] Sernau, L. × Claude.** *grh-lean*（`github.com/lsernau/grh-lean`，commit `72fead10`，2026-11-25）
- **内容**：同一批定理的**重写版**。两版：可读版 803 文件 / 299,899 行 code；紧凑版 794 文件 / 76,147 行 code。
- **读解**：**这是目前最值得读的形式化产物**。入口是 `grh/GUIDE.md`（27 KB，含参数表与读法顺序）、`Statements.lean`（只 import Mathlib）、`Main.lean`（五行）。
- **状态**：我们读过 GUIDE、Statements、Main、源码卫生（`anyGeometry` 0 次、`sorry` 0 处、`Prop := True` 0 处），读过目录分布与行数。

### 3.2 可读论文（本次新增，优先级最高）

**[4] Zhang, D.** *Notes on an elementary proof of Weil II from Hexagon*. arXiv:2611.30749 [math.NT], 5 页, 2026-11-23.
- **内容**：把 Alpöge 脚注 3 的 Deligne 界写成人类可读的完整证明（A¹ 情形 + Abhyankar 映射 + Laumon 推出一般情形）。
- **读解**：**当前性价比最高的一篇**——5 页，结构清楚（Theorem 1.1 / Remark 1.2 / Remark 1.3 / Proposition 1.5 / 证明），且作者自己交代了边界（无原创、elementary 只指解析核心）。
- **状态**：全文读过（25,697 字符），主定理与限定逐字核过。
- **引用**：见 §5。

**[5] Alderliefste, F.（上传）.** *A short proof of Deligne's bound for Frobenius eigenvalues, after Alpöge*. Hexagon `2611.00789v1`, 2026-11-20.
- **内容**：AI 生成的完整展开稿，Zhang 论文的底稿。
- **读解**：作者自评「AI-generated and not well-polished」。**建议只作对照，不作引用依据**——要引就引 [4]。
- **状态**：仅核过摘要与上传者信息，未读全文。

**[6] OpenAI.** *The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane ℜs > 7/8*（199 页，手稿 2026-09-30，公布 10-06）及其 11/12 短版（49 页）
- **内容**：ζ 与所有 Dirichlet L 函数在 re s > 7/8 无零点；配套排除 Landau–Siegel 零点的统一对数区域。
- **读解**：与本项目的关系是**方法学源头**——Alpöge 是从这批手稿里的一篇（西格尔零点插值行列式）认出「不带重数的 Stepanov 方法」。
- **状态**：未读原文，只核过公告与多方报道。

### 3.3 经典文献（读证明时要查的原典）

**[7] Deligne, P.** «La conjecture de Weil. I». *Publ. Math. IHÉS* **43** (1974), 273–307. DOI: 10.1007/BF02684373
- **内容**：Weil 猜想的完整证明（含最关键的特征值绝对值）。
- **注意**：**35 页**（不是 150 页）。
- **读解**：与本次关系 = 被「更简单地重证」的那个对象。

**[8] Deligne, P.** «La conjecture de Weil. II». *Publ. Math. IHÉS* **52** (1980), 137–252.
- **内容**：权重理论（theory of weights）、交截复形的纯性、extraordinary direct images 的权重。
- **读解**：[4] 的 Remark 1.3 与 Théorème 3.3.1 都指向这里。

**[9] Bombieri, E.** «Counting points on curves over finite fields». *Sém. Bourbaki* **430** (1973).
- **内容**：Stepanov 方法证曲线情形 RH 的经典综述。
- **读解**：`grh-lean` 里三处引用它（`MainInequality`、`RootLemma`、`DefectCount`）——**这是「新证明接在旧谱系上」的直接证据**。

**[10] Stepanov, S. A.** «On the number of points of a hyperelliptic curve over a finite prime field». *Izv. Akad. Nauk SSSR Ser. Mat.* **33** (1969).（英译见 *Math. USSR Izv.* **3**）
- **内容**：用辅助多项式与重数计数证曲线情形 RH 的初等方法。
- **读解**：本次全篇的方法祖先。`grh-lean` 的 `New.stepanov_count` 就是它的形式化（`E * q ≤ deg Φ`）。
- **注意**：卷页号需按原文核对，本条页码未逐一核。

**[11] Schoenfeld, L.** «Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II». *Math. Comp.* **30** (1976), 337–360, Theorem 10. DOI: 10.1090/S0025-5718-1976-0457374-X
- **内容**：|ψ(x) − x| < √x·log²x/(8π)（x ≥ 73.2）与 RH 等价。
- **读解**：这是把「抽象命题」锚到「一条能在旧论文里逐字查到的显式不等式」的抓手；也是把 RH 变成「可援引」的东西。

### 3.4 平行进展与质疑（跟踪用，不必精读）

**[12] Masullo, A. M.** *The Music of the Primes*（940 页手稿，2026-11-20 由 Vakil 在博客贴出）
- **内容**：纯人类、历时约 12 年的 GRH 证明尝试。
- **读解**：**主定理陈述空缺**（第 13.3.1.2 号定理只有标题与三条待办脚注）；另有正性判据自相矛盾。作者自述「远未达投稿状态」。
- **状态**：我们核过结论处与若干关键节。

**[13] Nielsen, [PhilArchive 预印本]（2026-11-20，未评审）**
- **内容**：主张证明无效，三条：`anyGeometry` 恒真 + `geoDegenerate` + 高度自反。
- **读解**：第一条与我们独立查过的 `anyGeometry = fun _ _ _ => True` 对得上；但其「消融实验」（删掉该字段仍可编译、真几何下高度估计失效）我们未复现。
- **状态**：核过主张与部分技术细节，未读全文。

**[14] Calegari, F.** «Initial Thoughts on RH»（2026-11-23）与 «Some Clarifications»（2026-11-12），`galoisrepresentations.org`
- **内容**：不批评 Alpöge 的理由（他宣称的是「找到」而非「发现」）；对 Vakil 发布 Masullo 手稿的批评；脚注 3 自承「我不知该如何评判这成果的分量」。
- **读解**：不是数学文献，是**制度与分寸的样本**。「证明与理解已是两回事」这句在 2026 年才成立。
- **状态**：第一篇英文原文全文核过（18 处关键句逐段对照中译）；第二篇原文未取得。

**[15] Maynard, J. / Brady Haran（Numberphile）.** 访谈, 2026-11-27. `https://youtu.be/FMJrEzK1wz4`
- **内容**：确认相信证明成立；指出「包含一个对德利涅成果的更简单新证明」；「此前没人接近过这条路径」；瓶颈转向人类理解。
- **读解**：本会话通过返朴中译读解；**英文原声未取得**（网络不可达）。
- **状态**：中译全文核过，7 项关键点与 [4] 对上。

### 3.5 第三方验证文件（可引用）

**[16] Sutherland, A.** *Verification files for the shorter Lean proof of RH and of GRH for Dirichlet L-functions*, 2026-11-27. `https://math.mit.edu/~drew/shortgrh/`
- **内容**：短版 `grh-lean` 的独立验证页（TCB / 命题 / 内核层 + 行数口径）；另附 `schoenfeld-rh-lean`（§1.5 的显式界）。
- **状态**：行数口径已对照（见 `对比_Sutherland短版验证页_与_RH-VERIFY站.md`）。

**[17] Sutherland, A.** *Verification files for the Lean proof of the Riemann Hypothesis*, 2026-11-25. `https://math.mit.edu/~drew/grh/`
- **内容**：原版 `riemann-hypothesis-lean` 的独立验证页。
- **状态**：仅作对照，未深读。

---

## §4 跟踪建议

### 4.1 阅读顺序（按投入产出比）

| 序 | 读什么 | 页数/体量 | 为什么 |
| --: | :-- | :-- | :-- |
| 1 | **[4] Zhang, arXiv:2611.30749** | 5 页 | 最短、最完整、可读的数学证明；一次看懂「极简」到底简在哪 |
| 2 | **[1] Alpöge remark.pdf 的正文第三段 + 脚注 3** | 约 1 页 | 一手思路；比任何转述都硬 |
| 3 | **[11] Schoenfeld 1976 Thm 10** | 1 条定理 | 把 RH 变成一条可查的不等式，便于向非专家解释 |
| 4 | **[3] grh-lean 的 GUIDE + Statements + Main** | 约 30 页 | 看懂五个定理如何归约到一个核心 |
| 5 | **[3] `New/Reduction/MainInequality.lean` 头部** | 数页 | 全篇收口处；输入、相消、误差都在这里 |
| 6 | **[7] Deligne 1974** 的引言与主定理陈述 | 数页 | 知道被「更简单重证」的原对象长什么样 |
| 7 | **[3] `New/UpperBound/ElementaryDivisors/`** | 10 文件 / 8,308 行 | 想看 Stepanov 的形式化实现（`RootLemma` 的 `stepanov_count`）时再进 |

### 4.2 不必读的

| 对象 | 理由 |
| :-- | :-- |
| 原版 1,737 万行 | 零注释，175,187 个文件；结构测绘已给出入口，通读无收益 |
| Masullo 940 页 | 主定理陈述空缺，读了也得不到结论 |
| Hexagon `2611.00789` | AI 生成未打磨，同内容有 [4] 的可读版 |
| 元宝/媒体的二次解读 | 除本表已核者，其余多为转述 |

### 4.3 三个待跟踪的问题

| 问题 | 现在的位置 | 下一步看什么 |
| :-- | :-- | :-- |
| 「真实几何」那一环是否真有桥接 | ✅ 已核（2026-11-29）：短版无几何谓词抽象，真实几何论证（`sphericalCompat_std` + `frame_theorem`）直接进链 | 见 `读解_方向B_anyGeometry替代物语义层.md`；「桥接定理本身是否名副其实」移到 Lib 层（方向 D） |
| 那篇 Deligne 界论文是否被同行接受 | arXiv 预印本，11-23 提交，5 页 | 看 arXiv 引用、MathOverflow/X 上的讨论 |
| 五定理之外的 GRH 边界 | 后三个定理不管 `re s ≤ 0` 的零点 | 看 `Statements.lean` 的四个定义与 Mathlib 的 `RiemannHypothesis` 是否同型 |

---

## §5 引用速查

可直接复制的纯文本（数学惯例）：

```
[1] L. Alpöge, remark on the Riemann Hypothesis (with Claude), 20 Nov 2026.
    https://alpo.ge/remark.pdf

[2] L. Alpöge, with Claude, riemann-hypothesis-lean: a Lean proof of RH and GRH
    for Dirichlet L-functions (14 volumes, 175,187 .lean files, zero comments).
    https://github.com/CocoSgt/riemann-hypothesis-lean

[3] L. Sernau, with Anthropic colleagues and Claude, grh-lean: a short Lean 4
    proof of GRH for Dirichlet L-functions, commit 72fead10, 25 Nov 2026.
    https://github.com/lsernau/grh-lean

[4] D. Zhang, Notes on an elementary proof of Weil II from Hexagon,
    arXiv:2611.30749 [math.NT], 23 Nov 2026.

[5] F. Alderliefste (uploader), A short proof of Deligne's bound for Frobenius
    eigenvalues, after Alpöge, Hexagon 2611.00789v1, 20 Nov 2026.

[6] OpenAI, The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane ℜs > 7/8,
    manuscript dated 30 Sep 2026, released 6 Oct 2026.

[7] P. Deligne, La conjecture de Weil. I, Publ. Math. IHÉS 43 (1974), 273-307.

[8] P. Deligne, La conjecture de Weil. II, Publ. Math. IHÉS 52 (1980), 137-252.

[9] E. Bombieri, Counting points on curves over finite fields,
    Sém. Bourbaki 430 (1973).

[10] S. A. Stepanov, On the number of points of a hyperelliptic curve over a
    finite prime field, Izv. Akad. Nauk SSSR Ser. Mat. 33 (1969).

[11] L. Schoenfeld, Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II,
    Math. Comp. 30 (1976), 337-360, Theorem 10.
    https://doi.org/10.1090/S0025-5718-1976-0457374-X

[12] A. M. Masullo, The Music of the Primes (manuscript, 940 pp.), 2026.
    https://sites.google.com/view/tmotp/statements

[13] Nielsen, PhilArchive preprint, 20 Nov 2026 (unreviewed).

[14] F. Calegari, Initial Thoughts on RH, 23 Nov 2026.
    https://galoisrepresentations.org/2026/11/23/initial-thoughts-on-rh/

[15] J. Maynard, interviewed by B. Haran (Numberphile), 27 Nov 2026.
    https://youtu.be/FMJrEzK1wz4

[16] A. Sutherland, Verification files for the shorter Lean proof of RH and of
    GRH for Dirichlet L-functions, 27 Nov 2026.
    https://math.mit.edu/~drew/shortgrh/

[17] A. Sutherland, Verification files for the Lean proof of the Riemann
    Hypothesis, 25 Nov 2026. https://math.mit.edu/~drew/grh/
```

---

## §6 尚缺与待核

| 项 | 状态 | 需要什么 |
| :-- | :-- | :-- |
| Stepanov 1969 的准确卷页 | 未逐一核 | 查 Izv. Akad. Nauk 原文或 Math. USSR Izv. 英译 |
| Deligne Weil II 的准确页数 | 记为 137–252（115 页），未二次核 | 查 Publ. Math. IHÉS 52 目录 |
| OpenAI quasi-RH 两篇的准确标题与页数 | 只有二手转述 | 取其手稿或 arXiv 版 |
| Hexagon `2611.00789` 全文 | 只核摘要 | 若需对照 Zhang 的方法差异再读 |
| Nielsen 全文 | 只核三条主张 | PhilArchive 页面 |
| Maynard 访谈英文原声 | 未取得 | YouTube 不可达；可用字幕站或返朴译本对照 |
| `New/` 里是否存在 `anyGeometry` 的替代物 | ✅ 已核语义层（2026-11-29）：无替代物——重构掉了几何谓词抽象层，真实几何论证直接进链 | 见 `读解_方向B_anyGeometry替代物语义层.md` |

---

**一句话**：这份表现在最短的可读入口是 **Zhang 的 5 页**，最硬的原始思路是 **Alpöge 的脚注 3**，最完整的形式化结构入口是 **grh-lean 的 GUIDE + Main**——三条加起来不到 40 页，而原版是 1,737 万行。
