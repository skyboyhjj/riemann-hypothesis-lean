# 读解：《Normalizations and recursions in the Lean proof of GRH》

> 对象：arXiv:2612.04205v1，2026-12-02 提交，math.NT，无期刊信息
> 作者：Paul-Olivier Dehaye（Université de Genève；另署名 hestia.ai、personaldata.io、Data Foundation）、Marcel Fröhlich（无机构署名，仅邮箱）
> 配套仓库：`DataDotFoundation/Hook-RH`（2026-12-01 建立，0 star，73 个 .lean，610 KB）
> 核验日期：2026-12-08

---

## §0 定性

**体裁：论文本体读解（数学论文 + Lean 形式化）。** 它不证新定理，不改结论，也不报道事件。它做的是元数学层的工作：把一个已经机器验证过的大证明，当成一个**可被结构分析的对象**，去问它「尊重不尊重数学应有的对称性」，并用 Lean 把这个问法变成可以编译的实验。

**一句话结论**：它提出了一个真问题——形式化证明里那些「不得不这样写」的约定，有多少是数学的要求、多少只是库的习惯——并且真的动手做了实验：把指数 999 压到 54，把尺度不等式的指数从 1000 松到 290，把间隔从 r 的 8 次幂换成 $r^6m^9$。每一次都重新编译整份证明，看哪一步先塌；它的 Lean 部分干净得可以逐条查（0 个 sorry、0 条自设公理、194 条 `#print axioms`、37 处声明引用全部对得上）；但它自己反复声明 partial、preliminary，而最关键的桥接目标只是一个 `def … : Prop`——一个写下来的命题，不是证明。

---

## §1 本体卡

| 项 | 记录 |
| :-- | :-- |
| 对象证明 | `leanprover-community/riemann-hypothesis` @ `c5a6c91c7753bcd3e11563c6637b538ecf31b89c`（2026-12-02），809 个 .lean |
| 工具链 pin | Lean `v4.37.0-rc1`、Mathlib `31ce06ea`、TauCeti `2a9233e5`（写在仓库 README 与 lake-manifest，论文正文未写） |
| 本文形式化 | `HookRH` 命名空间，73 个 .lean 分三层：`HookRH.Layers`（§2）、`HookRH.Rewrite`（§4）、`HookRH.Appendix` |
| 公理状态 | 仅 `propext`、`Classical.choice`、`Quot.sound`；无 sorry，无自定义 axiom |
| 声称 | 不改进证明、不改结论；results are partial and preliminary |
| 前作关系 | [5] = arXiv:2612.00887（Askianakis，2026-12-01），58 步的历史普查 |
| AI 使用 | Lean、§4.5 的实验、大量文本由 Claude 在 Claude Code 下生成，作者选题与审阅 |

作者信息里有个细节值得记：Dehaye 的署名地址是**四个**——日内瓦大学、hestia.ai、personaldata.io、Data Foundation；Fröhlich 则只有邮箱、没有机构。这不是常见的学术署名格式，说明这是一篇介于学术与工程之间的文本，作者本身就不打算把它放在纯学术的框里。

---

## §2 逐条核验表

