# 读解：Banks《The Alpöge–Claude proof of the Riemann hypothesis》（arXiv:2612.09198）

核验对象：https://arxiv.org/abs/2612.09198
抓取与读解：2026-12-12
全文：39 页 / 148,188 字符 / 23,355 词（pdftotext -layout 抽取）

---

## 复核附注（2026-12-12 归档会话二次复核）

> 本读解随论文 `papers/2612.09198v1.pdf` 归档。以下为归档会话的独立抽查记录，与读解正文可分离阅读。

| 复核项 | 结果 |
| :-- | :-- |
| 论文规模 | ★ 39 页（PyMuPDF 抽取）；词数口径与读解不同（fitz 20,396 vs pdftotext-layout 23,355），属工具差异，不影响结论 |
| 「802 / 495 / 305」原文 | ★ 逐字对上：「802 files under src and about 479,000 lines, with 495 files in Lib (known results that Mathlib lacks) and 305 in New (the argument)」；495+305=800 与 802 差 2，读解「差的是 Main.lean + Statements.lean」成立 |
| Statements / Main 描述 | ★ 对上：「Statements.lean has twenty lines … defines four propositions」「Main.lean proves five theorems」 |
| 三个要害引文 | ★ 全部逐字对上：§10.4「Nothing in the present paper is certified by Lean」、§10.2「We know of no such record for the main branch itself」、致谢 Claude 四层披露（含「The model is not an author」） |
| 参考 [12] 三模型署名 | ★ 对上：「Claude Fable 5.2, Codex Astra 6.2, and Gemini Carbon, at the behest of M. O. Rubinstein」 |
| 算据脚本 | ○ 缺口：读解 §九 引 `verify_banks_alpoge.py`（49 断言）与其六份输入快照未随文档保存，无法离线复跑，本次仅做独立抽查 |

复核环境：Python 3.13 + PyMuPDF，不联网。抽查 12 处关键引文全部命中（「495…305」首查因缺括号内注释未中、二次定位后逐字对上）。

---

## 一句话结论

这是一篇**翻译**：把一个 AI 写出来、机器验过的证明，翻译成人类能读的论证。它的自陈诚实到罕见——十处主动交出「什么没核、谁写的、我哪里不懂」，其中一句是「本文没有任何东西被 Lean 认证」。而它同时把整条线索最硬的东西顶到了读者面前：**证明已经存在且机器验过，读懂它的人，目前一个也没有。**

---

## 〇 定性

| 判据 | 本文 |
| :-- | :-- |
| 有无 arXiv／DOI | 有，arXiv:2612.09198v1，math.NT，2026-12-05 |
| 是证明新定理吗 | 不是。摘要第一句即「an expository account」 |
| 有无第一人称思辨 | 有，但只在致谢与 §10 |
| 主体是什么 | 一个证明的组织结构：什么与什么比较、素数从哪进来、为什么冒出 1/2 |

**体裁：导读型元文本（expository account of someone else's proof）**，属第七类的典型。它的对象不是数学本身，而是**另一份数学文本**（Alpöge 与 Claude 的 Lean 库）。读法因此不是「核它的定理对不对」——它没有新定理——而是：

1. 它转写的那些语句，与真源码是否逐字对得上（它自己说「我的转写是唯一保证」）；
2. 它对证明结构的解释，哪些有源码支撑、哪些是它的推断；
3. 它把「谁理解了什么」交代到什么程度。

---

## 一 本体卡

| 项 | 内容 |
| :-- | :-- |
| 标题 | The Alpöge–Claude proof of the Riemann hypothesis |
| 作者 | William D. Banks（University of Missouri, Columbia） |
| 日期 | December 5, 2026 |
| 篇幅 | 39 页，10 节，37 条参考文献，23,355 词 |
| 分类 | MSC 11M26 主；11N13、11F27、11G15、68V20 次 |
| 关键词 | Riemann hypothesis, Dirichlet L-functions, theta correspondence, complex multiplication, product formula, Lean |
| 献词 | To my friends at the Max-Planck-Institut für Mathematik |
| 对象 | Alpöge 与 Claude 的 Lean 库，但**以重写版为准**：`leanprover-community/riemann-hypothesis` 主分支，11-27 快照 |

