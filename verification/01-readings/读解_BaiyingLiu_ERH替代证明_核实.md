# 读解：Baiying Liu《An alternative proof of the extended Riemann hypothesis for Dedekind zeta functions》

> 对象：Baiying Liu. *An alternative proof of the extended Riemann hypothesis for Dedekind zeta functions*. arXiv:2612.21460v1 [math.NT]（交叉 math.RT），14 Dec 2026。
> 读解日期：2026-12-19。材料：arXiv abs 页 + v1 PDF（164 KB，目录止于 §21.9 第 184 页，另有参考文献）。
> 抓取范围留痕：本读解核到「元数据 + 摘要 + 目录 + §1 引言 + §1.1 依赖说明」层；正文 §4–§21 约 190 页技术论证**未逐节核**（见 §6）。

## §0 定性 + 一句话结论

**体裁：论文本体（未形式化的数学证明主张），不是报道、不是形式化仓库。** 单作者提出一份「扩展黎曼假设（ERH）的替代证明」，方法融合 Alpöge 的余体积比较与 OpenAI 的 adele 比较 / 张量谱几何；作者在 arXiv Comments 里自陈「Lean formalization of this paper is in progress」。

**一句话结论：这是「提出」（propose）而非「已证」——单作者、尚未 Lean 形式化、尚无独立验证、未经同行评审的 ERH 替代证明主张；目前最诚实的可靠性分级是「未确证」。**

## §1 本体卡

| 项 | 值 |
| :-- | :-- |
| 标题 | An alternative proof of the extended Riemann hypothesis for Dedekind zeta functions |
| 作者 | Baiying Liu（单作者；arXiv 未列机构） |
| arXiv | 2612.21460v1 [math.NT]，交叉 [math.RT] |
| 提交 | v1，Mon 14 Dec 2026 04:20:48 UTC |
| 体积 | 164 KB；目录止于 §21.9 第 184 页（另有参考文献），正文约 190 页 |
| 结构 | 五部分（I–V）、21 节 + 参考文献；Part I Frobenius 类与同余格 / II 局部多项式估计与同时比较 / III 张量几何与有限域加法分解 / IV 积分插值与逐位进位 / V 余体积·素数和·零点 |
| 自述状态 | Comments：「Lean formalization of this paper is in progress」；「grew out of the author's earlier attempts…inspired by OpenAI's ERH proof」 |
| 核心主张 | Theorem 1.1（ERH，对所有数域 B）+ Corollary 21.9（有限阶 Hecke 特征）+ Corollary 21.10（ℚ 上酉 Hecke 特征）；取 B=ℚ 得经典 RH，取 Dirichlet 特征得 GRH |
| 形式化 | 无（作者自述「in progress」，未见仓库） |
| 独立验证 | 无（v1 发布 5 天，未见公开核验记录） |

## §2 逐条核验表

| # | 原文说法 | 核验 | 依据 |
| -: | :-- | :-- | :-- |
| 1 | 标题「alternative proof of the extended Riemann hypothesis」 | ★ 严格 | arXiv abs 页 + PDF 首页一致 |
| 2 | 单作者 Baiying Liu | ★ 严格 | abs 页 author 字段 |
| 3 | v1 提交于 14 Dec 2026 | ★ 严格 | abs 页 submission history |
| 4 | 分类 math.NT + math.RT | ★ 严格 | abs 页 Subjects 字段 |
| 5 | Theorem 1.1 断言「∀数域 B，ρ∈S 且 ζ_B(ρ)=0 ⟹ Re ρ=1/2」 | ★ 严格 | PDF §1 原文 |
| 6 | Corollary 21.9 覆盖有限阶 Hecke 特征 | ★ 严格 | PDF §1 原文 |
| 7 | 取 B=ℚ 得经典 RH、得 Dirichlet L 的 GRH | ★ 严格 | PDF §1 原文（有显式推导） |
| 8 | 方法 = 余体积比较 + OpenAI adele 比较 + 张量谱几何 | ★ 严格 | 摘要原文 |
| 9 | 「Lean formalization…in progress」 | ◐ 作者自述 | Comments 字段；未见仓库，无法核实进度 |
| 10 | 「We propose an alternative proof」（提出，非「已证」） | ★ 严格 | 摘要原文用词 propose |
| 11 | 「inspired by OpenAI's ERH proof」 | ★ 严格 | Comments 字段 |
| 12 | 正文约 190 页 | ◐ 目录层 | 目录止于 §21.9 第 184 页；未逐页核对 |
| 13 | 数学正确性 / 是否真证得 ERH | 未确证 | 无形式化、无独立验证、无同行评审 |

### 2.5 不实与过时说法清单

- **硬错**：未发现。论文尚处「主张」阶段，无可核验对错的机器产物。
- **表述偏差**：无。作者用词克制（propose / alternative / inspired by），未夸大为「已证」。
- **已被推翻**：无记录（v1 发布 5 天）。
- **未确证**：① 数学论证本身正确与否；② Lean 形式化进度；③ 「learned of Scott's preprint」与 Scott [30] 的优先权先后（作者自陈，未独立核）。

> 本清单只说明上述条目与一手材料的核对状态，不构成对「ERH 是否因此得证」的真伪判断。

## §3 三个要害

### 要害一：它是「提出」，不是「已证」——目前是四类证明主张里最弱的状态

2026-11 以来围绕 RH/ERH 的四类对象，可靠性强度递减：

| 对象 | 形式化 | 独立验证 | 状态 |
| :-- | :-- | :-- | :-- |
| Alpöge × Claude（11-20） | Lean 4，175,187 文件 | Sutherland / Rubinstein 等复检 | 机器核验通过，语义仍在争 |
| OpenAI ERH（12-12） | Lean 4 | Rubinstein 独立核验全过 | 机器核验通过 |
| Axiom ERH（11-29） | Lean 4 | 无独立认证 | 有条件于已发表定理 |
| **Baiying Liu（12-14）** | **无（in progress）** | **无** | **纯论文主张，未确证** |