| # | 论文说法 | 核验 | 依据 |
| -: | :-- | :-- | :-- |
| 1 | 对象证明「some 800 files and half a million lines」 | ✓ 保住了 | 我数的 pin commit 是 809 个 .lean（上篇读解的 802 个 @11-26 又长了 7 个），"some" 用词准确 |
| 2 | Object proof 的 commit = `c5a6c91c7753bcd3e11563c6637b538ecf31b89c` | ✓ | commit 真实存在，日期 2026-12-02T14:07:56Z |
| 3 | 该 commit 在 lake-manifest 里作为 GRH 依赖 | ✓ | rev 前 12 位 `c5a6c91c7753` 逐字相同 |
| 4 | TauCeti `2a9233e5`、Mathlib `31ce06ea` | ✓ | lake-manifest 里 rev 分别以 `2a9233e5`、`31ce06ea` 开头 |
| 5 | 形式化仓库 `DataDotFoundation/Hook-RH` 存在且结构如述 | ✓ | 73 个 .lean，`Layers`/`Rewrite`/`Appendix` 三支齐全，与 README 的节对应表一致 |
| 6 | 37 处 `hook-rh:` 声明引用 | ✓ 36 逐字 + 1 归一 | 全部在仓库里找到，唯一例外见 §2.5.2 |
| 7 | $L=f t^2\Delta=50\,f r^{10}$ | ✓ | $t=5r$、$\Delta=2r^8$，$25r^2\cdot2r^8=50r^{10}$ |
| 8 | $3L^2\le x^{123}$ | ✓ | $\log_x(3L^2)\approx2\times61=122$，取 $123$ 留了常数余量 |
| 9 | $2t^2/q^2=50r^2/q^2$ | ✓ | $2\times25=50$ |
| 10 | $\log \mathrm{hk}\approx x^{52}$ | ✓ | $f\cdot\frac{\Delta}{2}\cdot q^2$ 的指数 $=11+40+2\times0.5=52$（因 $q<m\approx x^{1/2}$） |
| 11 | Durfee 上界的底 $q\Delta+q\approx x^{40.5}$ | ✓ | $40+0.5$ |
| 12 | Durfee 指数与 exact 相差因子 2 | ✓ | $fq^2\Delta$ 对 $f\frac{\Delta}{2}q^2$ |
| 13 | 余量 $r^2/m^9\approx x^{5.5}$ | ✓ | $2\times5-9\times0.5=5.5$ |
| 14 | $r^6m^9\approx x^{34.5}$ | ✓ | $30+4.5$ |
| 15 | $x^{999}$ 全程可降到 $54$：hook number/column fillings 为 54（53 失败）、twist errors 为 49（48 失败） | 逻辑自洽，未复跑 | $53<54\le999$、$48<49\le999$；实跑需编译整份证明 |
| 16 | $x^{2000}\to298$（297 失败）、$x^{4000}\to918$（917 失败） | 逻辑自洽，未复跑 | 同上 |
| 17 | $x^{1000}\le x_1$ 可降到 $x^{290}$，$280$ 失败 | 逻辑自洽，未复跑 | 同上 |
| 18 | 五条尺度不等式，含 $x^{1000}\le x_1$ 与 $x_1^{100}\le b$ | ✓ | `New.Data.scale_inequalities` 源码逐条对上 |
| 19 | 实验脚本 `scripts/scale_audit.sh` 的 sed 目标真实存在 | ✓ | `Magnitudes.lean` 里 3 处 `1000 * D.logX ≤ D.logX₁`；`FitTwistsExist.lean` 里 `D.IsNegligible 999 fun l ↦ twistError l D` |
| 20 | 未证目标以命题形式写入而非公理 | ✓ | `def ArchimedeanMellinBridge … : Prop`，注释「This is a proposition, not an axiom」 |
| 21 | [5] arXiv:2612.00887 存在且转述准确 | ✓ | 12-01 提交；摘要的 58 步、48 步有完整前例，与本文转述的「junctions 与 sharpening 是数学家能贡献处」一致 |
| 22 | [12] Dehaye 2012 arXiv:1201.4478 | ✓ | 2012-01-21 提交，04-24 v2，主题为 moment 猜想的下阶项 |

---

## §2.5 不实与过时说法的清单

### 2.5.1 硬错

| 原文说法 | 实际情况 | 依据 |
| :-- | :-- | :-- |
| 本清单未发现符合「发稿即不成立」定义的条目 | — | 10 组尺度换算全部复算通过；5 个最小指数的逻辑关系（失败值 < 最小可行值 ≤ 原值）全部成立；37 处 Lean 声明引用全部命中；3 个依赖 pin 逐字对上 |

### 2.5.2 表述偏差

| 原文说法 | 偏在哪 | 依据 |
| :-- | :-- | :-- |
| `hook-rh:HookRH.ExplicitExponents.sum_twistError_mul_log_le_x1` | 仓库里该声明的真名是 `…_x₁`，末字符是 U+2081 下标。论文降级成 ASCII `x1`，读者复制到 Lean 里搜不到 | 本文 37 处引用中唯一需归一的一处 |
| 「some 800 files and half a million lines」 | pin 的 commit 实为 809 个 .lean、858 个 blob。数是往小说的，"some" 兜得住，但读者若去数会得不同结果 | tree API 统计 |
| 三个 pin 只写在仓库 README，正文只写 commit | 可复现性信息分散：「论文 + 仓库」两处才能凑齐编译条件 | 正文无 `4.37` 字样，README 有 `v4.37.0-rc1` |