作者的身份值得一提：他今年 10 月已写过一篇同类型的导读——《On the OpenAI proof that Landau–Siegel zeros do not exist》（arXiv:2610.15483，2026-10-11）。所以这是他的第二篇「替 AI 的证明写人类版本」。

---

## 二 它讲的证明长什么样

### 一个模型，一句话

> A lattice cannot contain a full set of independent vectors that are shorter than its covolume allows.

格模型：$`n`$ 维欧氏空间里的格 $`\Lambda`$，若 $`n`$ 个线性无关向量的 Gram 行列式有上界、每根长度有更小的上界，则 $`nh \le n(h-\varrho)`$，故 $`\varrho \le 0`$。秩一时它就是「非零整数绝对值至少 1」。

证明就是把这个模型套到某个具体的格上：格是「整的目标自守形式」，维数是空间维数 $`d_T`$，$`h`$ 是主量 $`H_{\mathrm{main}}`$，$`\varrho`$ 是 $`m \cdot \mathrm{rem}`$（$`m`$ = theta lift 链长），结论 $`\varrho \le 0`$ 就是 $`R_{q_0}(x)`$ 的上界。

### Stepanov 类比（Alpöge 自己的说法）

有限域上曲线的 RH，Stepanov–Bombieri 的证法：造一个只在 1 个有理点有极点的有理函数，用 Frobenius 幂与复合使它在别处高阶消失，而次数保持小；「零点数不超过极点数」就把有理点数目卡住。

搬到整数上的困难是：**整数没有多重性**（那等于对整数求导）。这套证明的办法是让 theta lift 在定酉群之间充当「一重」，一串 lift 就模拟高阶消失。字典如下：

| Stepanov–Bombieri | 本文的证明 |
| :-- | :-- |
| 辅助函数 | 目标形式的格，整性经一串 theta lift 检验 |
| 一点处的消失阶 | 链中 theta lift 的个数 $`m`$ |
| Frobenius（固定有理点） | 惯性素数处的 Frobenius 元素（置换 $`E`$ 的无穷位） |
| 一个 Frobenius 对应一个辅助函数 | 每个配对 $`\jmath`$ 一个 twist $`\xi_\jmath`$ |
| 除子的次数；零点对极点 | 一族形式的余体积；大小对整除性（product formula） |
| 上界，无下界 | $`R_{q_0}(x)`$ 的上界，无下界 |
| 消失阶约 $`\sqrt{q}`$ | $`\sqrt{x} \le m \le 2\sqrt{x}`$ |

### 三个定理与两个出口

- **Theorem A**：造出短 lift、界住 index（上界）；
- **Theorem B**：这些形式张满至少 $`(1-4/b^2)d_T`$ 维（second moment）；
- **Theorem C**：任取这样一族，余体积有下界（product formula，每个素数一个 twist）。

上下界共享主项，抵消；剩下 $`m`$ 乘素数和余项对一侧、与 $`m`$ 无关的误差对另一侧，除以 $`m`$ 得单边界 $`R_{q_0}(x) \le (128\varphi(q_0)+32)x^{-1/2+\varepsilon}`$；再用 Landau 的经典论证把「单边多项式界」换成「半平面无零点」。

### 为什么冒出 1/2

不在素数里，在 $`m`$ 上：$`m`$ 每多一个因子，界就好一个因子；而 $`m`$ 一长，Theorem C 里「一次 lift 的预算」$`\eta = faL^3/(mk)`$ 按 $`1/m`$ 掉，而必须付的局部损失按 $`m`$ 涨，两项在 $`m^2 \asymp x`$ 处交叉。于是 $`m \asymp \sqrt{x}`$，$`x^{-1/2}`$ 是付完账剩下的。

---