Baiying Liu 这篇**连 Lean 形式化都还没有**——它比前三者更靠前、也更弱：目前没有一行机器可检查的代码，没有一次独立复算。任何「它证了 ERH」的表述都是错的；它只是「提出了一种证法」。

### 要害二：方法显式拼装 OpenAI 的张量谱几何，且自陈「不调用 [27] 的结论」

作者在 §1.1 把依赖讲得很实：

- 用 Alpöge [1] / Sernau [31] 的「两估计对比」原理（余体积比较、同余格 Λ_s）。
- 用 OpenAI 的 adele 比较定理 [23, Thm A.1 & §A.9]、张量谱几何 [24 §§3–4]、[26]、abelian codes 的高斯切割公式 [24 App. A Thm A.1]。
- 关键边界句：「We invoke neither the two estimates of [27, Theorems 5.5–5.6] nor the conclusion of that paper」——它**借了 OpenAI 的机器，但不下 OpenAI 的结论**，转而用「同余格 + 平均」给出每 Frobenius 方向的双侧估计（Theorem 21.7）。
- 「After developing the present argument, we learned of Scott's preprint [30, §§5.8 & 7.1–7.6]」——与 Scott 撞车，但自陈独立发展。

这意味着：它的数学站不站得住，**高度依赖 OpenAI [23][24][26] 那些张量/adele 定理本身是否正确**，而那一族材料正是当前争议最密集的地带。读这篇时必须把它当作「站在 OpenAI 张量机器之上的再构造」，而非自足的独立证明。

### 要害三：单作者 + 190 页 + 未形式化，审阅门槛极高

Alpöge 证明之所以能在几天内被机器核验，是因为它有 Lean 产物。这篇没有。它 190 页的局部多项式估计、张量几何、逐位进位的技术论证，只能靠人工通读核验——这正是 Naskręcki 那 1200 页「人类可读去形式化」版都尚未被完整通读的同类困境，只不过这篇还**少了「机器先过一遍」这一步**。

## §4 先算后说

**无可复算的 Lean 算据**——对象未形式化，无 `.lean` 文件、无模块数、无公理数可测。可算的只有元数据层：

| 项 | 值 | 来源 |
| :-- | :-- | :-- |
| 提交距读解日天数 | 14 → 19 Dec = 5 天 | abs submission history |
| 正文页数（估） | ≈ 184 + 参考文献 ≈ 190 | PDF 目录页号 |
| 章节数 | 21 节 + 5 部分 | PDF 目录 |
| 单文件 PDF 体积 | 164 KB | abs 页 |

> 与已读解的同类论文对照：Alpöge 原版 175,187 文件 / ≈17.4M 行、Sernau 精简版 7.6 万代码行——本文为 **0 文件**。这不是缺陷陈述，是「尚未到形式化阶段」的客观状态。

## §5 文本问题（作为「文本」的可读性/自洽性）

- 作者用词克制、诚实：摘要用「propose」，Comments 明写「inspired by OpenAI」「formalization in progress」，§1 交代与 Scott 撞车。**没有把「替代证明」包装成「已解决」**，这是加分项。
- 篇幅 190 页、五部分 21 节的纯纸面论证，读者进入门槛高，且无形式化辅助，人工核对成本大。
- 摘要未给「关键常数 / 主项 / 误差项」的量级预告，读者无法在摘要层判断论证强度；细节在正文 §20–§21（余体积→素数和→零点）才展开。

## §6 边界与我未核的

- 我只核到「元数据 + 摘要 + 目录 + §1 引言 + §1.1」层；正文 §2–§21 约 190 页技术论证**未逐节核**，无法对「论证是否闭合」做任何判断。
- 未核对 30+ 条参考文献（[1]=Alpöge、[23][24][26][27]=OpenAI 系列、[30]=Scott、[3]=Axiom、[31]=Sernau 等）的 DOI 与可获取性。
- 未核实「Lean formalization in progress」对应的仓库（作者未在 abs 页给出链接）。
- 未核实作者身份与机构（abs 页未列机构）。

## §7 可靠性总表

| 结论 | 分级 | 判据 |
| :-- | :-- | :-- |
| 论文元数据（题目/作者/日期/分类/体积） | ★ 严格 | arXiv 一手页面 |
| 核心断言（Thm 1.1 / Cor 21.9 / Cor 21.10 / B=ℚ 得 RH 与 GRH）的「字面内容」 | ★ 严格 | PDF §1 原文 |
| 论证数学正确性 | 未确证 | 无形式化、无独立验证、无同行评审 |
| Lean 形式化进度 | 未确证 | 作者自述 in progress，无仓库可查 |
| 「不调用 [27] 的结论」这一边界 | ◐ 中 | 作者自陈，未独立核 |
| 「learned of Scott's preprint」的独立发展性 | 未确证 | 作者自陈，无法代核 |

## §8 三句话

1. **给非专家**：又出现一篇「证了 ERH」的论文，但它既没有机器检查的代码、也还没人独立验证过——目前只能算「提出了一种证法」，离「成立」还很远。
2. **给决策者**：把它与 OpenAI ERH（已机器核验）、Axiom ERH（有条件于已发表定理）分开记档；它是否值得投入深读，取决于你要不要追踪「OpenAI 张量方法之外的第二条 ERH 路线」。
3. **给本项目**：本文属「纯论文主张」档，与本站「独立复现 Lean 证明」的定位不直接冲突；是否纳入文献跟踪表，建议等你决定「要不要跟踪第二条 ERH 路线」后再动。