### 2.5.3 已被推翻

| 原文说法 | 当时准确 | 现况 |
| :-- | :-- | :-- |
| 对象证明是「the condensed version pinned below」 | 论文以 commit 锁定，做法正确 | 截至核验日未见被推翻；但对象 6 天内从 802 增至 809 个文件，任何引用都须连 commit 号 |

### 2.5.4 未确证

| 原文说法 | 查了哪里 | 为何未确证 |
| :-- | :-- | :-- |
| $K=290$ 能编过、$280$ 只在 `FillingData` 失败、$K=175$ 另在 `DefiniteKernelSize` 失败 | 读了 `scripts/scale_audit.sh`，确认脚本逻辑与 sed 目标真实 | 复跑需 `lake build` 整份 30 MB 证明（README 写明要先构建 New 与 Main），成本远超本次核验范围 |
| `GAP=1` 时 $\Delta$ 换成 $r^6m^9$ 仍能编过 | 同上 | 同上 |
| 附录 E 中「Fock moments … exact arithmetic, Monte Carlo」 | 未给样本数与随机种子 | 无法判其统计强度 |

> 本清单只说明上述语句与一手材料有出入或未经核实，不构成对相关数学结论真伪的判断。

---

## §3 三个要害

### 要害一：它问的不是「证明对不对」，是「证明偏不偏」

这是全文最值得记住的转向。

一份机器验证过的证明，逻辑上无懈可击。但它仍然做了大量**选择**：把哪个 place 当作特殊的、Haar 测度用哪个紧集归一、height 取共轭上的上确界、划分用行还是用钩。这些选择每一个都破坏一个数学上存在的对称性，然后靠定理把它补回来。

论文把这件事说得非常具体：

- Mathlib 的 unit lattice 丢了一个 place；
- Haar 测度按任意的紧集归一；
- heights 是共轭上的上确界。

然后是最锋利的一句——它把矛头指向了训练数据：

> A model that has learned Mathlib will tend to recurse on rows, to drop a place, and to carry unnormalized constants, because that is where the lemmas are; proofs that need the other recursion or the symmetric normalization are longer to find, and may not be looked for.

这不是「AI 会犯错」，而是「AI 会沿阻力最小的方向走」。错的概率可以测，偏的方向却不会被测——因为偏的那一版照样能编过、照样证完。

论文还诚实地把自己也放进去：他们自己的形式化先是按行证的，Durfee 分解、Giambelli 形式和 Durfee 界都是后来「当对称性问题被提出之后」才补的。

### 要害二：它把「常数」当成实验对象

$e^{x^{999}}$ 这样的指数，写在一份 30 MB 的证明里，谁也不会去看——它只是「足够大」。本文的做法是：把它当作可测量的对象。

方法干净：在临时目录建一份私有副本，只弱化一个不等式，其余不动，重新编译，列出失败的证明。

| 原本 | 最小可行 | 差一步就失败 | 意义 |
| :-- | --: | --: | :-- |
| $x^{999}$（hook number / column fillings） | 54 | 53 | 降 18.5 倍 |
| $x^{999}$（twist errors） | 49 | 48 | 降 20.4 倍 |
| $x^{2000}$（奇 Galois 上同调） | 298 | 297 | 降 6.7 倍 |
| $x^{4000}$（分母误差） | 918 | 917 | 降 4.4 倍 |
| $x^{1000}\le x_1$（尺度层级） | 290 | 280 | 降 3.4 倍 |

最有意思的是最后一行的分布。把指数 1000 降到 290 仍然全证通过，而且**只有一个地方真正卡住**：Bessel spanning 的秩条件，即 $\left(200\,f\,k\,\mathrm{rd}_E\right)^{1000}\le b$。

但那是对预算 b 的条件，不是对尺度 x₁ 的条件。它只通过 $x_1^{100}\le b$ 传导过去；所以若换这条不等式下手，x₁ 还能再降到 200 次幂左右。