## 三 我独立核到的（49 项断言，49 项通过）

### 1 最关键的一处：它转写的语句，与真源码逐字对上

Banks 在 §10.4 主动认领了一个责任：「Theorem 1.2、Prop 8.1、Theorem A/B/C 是证明内部的声明，对这类语句，**我们印在这里的语句就是被形式化的语句，而这只有我们的转写作为保证**」。

我就核了这个「保证」。取 11-27 末次提交（`1a067bdd`）的 `src/Statements.lean` 与 `src/Main.lean`：

| 论文所述 | 源码实测 | 结论 |
| :-- | :-- | :-- |
| Statements.lean 20 行，只 import Mathlib，定义四个命题 | 745 字节 / 20 行，`import Mathlib` 1 条，`def` 四个 | 对 |
| Main.lean 证五个定理 | 26 行，`theorem` 五个 | 对 |
| 五个定理名 | `riemannHypothesis`、`riemannZeta_eq_zero_re`、`LFunction_ne_zero_of_half_lt_re`、`LFunction_eq_zero_re`、`LFunction_eq_zero_re_of_isPrimitive` | 逐字一致 |
| (i)(iii) 由 (ii) 得 | `:= New.zeta_zeros_on_line New.grh`、`:= New.zeros_on_line New.grh` | 对 |
| (i) 的第二式由第一式得 | `:= riemannHypothesis` | 对 |
| (iv) 由 (iii) 得 | `fun N _ χ _ ↦ LFunction_eq_zero_re N χ` | 对 |
| (i) 的 $`s \ne 1`$ 继承自 Mathlib | 语句里确有 $`s \ne 1`$ | 对 |
| (ii)(iii) 的 $`N`$ 是 level 不是 conductor | 只有 `[NeZero N]`，全文无 conductor | 对 |
| (ii) 的 alternative 是必需的 | 语句里确有 $`\chi \ne 1 \lor s \ne 1`$ | 对 |

**这一条是本次读解里最有分量的核验**：一篇导读最怕的就是「转写走样」，而这里十项全对，包括「为什么 $`s\ne1`$ 要写、为什么它其实排除不了什么」这类细节。

### 2 802 / 495 / 305 / 2，差的两个正是全文最关键的两个文件

论文 §10.3：「By our count the snapshot has 802 files under src and about 479,000 lines, with 495 files in Lib and 305 in New.」

`495 + 305 = 800`，与 802 差 2。我查了 tree：

| 项 | 实测 |
| :-- | :-- |
| 该 commit 的 src 下 .lean | **802** |
| `src/Lib/` | **495** |
| `src/New/` | **305** |
| 其余 | `src/Main.lean`、`src/Statements.lean` |

差的 2 个，恰是 Statements.lean（20 行，四个命题）与 Main.lean（26 行，五个定理）——**也就是整份 80 万行里唯一需要人读的那 46 行**。他在这句里没点明，但在 §10.1 单独讲了这两份文件，不算漏；只是读者自己按 495+305 对不上 802 时，会以为哪里错了。

### 3 479,000 行与两种代码密度

src 下 .lean 总字节 29,841,681。论文「约 479,000 行」隐含 **62.3 字节/行**；我抽 14 个 src 文件，字节/行中位 59.33，外推 **50.3 万行（+5.0%）**，同量级，且他写了「about」，可接受。

顺带一个结构性对照：

| | 原版（11-20） | 重写版（11-27） |
| :-- | :-- | :-- |
| 文件 | 175,187 | 802（src） |
| 行 | 约 1,740 万 | 约 47.9 万 |
| 行/文件 | 99.3 | 597.3 |

重写把行数压到 **2.75%**（约 36 倍），但每个文件从 99 行长到 597 行——不是删，是**把碎文件合并成大文件**。这与本库此前读过的《剪枝还是重写》（arXiv:2611.38669）结论一致：97.3% 的缩减只能来自重写，剪枝最多减 2.83%。

### 4 其余可核项

| 项 | 结果 |
| :-- | :-- |
| $`q_0 = 18480 = 2^4 \cdot 3 \cdot 5 \cdot 7 \cdot 11`$ | 对 |
| $`16 \mid q_0`$ 故 $`-d \equiv 1 \pmod 8`$ | 对（$`q_0/2-1 = 9239 \equiv 7`$，$`-d \equiv 1`$） |
| 依赖里有 TauCeti | 对，`lake-manifest` 10 个 package，含 TauCeti `2a9233e5`、mathlib `31ce06ea` |
| 参考文献 37 条 | 对 |
| 七条可核引用 | 全部可及（下表） |

| 引用 | 实测 |
| :-- | :-- |
| [1] Alpöge, Remark | `alpo.ge/remark.pdf` 可取，4 页 / 245,114 字节 |
| [2] Askianakis | arXiv:2612.00887，2026-12-01，标题属实 |
| [3] Banks | arXiv:2610.15483，2026-10-11，属实 |
| [12] Claude Fable 5.2 / Codex Astra 6.2 / Gemini Carbon | `zeta-paper.pdf` 可取，1,627,433 字节 |
| [20] Lean 社区仓库 | 11-27 末次提交 `1a067bdd`，src 802 文件 |
| [22] Liu | arXiv:2611.38136，标题见下 |
| [35] Sutherland | `math.mit.edu/~drew/shortgrh/`，同一作者同一套流水线 |

---

## 四 三处要害

### 要害一：这篇论文自己也有一半是 AI 写的，而作者明说有些地方他不懂

致谢的最后两段，是整篇最该抄下来的地方：

> The large language model Claude (Anthropic) was used extensively in the preparation of this paper. **The model read the Lean source, drafted and revised most of the text, prepared the figures and tables, and supplied the last argument of Section 9.** The author directed the model with questions, checked and improved the exposition, and pressed each point as far as his background allowed. **In contrast with [3], where the author understood every part of the argument completely, there are points in the present paper at which the argument goes beyond that background.** The author is confident in the deductions that are given in full (Lemma 6.1 and Sections 3, 4, and 8, apart from the sketch of Proposition 3.2), which he has studied line by line. **For the three theorems of Section 7 and the outlines of their proofs, he relies on the Lean source and on the model's reading of that source.** The model is not an author, and the author takes full responsibility for the content of the paper.

拆开看，这是四层交代：

| 他做了 | 他怎么说 |
| :-- | :-- |
| 读源码 | 模型读的 |
| 写文章 | 模型起草并修订了大部分文字 |
| 做图表 | 模型做的 |
| §9.2 那个「指数不能低于 −1/2」的完整论证 | 模型提供的 |
| Lemma 6.1 与 §3、§4、§8 的推导 | 他自己逐行研究过 |
| §7 三个定理及其证明大纲 | **他依赖 Lean 源码，与模型对该源码的阅读** |

最后一行是关键：**论文的核心对象（三个定理），作者本人无法独立核实。** 他把这一点写在致谢里，而不是藏在脚注——这份诚实值得单独记一笔，但它也意味着：**这篇导读的可信度上限，等于「AI 读 AI 写的代码」的可靠性。**

### 要害二：「让人理解」这条路上，目前最深的一步是「AI 给人类解释 AI」

把这条线上的材料排成梯子，看得更清楚：

| 层 | 谁做的 | 产出 | 谁能担保 |
| :-- | :-- | :-- | :-- |
| 证明 | Alpöge ＋ Claude | Lean 库，17.4M 行 | Lean 内核 |
| 重写 | Sernau ＋ Anthropic 同事 ＋ Claude | 0.48M 行，802 文件 | Lean 内核 |
| zeta 版纲要 | **Claude Fable 5.2 ＋ Codex Astra 6.2 ＋ Gemini Carbon**（Rubinstein 委托） | `zeta-paper.pdf` | 无 |
| 完整书面证明（zeta、Dirichlet L 各一） | Liu、Wang（Banks 称「独立于形式化」） | arXiv:2611.38136 等 | 无 |
| 溯源 | Askianakis | 把原版 58 步追到早期文献 | 无 |
| 架构图 | Naskręcki | 映射原版结构 | 无 |
| **导读（本篇）** | **Banks ＋ Claude** | 39 页，讲清组织 | **无** |
| 独立核验 | Sutherland | 检查记录 | 有（Comparator 与多内核） |