这个结果的形状很说明问题：**证明里最紧的那一环，往往不在你以为的维度上**。整个尺度 x₁ 背上了一千次幂，追到底却是预算 $b$ 那边的一个秩条件。

同理看间隔 $\Delta=2r^8$。

数学上真正的门槛由离散序列估计给出，量级约为 r 的 6 次幂乘 x 的 3 次幂。证明把它上取整到 r 的 7 次幂，再取间隔为 r 的 8 次幂，中间留下约 x 的 5.5 次幂的余量。换成 r⁶m⁹ 仍能编过，说明这一步的松弛是真实的，不是必需的。

### 要害三：它的诚实是结构性的，不是修辞性的

多数论文在「Limitations」里写几句免责。这篇把诚实写进了文件结构：

- **未证的目标不装成定理**：`def ArchimedeanMellinBridge … : Prop`，注释写明「This is a proposition, not an axiom. A proof must construct the Gaussian and QR data, establish the radial law, and justify integrability.」
- **不设公理**：全仓库 0 条自定义 `axiom`、0 处 `sorry`，`Audit.lean` 里 194 条 `#print axioms` 逐条盯着主结果。
- **不借别人的缓存**：README 一句「The condensed proof's own build cache is not used here: it contains unverified third-party builds.」——这句话本身就是一条方法论：machine-checked 的可信边界不只在公理，还在构建缓存。
- **写清 AI 做了什么**：Lean 文件、审计、§4.5 的实验、以及大部分文本，都是 Claude 在 Claude Code 里做的，作者负责选题、框架、数学方向与审阅。
- **每处引用都指向可定位的东西**：`hook-rh:` 指本文仓库的声明、`condensed-rh:` 指被重写证明的声明、`tauceti:`/`mathlib:` 指依赖，格式里还允许带 commit。

这套做法值得单独立一条：**「机器验证到什么程度」应当被标注，而不是被断言。** 本文用 `hook-rh:`（Lean 检查过）、「exact arithmetic」/「Monte Carlo」（计算机算过小情形）、以及无标注（只有作者审阅过）三档，把这句话落实了。

---

## §4 先算后说

脚本 `verify_hookrh.py`，六组，纯标准库，不联网；输入是论文正文、仓库快照、lake-manifest 与两个 commit 的 tree 统计。全文见附录。

### 组 A · 尺度换算（十项全过）

以论文给定的量级代入：r 与 t 约为 x 的 5 次幂，m 约为 0.5 次幂，f 约为 11 次幂，而间隔 $\Delta=2r^8$ 约为 40 次幂。

| 检验 | 结果 |
| :-- | :-- |
| $L=f t^2\Delta$ 的指数 | 61（文中 $x^{61}$） |
| 常数 $25\times2$ | 50（文中 $50fr^{10}$） |
| $3L^2$ 的指数 | 122 ≤ 123 |
| $\log\mathrm{hk}$ 的指数 | 52（文中 $x^{52}$） |
| Durfee 底的指数 | 40.5 |
| Durfee 指数与 exact 的比 | 恰为 2 |
| $r^2/m^9$ | 5.5 |
| $r^6m^9$ | 34.5 |
| $(\mathrm{rank}^2\log\beta)^3$ vs $r^6\log^3\beta$ | 3·2·5 = 30，与 $6\times5$ 一致 |

一处关键确认：$x^{52}$ 这个数只有在 q 小于 m 时才成立，而 m 约为 x 的 0.5 次幂。若只看 q 小于 r 的百分之一（约 x 的 3 次幂），同一算式会得 61 次幂。也就是说 m 的限制比 r/100 更紧，论文用的是紧的那一个。

### 组 B · 最小指数表

| 名称 | 原值 | 最小可行 | 差一步 | 校验 |
| :-- | --: | --: | --: | :-- |
| hook number（及 column fillings） | 999 | 54 | 53 | $53<54\le999$ ✓ |
| twist errors | 999 | 49 | 48 | $48<49\le999$ ✓ |
| 奇 Galois 上同调 | 2000 | 298 | 297 | ✓ |
| 分母误差 | 4000 | 918 | 917 | ✓ |
| 尺度层级 | 1000 | 290 | 280 | ✓ |