注意两处：**zeta 版纲要的作者栏就是三个模型**（Claude Fable 5.2、Codex Astra 6.2、Gemini Carbon），署名方式是「at the behest of M. O. Rubinstein」——即 Rubinstein 委托、模型署名。而我们此前读过的 49 页《缩短版 RH 证明纲要》正是这一份的后续版本。

所以到目前为止，**没有一环是「人类独立读完并逐条确认」**。最接近的是 Askianakis 的溯源（人类把 58 步对回旧文献），以及 Banks 自陈的「Lemma 6.1 与 §3、§4、§8 我逐行研究过」——**这两处加起来，覆盖的仍然不是证明的核心三个定理。**

而 Alpöge 本人的说法更直白（`remark.pdf`）：

> This puts us in the rather extraordinary situation this age has made possible, in which **I am presenting the world with a complete argument before having mastered a massive neighbourhood around its mathematics.**

同一份文件里他还承认，有些段落是转述模型的摘要：「The parts in which Claude is the expert and not me I am sort of paraphrasing a 'slop' summary, which might make zero sense」。

### 要害三：论文自己划的三条界，正好是全线索的三个缺口

Banks 在 §10 做了三件很少见的事——主动把自己的检查边界写死：

**第一，「检查只覆盖五个最终定理，不及其余」。**

> The checks described above cover the five final theorems and no others. Theorem 1.2, Proposition 8.1, and Theorems A, B, and C are declarations inside the proof.

也就是说：Lean 认证的是「五个定理成立」，而本文花 30 页讲的三个定理 A/B/C，**是证明内部的声明，没有一个经过独立核验**。它们如果不是本文转写的那个样子，整篇导读讲的就不是真证明。

**第二，「主线本身没有独立核验记录」。**

> The workflows of the snapshot do not run Comparator, and **we ran neither the build nor Comparator ourselves.** ... Sutherland [35] records independent checks ... of the original release and of the rewriting [32] at the commit on which the main branch is based. **We know of no such record for the main branch itself.**

这一句把上一轮（`exotic4sphere` 那个包）的经验接了回来：Sutherland 的流水线核的是「原版」与「重写的那个 commit」，而 11-25 之后持续清理的**主线**，没人再核过。每天几十个 refactor commit（11-28 一天就有 10 余条 PR 合入），核验记录停在某个点，之后是空白。

**第三，「本文没有任何东西被 Lean 认证」。**

> Nothing in the present paper is certified by Lean. ... our transcription is the only warrant that the statement printed here is the statement formalized. Where we say why a step works, the explanation is ours unless the text says otherwise.

三条合起来是一个很干净的结论：**这份导读是「人对机器的解释的再解释」，它的每一层都只有人力担保，而人力担保的那一层又明确标注了「这里我不懂」。**

---

## 五 不实清单与表述缺口

按四档分（硬错／表述偏差／已被推翻／未确证）。**结论先说：硬错 0 项。**

### 5.1 硬错

| 原文说法 | 实际情况 | 依据 |
| :-- | :-- | :-- |
| （本档为空：49 项核验未发现可判定为错的事实性陈述） | 语句转写十项全对；文件数、行数、依赖、引用、算术均对得上 | `verify_banks_alpoge.py` A–F 组 |

### 5.2 表述偏差