另需核对一条逻辑。论文把 $x^{999}$ 拆成三处：hook number 与 column fillings 都是 54（53 失败），twist errors 是 49（48 失败）。三处里只有第三处（涉及不等式 $x^{999}\le x_1$）与尺度层级相遇。检验：49 小于 290，成立——twist errors 降到 49 之后远弱于 290，故不再约束参数。

### 组 C · Lean 引用覆盖率

| 项 | 数 |
| :-- | --: |
| 论文里的 `hook-rh:` 引用（去目录类） | 37 |
| 逐字命中 | 36 |
| 经下标归一命中 | 1 |
| 未命中 | 0 |

唯一需要归一的是 `sum_twistError_mul_log_le_x1`（论文）对 `…_x₁`（仓库）。命名的其余部分一字不差。

### 组 D · 仓库画像

| 量 | 实测 |
| :-- | --: |
| .lean 文件 | 73 |
| 总字节 | 624,146（610 KB） |
| 顶层声明 | 674 |
| `#print axioms` 条目 | 194 |
| `sorry` | 0 |
| 自定义 `axiom` | 0 |

### 组 E · 依赖 pin

| 依赖 | lake-manifest | 论文 |
| :-- | :-- | :-- |
| GRH（被重写的证明） | `c5a6c91c7753` | `c5a6c91c7753bcd3e11563c6637b538ecf31b89c`（正文逐字） |
| TauCeti | `2a9233e5be32` | `2a9233e5` |
| mathlib | `31ce06eaadf4` | `31ce06ea` |

Lean 版本：正文未写，README 写 `v4.37.0-rc1`。

### 组 F · 锚点与实验可命中性

| 检验 | 结果 |
| :-- | :-- |
| pin 的 commit 有 809 个 .lean | 与「some 800 files」相符 |
| 上篇读解的对象 @11-26 是 802 个 | 六天增 7 个 |
| `Magnitudes.lean` 里 `1000 * D.logX ≤ D.logX₁` | 3 处，sed 能命中 |
| 同处五条不等式含 `100 * D.logX₁ ≤ D.logB`（即 $x_1^{100}\le b$） | ✓ |
| `FitTwistsExist.lean` 里 `D.IsNegligible 999 fun l ↦ twistError l D` | ✓ 与 PATCH49 的目标一致 |
| 同文件 `D.x ^ 4000` | ✓ 对应 4000→918 |

最后两条是关键：它们证明 `scale_audit.sh` 的 sed **真的能改到东西**，不是写了个改不中的脚本。

---

## §5 作为文本的问题

**一、结构严重不均衡。** §4 有六个小节、几十个声明、四张表；§2 与 §3 更像随笔，讲完「两层归一化」和「随机矩阵的启示」就过去了。唯一的定量结果在 §4.5，读者要翻到全文四分之三处才见到它。若把 §4.5 提到 §1 之后，说服力会强得多。

**二、门槛高到无法独立判断。** 一篇论文里同时出现 Durfee rank、arm/leg、Giambelli 恒等式、Hall 代数、Barnes G 函数、Fock 空间、Weil 表示、p-adic 域。除非读者同时具备表示论与自守形式的背景，否则无法判断任何一步。本文对此的回应是「给锚点，让 Lean 去查」——这固然是解决办法，但也正是它自己讨论的那个问题的另一面：**当证明只能由机器判断时，人类读者怎么参与？** 本文的答案不是「让人类读懂」，而是「给人类造工具」。

**三、「Eduinformatics」的框架不在本文。** 上一轮读的《Pruned or Rewritten?》用教育信息学的类比（教材改版是删改还是重写）；本文没有这层包装，但两者的方法内核是同一件事：把「文本之间的关系」变成可计算的量。放在一起看，这两篇构成一组——一篇量「版本之间」，一篇量「结构之内」。

**四、一处小疏漏。** §4.5 的正文明写「999 → 54」，但同节的表格与附录 E 只给 `hook-rh:HookRH.ExplicitExponents.hookNumberMinus_le_exp_x54` 这个名字；读者要自己从名字里读出 54。这不是错，是把结论编码进了标识符——对 Lean 用户自然，对数学读者不友好。

---

## §6 公平起见：它做对了什么

1. **问了一个此前没人问、且可判的问题。** 「这个证明的写法尊重对称性吗」听起来像品味问题，它变成了「换一种递归，哪些界会松、哪些会紧」。
2. **实验只改一个变量。** 每次私有重建只弱化一条不等式，其余不动，然后列出失败的证明。这是标准的受控实验设计，用在了数学证明上。
3. **给下界不给点估计。** 说「290 能过、280 不能」，不说「真值是 285」。
4. **主动报告自己在哪一步循了库的惯性。** 「Our own formalization followed the library: the Fock hook identity was proved by rows, and the Durfee decomposition … came afterwards, when the question of symmetry was asked.」
5. **把「请求」与「结论」分开写。** §2.2 末尾那串工具建议明写「These are requests, not specifications」。
6. **完整披露 AI 参与。** 且披露的方式与论文主题咬合——它讨论的正是「AI 生成的证明变多了，怎么理解它们」。

---

## §7 可靠性总表

| 层 | 判 | 说明 |
| :-- | :-- | :-- |
| Lean 声明引用 | ★ 严格 | 37 处全部可定位（1 处需下标归一） |
| 依赖 pin | ★ 严格 | 三个 rev 与 lake-manifest 逐字相同 |
| 公理状态 | ★ 严格 | 0 sorry、0 自设公理、194 条审计条目 |
| 尺度换算 | ★ 严格 | 10 项代数全部自洽 |
| 最小指数的数值 | 半严格 | 逻辑自洽，实跑未复（需整证编译） |
| 「剪枝/重写」式的结构结论 | 半严格 | 依赖「失败即塌」的判据，而失败可能来自超时或内存 |
| §5 的开放问题 | 结构性 | 作者自陈 open，不作断言 |
| 桥接定理（ArchimedeanMellinBridge） | 未证 | 只是写下来的命题，论文亦如此标注 |

---

## §8 读者手册

**可以放心引用的三样**：

1. 「Mathlib 的约定会系统性偏向某种写法，而 AI 训练在库上会强化这种偏向」这个论断——它是本文最有传播价值的观察，且作者给出了具体三条（丢 place、任意紧集归一、共轭上的 sup）。
2. 五个最小指数（54 / 49 / 298 / 918 / 290）与它们的「差一步」值。
3. 「未证目标写成 `def … : Prop` 而不写成 axiom」这个做法——这是一个可复制的规范，不是结论。

**引用时要自己补的三样**：

1. 「$x^{290}$」绑定的是那个 commit；对象仍在变。
2. 「partial formalization」是真话：73 个文件对 809 个，它只重写了几处，不是全证。
3. 本文的结论不涉及 GRH 本身。它不改结论、不改证明的有效性，只改**写法**与**常数的紧度**。

**这篇在知识库里的位置**：它是这条链的第四层。

| 层 | 对象 | 规模 |
| :-- | :-- | :-- |
| 一 | Alpöge 原证明 | 175,187 文件 / 17.4M 行 |
| 二 | 志愿者整合 | 47,885 文件 / 14.6M 行 |
| 三 | 社区精简重写（`leanprover-community`，即本文的 condensed-rh） | 809 文件 / 约 48 万行 |
| 四 | 本文的结构重写（Hook-RH） | 73 文件 / 610 KB |

前三层在《剪枝还是重写》里量过（97.3% 的缩减来自重写）。这一层量的是第三种东西：**重写之后的证明，它的写法本身有多少是数学、多少是习惯。**

---

## §9 若要引用：三处须注明

1. 任何规模数字都写成「commit `c5a6c91c`，809 个 .lean」，不写「现在有 800 个文件」。
2. 「$x^{1000}$ 可降到 290」后面加一句「这是在该证明自己的 size 机制与取整下能认证的指数」，因为作者明说「The exponents are those that the proof's own size machinery can certify, with its rounding」。
3. 引用 `sum_twistError_mul_log_le_x1` 时写成 `…_x₁`（U+2081），否则在 Lean 里搜不到。