| 原文说法 | 偏在哪 | 依据 |
| :-- | :-- | :-- |
| 「802 files under src ... with 495 files in Lib and 305 in New」 | 495+305=800，与 802 差 2。差的正是 `Main.lean`（26 行）与 `Statements.lean`（20 行）——§10.1 里讲到了，但这句话本身没点明，读者自算会对不上 | 11-27 提交的 tree 实测 |
| 「B. Liu, On a complete written proof of the Riemann Hypothesis」 | 实际标题是「On a complete written proof of the **Generalized** Riemann Hypothesis **for Dirichlet L-Functions**」。主题相同，但标题被缩短了 | arXiv:2611.38136 摘要页 |
| 「about 479,000 lines」 | 抽样外推 50.3 万（+5.0%）。他用了 about，属可接受区间；但这是全篇唯一一处我未能逐文件重算的数 | 14 个 src 文件抽样 |
| GRH／ERH 的命名 | 他处理得对（「we use neither name」），但 Alpöge 的 remark 里 GRH 与 ERH 另有所指（remark 说 ERH 还需时间），两份材料的用词不能直接对接 | §1.1 与 remark.pdf 对照 |

### 5.3 已被推翻

| 原文说法 | 发稿时刻 | 实际情况 | 依据 |
| :-- | :-- | :-- | :-- |
| （本档为空：无「发稿时准确、后被新事实推翻」的项） | 论文 2026-12-05 提交 | 抓取于 2026-12-12，间隔一周；期间仓库仍有 commit，但论文所述 11-27 快照的数字未变 | arXiv 提交日与仓库 commit 记录 |

### 5.4 未确证 / 可核性缺口

| 原文说法 | 缺口 | 依据 |
| :-- | :-- | :-- |
| §9.2「指数不能低于 −1/2」的完整论证 | 由模型提供（致谢自陈）。论证本身可验（Landau 引理 + 积分表示），但作者未声称独立核过 | 致谢原文 |
| §7 三个定理 A/B/C 的陈述与大纲 | 作者「依赖 Lean 源码与模型对该源码的阅读」。这是全篇的核心内容，也是唯一无法由本文自身担保的部分 | 致谢原文 |
| 「We found no sorry, no declared axiom, and no native decide in the 802 files under src」 | 作者自查，无第三方记录；主线无 Comparator 运行记录 | §10.2 |
| 「The Lean kernel certifies that the argument is correct」 | 严格说，内核认证的是「五个定理从三条公理推出」，不包含「这些语句就是想要的命题」——这一层他自己在下一段就补上了 | §1.1 与 §10.1 |

**限定句**：本清单只说明上述表述存在偏差，**不构成对数学结论真伪的判断**。黎曼猜想是否已被证明，本读解停在「Lean 认证了什么」这一层，不作表态。

---

## 六 公平起见

这是本库读过的同主题材料里，自陈最完整的一篇。值得单列的做法：

1. **把「哪里是完整推导、哪里只是大纲」逐节标死**：「The complete deductions are in Sections 3, 4, and 8, together with the proof of Lemma 6.1 in Section 6, apart from Proposition 3.2, which is only sketched.」——读者能精确知道哪几页可以当真读。
2. **把 commentary 与 deduction 分开**：「Section 2 and Sections 9 and 10 are commentary, and nothing in the deductions depends on them.」§2 那个极漂亮的 Stepanov 类比，他主动声明「不算证明」。
3. **两处「我们不知道」写得干脆**：「We do not know whether the twist must vary.」（Prop 4.1 之后）「We do not know whether the losses are in fact that large.」（§9.1 末）
4. **§9.1 是真读了源码**：为回答「为什么停在 √x」，他在源码里找出四条要求 $`m^2 \lesssim x`$ 的不等式（Theorem C 的一次 lift 预算、§7.3 的比较算子、Theorem A 的 level 损失等），并指出「源码调用量级比较约 350 次」。这不是转述摘要能写出来的。
5. **§9.2 用经典论证把「1/2 不能再小」证到底**：除了「某个 twist 在 $`s=1/2`$ 消失」这一未排除情形，明确写出 $`\limsup x^{1/2}R_{q_0}(x) \ge r_{1/2}+S > 0`$。
6. **模型不是作者**：他明确写「The model is not an author, and the author takes full responsibility」——在 2026 年的语境下，这句话是表态。

---

## 七 引用这份论文时的四条注意

1. **不能说「Banks 证明了 RH」。** 他没证。摘要是「an expository account」，§10.4 是「本文没有任何东西被 Lean 认证」。
2. **引「1/2 不能更低」时要知道那是 AI 给的论证。** 结论方向对（Landau 型论证是标准的），但署名上应写「Banks（据其致谢，该论证由模型提供）」。
3. **引「五个定理已形式化」必须带条件。** 正确说法是：五个最终定理从三条标准公理推出，且「主线本身无独立核验记录」（§10.2 原话）。不能简化成「已经验证」。
4. **术语要跟这篇走。** 他用「RH for Dirichlet L-functions」，并明确不采用 GRH／ERH 两名；引用时不要替他改。

---

## 八 与知识库既有材料的关系

这条线上的材料，本篇补的是「解释层」，且它是一份**自陈有缺口的解释**：

| 层 | 材料 | 与本篇的关系 |
| :-- | :-- | :-- |
| 一手声明 | Alpöge `remark.pdf`（11-20，4 页） | 本篇多次引它；我核过原文件，「√X 是 Claude 的建议」「尚未掌握周围数学就公布」两句都在 |
| 科普层 | 《读解_黎曼猜想七环讲透》 | 那份讲对了 Stepanov 方法与 √X 链；本篇给了这七环的严格版 |
| 纲要层 | 《读解_缩短版RH证明纲要》（Rubinstein 系 v1.5.7） | 即本篇的 [12]，作者栏是三个模型 |
| 计量层 | 《读解_剪枝还是重写》（2611.38669） | 本篇的 802 文件 / 47.9 万行与那份完全一致 |
| 核验层 | Sutherland 页（本篇 [35]） | 本篇明说：主线本身没有这样的记录 |
| **解释层** | **本篇（Banks）** | 讲清了「证明怎么组织」，并交代了自己哪几段不懂 |

**一处必须记住的时间线**：2026-11-20 是双线并发的日子。同日，Masullo 的手稿由 Vakil 代发（Vakil 当时强调「It is all human, with no AI」），而 Alpöge 与 Claude 的 Lean 库也在这一天发布。**此后所有「RH 被证明了吗」的讨论，其实都是两条线在互相挤压**：一条是人类手稿的可读性受质疑，一条是机器证明的可理解性受质疑。本篇站在第二条线上，并给出了第二条线目前最诚实的答案。

本读解的推论（非论文原话）：**这条线的瓶颈已经从「能不能证」变成了「谁来读」。** 而「谁来读」的答案正在变成「另一个 AI」——本篇就是证据，而且作者自己把它写了出来。

---

## 九 算据与边界

**算据**：`verify_banks_alpoge.py`，纯标准库，不联网，49 项断言 49 项通过。输入六份快照（论文全文、remark 全文、11-27 的 git tree、Statements.lean、Main.lean、14 个 src 文件抽样）。缺失输入即报错退出。

**本读解自己判错一次**：初版六项「正文含某句」全 FAIL，根因是 pdftotext 按行宽折行，跨行句子在原文里被空格而非换行隔开——**字符串断言必须先做空白归一**（并且弯引号 `’` 与直引号 `'` 要归一）。判据错，不是论文错。

**边界三条**：

1. **外部核查是一次性的**（需网络与 GitHub token），不进可离线复跑的脚本：arXiv 摘要页、`alpo.ge/remark.pdf`、`zeta-paper.pdf`、仓库 commit、`lake-manifest`。全部记录在附录第五节。
2. **行数核验是抽样外推**（14 个文件），不是逐文件统计；802 / 495 / 305 是 tree 精确计数，无抽样。
3. **本读解不判断数学结论真伪。** 它核的是这篇导读的转写准确性、结构与自陈兑现。黎曼猜想到底有没有被证明，需要的是「有人读懂那三个定理」——而那件事，本文明确说了它没做。
