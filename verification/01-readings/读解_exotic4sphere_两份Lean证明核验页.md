# 读解：MIT Sutherland「四维光滑庞加莱猜想两份 Lean 证明」核验页

核验对象：https://math.mit.edu/~drew/exotic4sphere/
抓取时间：2026-12-09（页面自称最后更新 2026-12-08 02:12 UTC）
读解日期：2026-12-09

---

## 复核附注（2026-12-09 归档会话二次复核）

> 本读解随验证包 `exotic4sphere_验证包_20261209.zip` 归档。以下为归档会话的独立复核记录，与读解正文可分离阅读。

| 复核项 | 结果 |
| :-- | :-- |
| 包内 13 文件 sha256 | ★ 全对（逐项比对 `CHECKSUMS.txt`） |
| `verify_exotic4sphere.py` 复跑 | ★ 退出码 0，输出与 `verify_out.txt` 逐字节一致（38 项 PASS / 0 FAIL） |
| 页面定性 | ★ 一致：一手核验记录，非论文非证明；Caveats 自陈「We do not claim to understand these documents yet」 |
| 读解核心发现 | ★ 复核成立：硬错 0；要害是「机器接受 ≠ 数学成立」，页面 Caveats 只引 Anthropic README 半句（略去「both were produced using Claude」） |

复核环境：Python 3.13.9，仅标准库，不联网。归档落点：读解→`01-readings/`，附录与脚本→`04-scripts/`。脚本的完整输入快照（`index.html`、两份 sha256 清单、`explicit-statements.out`、`e4s_blobs.json`、`samples.json` 等，共约 11 MB）保留在工作区根 `verification/exotic4sphere_验证包_20261209.zip` 内，sha256 锁于 `CHECKSUMS.txt`，未随 git 提交（避免仓库膨胀）。

---

## 一句话结论

这是一份**一手核验记录**，不是报道也不是论文：它把「两份互不相干的 Lean 开发是否真的证明了同一个命题」拆成十一类检查并逐项留档。**它的算术全部核得通，我要挑的只有三处取舍与一处口径不统一**——但有一件事它没写、而这件事决定了这份页面能被引用来断言什么：**被核的两份数学论证本身，没有任何人读懂过，其中一份的说明文档也是 AI 写的。**

---

## 〇 定性

| 判据 | 本文 |
| :-- | :-- |
| 有无 arXiv／DOI／期刊 | 无 |
| 有无第一人称思辨 | 无（通篇为检查项、命令、日志、哈希） |
| 有无「来源｜…」式转述 | 无（不转述任何第三方） |
| 主体内容是什么 | 十一类检查的逐项结果表 ＋ 全部原件下载 ＋ 复跑步骤 |

**体裁：一手验证报告页（primary verification record）。** 它自己就是证据，不是关于证据的叙述——所以读法不是「核它转述准不准」，而是：

1. 它报的每个数，能不能在外部对上（文件数、行数、commit、哈希）；
2. 它的自陈边界，是否兑现（说了没核的，是不是真没核）；
3. 它的结论强度，是否被措辞抬高。

这类文本最容易被误读成「官方认证」：读者看到满页 PASS 就以为「数学成立」。本文的读解重点因此不在找错，而在**划出这份 PASS 到底覆盖到哪一层**。

---

## 一 本体卡

| 项 | 内容 |
| :-- | :-- |
| 标题 | Two Lean proofs that the smooth Poincaré conjecture fails in dimension four: verification files |
| 作者 | Andrew Sutherland（MIT 数学系，LMFDB 主导者之一） |
| 检查执行 | 用 Claude Code 跑（作者自陈） |
| 页面规模 | HTML 298,216 字符；去标签正文 186,712 字符 / 3,296 行 |
| 对象一 | `openai/math`，`lean/` 文件夹，commit `231fff3d`；证明用到的部分 2,545 模块 / 417,326 行；Lean v4.34.1 ＋ Mathlib `d13f23b7`（2026-09-24） |
| 对象二 | `manolesc/ExoticFourSphere`，commit `5845c7a2`；6,421 模块 / 722,721 行；Lean v4.33.1 ＋ Mathlib `0df444a3`（2026-08-21） |
| 三个命题 | (O) 全称否定；(A) 存在（带紧性、Hausdorff、第二可数）；(H) 同胚但不微分同胚 |
| 检查项 | 十一类：沙箱构建、公理审计、内核逐模块重放、lean4lean、con-leche `--olean --compare`、双机导出字节相同、lake comparator 及其四个外部检查器、源扫描等 |

命题之间的关系（页面第二节，表格形式）：

| 蕴含 | 依据 |
| :-- | :-- |
| (H) ⇒ (A) | 纯 Mathlib（同胚带过来紧性、Hausdorff、第二可数） |
| (A) ⇒ (O) | 纯 Mathlib（`ULift` 升宇宙） |
| (A) ⇒ (H) | 用 OpenAI 开发里的 Freedman 定理光滑情形 |
| (O) ⇒ (A) | 纯 Mathlib，2026-12-08 补入 |

于是三个命题在 Lean 内构成一个等价类。**这一条是页面真正的贡献**——它把一个「两份互不相干的证明」的问题，变成了「同一个命题的一个等价类里有几个入口」的问题。

---

## 二 它自称核了什么

十一类检查，两家各跑一遍。摘其要：

| 检查 | OpenAI | Anthropic |
| :-- | :-- | :-- |
| 沙箱构建 | 6,440 jobs，无错，6 分 23 秒 | 15,127 jobs，无错，23 分 7 秒 |
| 公理审计 | 8 个定理只依赖 `propext`、`Classical.choice`、`Quot.sound` | 6 个定理同 |
| 内核逐模块重放 | 2,547 / 2,547 通过 | 6,425 / 6,425 通过 |
| lean4lean | 2,500 直接过，47 需打 9 行补丁 | 6,425 / 6,425 |
| 双机导出 | 字节相同，1,673,830,557 B | 字节相同，4,565,488,036 B |
| lake comparator | 25 分 10 秒，"Your solution is okay!" | 1 小时 31 分 37 秒，同 |
| 源扫描 | 无 axiom / sorry / native_decide / unsafe / extern 等 | 同，且无任何 metaprogramming |

---

## 三 我独立核到的

算据脚本 `verify_exotic4sphere.py` 共 38 项断言，38 项全过。分八条说。

### 1 文件数与清单行数，四处精确对上

| 页面所称 | 我核到 | 途径 |
| :-- | :-- | :-- |
| Anthropic 全仓 6,429 个文件 | 6,429（页面发布的 sha256 清单 6,429 行；GitHub 逐目录遍历 6,429 个 blob） | 两路独立，一致 |
| Anthropic 6,421 个模块 | 6,421（5,884 ＋ 337 ＋ 193 ＋ 6 ＋ 1） | 目录分布加总闭合 |
| OpenAI `lean/` 192,568 个文件 | 192,568（清单行数） | 精确 |
| OpenAI 全量 .lean 191,856 | 191,856，余 712 个非 Lean 文件 | 差值为 .tex / .md / .yaml 等 |

### 2 「They share no code」是可算的，算出来是 0

这是全页最容易被当成宣传语的一句，其实可以硬核：页面发布了两份完整 sha256 清单，我把它们求交集——

- Anthropic 6,429 个文件，6,429 个唯一哈希；
- OpenAI 192,568 个文件，192,534 个唯一哈希（19 组同内容多路径，多出 34 个）；
- **交集 = 0。**

也就是逐字节层面，两个 commit 之间没有任何一份相同文件。

**但这句话的边界必须跟着走：零共享文件 ≠ 零共享数学。** Anthropic 的 README 自己写了「Like OpenAI's monopole argument, this approach uses monopoles, but the construction of the exotic 4-sphere is different. Also, the gauge group here is $`SU(2)\times SU(2)\times U(1)\times U(1)`$, while the OpenAI argument uses $`SU(2)^4`$」。两家走的是同一族方法（monopole 论证），只是构造与规范群不同。

所以「零共享代码」支持的是「两份实现独立」，**不支持**「两个独立信源互相印证」——数学思路同源这件事，README 认了。

### 3 行数与模块数，两处密度自洽

| 量 | 页面 | 我的核法 | 差 |
| :-- | :-- | :-- | :-- |
| Anthropic 722,721 行 | .lean 总字节 53,431,087 ÷ 722,721 = **73.93 字节/行** | 抽样 42 文件；占 92% 文件的 MonopoleEquations 中位 **73.90** | 0.04% |
| OpenAI 417,326 行 / 2,545 模块 = 164.0 行/模块 | — | `OAI/Yamabe` 下 15 个抽样文件均值 **164.6 行** | 0.4% |

两个独立的口径（字节/行、行/模块）在互不知情的情况下撞到小数点后一位——**基本排除了「数字是估的或编的」这种可能**。这类交叉验证比「复算同一个数」有力得多。

### 4 47 个模块 / 69 个重复，分解闭合

57 个 `eq_1` ＋ 5 个 `eq_2` ＋ 3 个 `eq_3` ＋ 3 个 `congr_simp` ＋ 1 个 `else_eq` = 69。2,500 ＋ 47 = 2,547。2,545 ＋ 2 桥模块 = 2,547。6,421 ＋ 4 桥模块 = 6,425。四条都闭合。

### 5 两版 Mathlib 的差异，是可量的 9.9%

同名声明 32,821 个：相同 28,152、同陈述异体 1,421、陈述不同 3,248（2,630 定理 ＋ 539 定义 ＋ 77 归纳 ＋ 2 opaque），另 836 只在一侧、529 只在另一侧。

陈述不同占 **9.9%**。这个数把页面那句「the statements are word for word the same ... but they are statements about two different versions of Mathlib」量化了：**顶层用到的九个概念（EuclideanSpace、Metric.sphere、ChartedSpace、IsManifold、Diffeomorph 等）相同，往下 10% 的依赖项不同。**

### 6 外部锚点：九个 commit 与两项构建配置，全部对得上

| 锚点 | 核查结果 |
| :-- | :-- |
| Mathlib `d13f23b7` | 存在，2026-09-24，message 正是 "bump toolchain to v4.34.1" |
| Mathlib `0df444a3` | 存在，2026-08-21，message "bump toolchain to v4.33.1" |
| Mathlib `9a422c5b` | 存在，2026-11-30 |
| `manolesc/ExoticFourSphere` `5845c7a2` | 存在，2026-12-07T15:28:22Z，"Improve wording in README.md" |
| `openai/math` `231fff3d` | 存在，committer date **2026-12-05T01:03:54Z**（见 §5 第一行） |
| con-leche `5dc36dc1` | 存在，2026-11-20，merge task #626「compare holds modular and master (v4.36.0)」 |
| con-ron `3f22699b` | 存在，2026-11-21 |
| lean4lean `0048ed71` | 存在，2026-11-21，"bump Lean toolchain to v4.34.0" |
| lean4lean `67f63b0c` | 存在，2026-10-10 |
| 两个仓库 `lean-toolchain` | 分别 v4.34.1 / v4.33.1，与页面一致 |
| `lake-manifest.json` | OpenAI 59 个 package，Anthropic 9 个 |

另抽 3 个 Anthropic 源文件，用页面清单里的哈希与 GitHub 原件比对，3/3 一致——清单确实对应该 commit。

### 7 `explicit-statements.out` 精确 198,336 字节

页面称「output, 198,336 bytes」，下载实测 198,336 字节，2,745 行。

### 8 语境：这个仓库不只是一个证明

顺手查了 `openai/math` 的根目录（这不在页面的核验范围内，但影响引用）：

- `preprints/` 下有 **767 个目录**；README 自报「736 manuscripts organized into 376 families」，且「The repository has ~42% top-line results formalized」；
- `reasoning_traces/` 有 11 份推理摘要（π 的无理性指数、Mezard–Parisi 公式、Kaplansky 直有限性等）；
- README 定性：「produced by an unnamed internal OpenAI model」「best understood as a form of raw research data, rather than polished academic papers」「Some of the unformalized results could have issues」。

所以 Sutherland 核的，是「一个 767 篇手稿的流水线里、正式化了的那 42% 中的一篇」。这个尺度的语境，页面一个字没提。

---

## 四 三处要害

### 要害一：「等价」这个结论，一半是 AI 补的

页面最漂亮的成果是 (O)、(A)、(H) 三者在 Lean 内等价。但这条路有三步，只有两步是纯 Mathlib：

- (H) ⇒ (A) ⇒ (O) 纯 Mathlib（96 行桥模块）；
- (A) ⇒ (H) 用 OpenAI 的 Freedman 光滑情形；
- (O) ⇒ (A) 原本缺一步，需要一条引理：**Hausdorff 拓扑 n-流形同伦等价 $`S^n`$ 则紧**。

这条引理是 2026-12-07 以公开挑战的形式提出的（`HomotopySphereCompact.lean`，附证明草图），**12-08 收到解**：一个 16 文件、2,288 行的 Lean 项目 `SphereCompact`，**由 Claude Fable 5.2 管理一队 GPT 6.2 Astra 与 GPT 6.2 Sol 代理完成，Sutherland 监督**。

页面对这个小项目的核验，比两家主证明还严：它跑在 Lean v4.37.0-rc1 上，所以 lake comparator 能开 `--paranoid`，lean4lean 也能读导出——**八种检查器全过，一个都不缺**（两家主证明因 Lean 版本旧，lean4lean 那一路是打补丁绕过的）。

值得记下的是这个递归结构：**核验程序需要的一条引理，是 AI 写的；而这条引理，又被同一套流水线核。** 这不是瑕疵，是 2026 年的常态，但它意味着「验证链」的每一环都要单独问「谁做的、谁核的」。

### 要害二：「机器验完」到底停在哪一层

页面的 Caveats 四段写得比多数论文都硬，抄第一段：

> These checks show that Lean accepts proofs of the stated theorems from the three standard axioms. **They say nothing about whether either argument has been read or understood by a mathematician.** Anthropic's README says of the accompanying documents, "We do not claim to understand these documents yet."

这段话是对的，而且它自己承认了「无人读懂」。但**它引的那句 README，后面还跟着半句没引**。Anthropic 仓库 README 原文（我在 GitHub 上核过）：

> We do not claim to understand these documents yet; **both were produced using Claude.**
>
> Levent Alpöge produced the Lean code at Anthropic using an internal version of Claude. Levent shared the code with us (a group of topologists), and we are posting it with his permission.

两处差异，性质不同：

1. **「both were produced using Claude」**——指的是 `outline.pdf` 与 `exotic4sphere.pdf` 两份说明文档也是 Claude 产的，不只是 Lean 代码。页面引了前半句（没人读懂），没引这半句（文档本身是 AI 写的）。读者会自然以为「文档是人写的、只是还没读懂」，实际是「文档和代码都是 AI 产的，一批拓扑学家只是代为发布」。
2. **归属链**：页面写「posted by Ciprian Manolescu; according to its README the Lean code was produced by Levent Alpöge at Anthropic」——这句是准确的，但把「README 里的其他自陈」一起省了。

再叠加第三件事：OpenAI 那个 commit 的 message 是「**Add six manuscripts on exotic four-spheres** and the accompanying Lean formalization」——仓库里同时有六篇手稿。页面 Caveats 第二段说「A passing check establishes the statements as Lean elaborates them. Whether they say what 'exotic 4-sphere' is understood to mean is a matter of reading them」——已经划了界，但它没有明说：**那六篇手稿，本页一份都没看。**

三件事合起来，这份页面的覆盖范围可以精确表述为：

| 层 | 被核了吗 |
| :-- | :-- |
| Lean 代码能否通过内核与七种独立检查器 | 是，逐模块 |
| 语句是否就是那三个命题（按 Lean 展开） | 是（且有 pp.all 全文） |
| 三个命题是否等价 | 是（其中一步由 AI 补、由同一流水线核） |
| 数学论证本身对不对 | 否——无人读过，文档亦为 AI 所写 |
| 「exotic 4-sphere」是否符合数学界的用法 | 否，页面明说这是「读语句与 Mathlib 定义」的事 |

**这就是这份页面能被引用与不能被引用的分界线。** 它证明的是「机器接受」，不是「数学成立」。

### 要害三：两个规模数字不可直接比，而页面留了一句容易被跳过的话

页面 Summary 第一段末尾有一句括号：OpenAI 的 2,545 模块 / 417,326 行是「the part of its `lean/` folder used by the proof」，紧接着「the folder also holds other projects」。

我把这句话展开了，量级是这样的：

| | OpenAI | Anthropic |
| :-- | :-- | :-- |
| 仓库 .lean 总数 | 191,856（其中 `OAI/` 下 191,168） | 6,421 |
| 证明用到的 | 2,545 | 6,421（几乎全部） |
| 外部依赖 package | **59 个**（含 TauCeti、Carleson、StrongPNT、SphereEversion、iut、heights、pi1 等） | **9 个**（Mathlib ＋ 6 个标准库 ＋ Cli） |

两边策略完全不同：**Anthropic 把工具写进自己仓库（722,721 行里含 337 个 `ClassicalDifferentialTopology` 模块），OpenAI 把工具借自 59 个外部项目，自家 `lean/` 里另有 19 万个模块的其他项目。**

于是「Anthropic 的代码量是 OpenAI 的 1.73 倍」这句话，只在「被 build 用到的自家代码」这个口径内成立；换成「总工作量」或「自建工具量」，结论会反过来。页面没写错，但它把限定藏在括号里，下游转述时极易丢掉。

---

## 五 不实清单与表述缺口

按四档分（硬错／表述偏差／已被推翻／未确证）。**先说结论：硬错 0 项。**

### 5.1 硬错

| 原文说法 | 实际情况 | 依据 |
| :-- | :-- | :-- |
| （本档为空：38 项核验未发现可判定为错的事实性陈述） | 文件数、行数、模块数、声明数、字节数、哈希、commit、工具版本均对得上 | `verify_exotic4sphere.py` A–G 组 |

### 5.2 表述偏差

| 原文说法 | 偏在哪 | 依据 |
| :-- | :-- | :-- |
| 「commit `231fff3d` (4 December 2026)」 | committer date 是 **2026-12-05T01:03:54Z**。按美东（UTC−5）是 12-04 20:03、按美西（UTC−8）是 12-04 17:03，故「4 December」在本地日历日下成立；但同页第二节又声明「All times are UTC」。**同一页两套时间口径。** | GitHub API `/git/commits/231fff3d` |
| 「2,545 modules」「All but one of the 2,545 files … are Lean modules」「2,547 of 2,547 modules accepted」 | 同一批对象在「模块数／文件数」之间滑动：2,545 个文件里 2,544 个是 module；重放时加上 2 个桥模块得 2,547。影响为零，但读者对数时会对不上。 | 页面 Summary 与 lean4lean 段 |
| 「challenge files … 8 sorry warnings, one per theorem」 | 属实，但 `sorry` 出现在 challenge（待证语句占位）里，不是证明里。页面 Notes 有交代，Summary 里没有，容易被截取成「证明里有 sorry」。 | 页面 Notes 第 2 段 |

### 5.3 已被推翻

| 原文说法 | 发稿时刻 | 实际情况 | 依据 |
| :-- | :-- | :-- | :-- |
| （本档为空：无「发稿时准确、后被新事实推翻」的项） | 页面最后更新 2026-12-08 02:12 UTC | 抓取于 2026-12-09，间隔约一天，尚无新事实推翻其中任何一条 | 页面自述的更新时间与抓取时间 |

### 5.4 未确证 / 可核性缺口

| 原文说法 | 缺口 | 依据 |
| :-- | :-- | :-- |
| 「the three definitions and four theorem statements … print byte-identically under the two Mathlibs」 | 这是全页最关键的一句，但只提供**一份** 198,336 字节输出（每个语句只出现一次），没有两个 Mathlib 各一份的并列文件。要核只能自己跑 `explicit-statements.lean` 两次。**材料未留双份对照。** | `explicit-statements.out` 中 `def FourSphereStatements.SmoothConjectureFor` 仅出现 1 次 |
| 「They share no code」 | 页面未给计算方法。我以两份 sha256 清单求交集补上了（交集 0），结论成立。 | 本读解 §3.2 |
| 「For each development, all of the following pass」（含 lean4lean） | 对 OpenAI 需加 9 行补丁才过（页面披露了）；对两家都是「judge 未跑 `--paranoid`，lean4lean 那一路由模块级重放替代」。**「全部通过」这句话得带两个条件。** | 页面 Notes 第 3、4 段 |
| 「Caveats 引 Anthropic README」 | 只引了「不声称理解」，未引「both were produced using Claude」；亦未提 OpenAI 仓库同 commit 里另有六篇手稿。 | GitHub 上 README 原文；commit message |
| 「声明数 129,923 与 129,919 差 4」 | 页面自陈「presumably …; we have not confirmed this」——留着未确认，属诚实标注，不是错。 | 页面 Notes 末段 |

**限定句**：本清单只说明上述表述存在偏差，**不构成对数学结论真伪的判断**。四维光滑庞加莱猜想是否真被推翻，本读解与这份页面一样，都停在 Lean 层，不作表态。

---

## 六 公平起见

这份页面做得比大多数「验证报告」好的地方，值得单列：

1. **Caveats 写到最后一行还在削自己**：四条分别是「不说明数学家读懂」「只保证按 Lean 展开的语句」「两版 Mathlib 未证相容」「judge 跑的是自己做的导出而非它自己构建」。四条都是主动交出弱点。
2. **披露补丁**：lean4lean 的 47 个模块不过，它没有悄悄换工具，而是贴出 9 行补丁、说明依据是 Lean 自带 `Replay.lean` 的规则、并把 69 个重复逐类列出（57 / 5 / 3 / 3 / 1），还指出其中 `jLift.eq_2` 是「陈述相同、证明项不同」，并论证跳过它的合理性。
3. **未确认的就写未确认**：声明数差 4 的解释带着「presumably」和「we have not confirmed this」。
4. **源扫描自己降级**：「This is a text search and a precaution, not a proof; the axiom audit and the kernel checks are what establish the results.」
5. **给了能真跑的自证路径**：「Check it yourself」一节写了完整命令，还写清两个坑——`lean/` 是 monorepo 必须 sparse checkout 并指定 target；导出必须带 target 列表，否则 lake comparator 报 `Const not found in challenge 'String.mk'`。
6. **工具 pin 到底**：con-leche、con-ron、lean4lean、lean4export 全部给到 commit 或 tag，附 `tool-revisions.txt`。

这份细节密度说明作者知道读者会拿它做判断依据——正因如此，§4 要害二那半句省略才更值得指出。

---

## 七 引用这份页面时的四条注意

1. **日期要带时区。** 页面正文的「4 December 2026」按 UTC 是 12-05。跨时区引用时写成「2026-12-04（作者本地）／12-05 01:03 UTC」。
2. **规模要带口径。** 说「OpenAI 2,545 模块」必须补「被 build 用到的部分，仓库另有 19 万个模块与 59 个外部依赖」；否则「Anthropic 更大」这个结论会站不住。
3. **「全部检查通过」要带两个条件**：lean4lean 对 OpenAI 打了 9 行补丁；judge 未跑 `--paranoid` 全链（因 lean4lean 读不了旧版导出），lean4lean 改由模块级重放替代。
4. **「验证」这个词要限定在 Lean 层。** 它能说：两份开发都通过了内核与七种独立检查器，且三命题在 Lean 内等价。它不能说：四维光滑庞加莱猜想的反例被数学家确认了——恰恰相反，发布方自己写着「We do not claim to understand these documents yet; both were produced using Claude」。

---

## 八 与知识库既有材料的位置

这条线索在「RH黎曼猜想／08-AI × 数学」里已经铺了五层，本篇接在最上面：

| 层 | 材料 | 回答什么 |
| :-- | :-- | :-- |
| 说法层 | 各类「AI 攻破 XX」报道 | 发生了什么 |
| 科普层 | 机器怎么审数学（Lean 是什么） | 机制怎么运转 |
| 检查器层 | con-leche 的诞生（Breitner） | 检查器本身靠什么立信 |
| **验证程序层** | **本篇（Sutherland 核验页）** | **两份开发是否真的证明了同一命题** |
| 元文本层 | 剪枝还是重写、Atlas（803 单元） | 证明的写法与可审阅性 |

三处具体接头：

1. **con-leche 的用法在这里闭环。**《读解_Riemann_con_leche_形式验证检查器的诞生》里，con-leche 的主定理是「被接受的输入必有集合论模型」；这里它被用来做 `--olean --compare`——**把 challenge 与 solution 分别编译、再核对 solution 是否真的证明了 challenge**。前者保证「检查器不撒谎」，后者保证「证明对得上题」，两个层次不同但衔接。
2. **lake comparator 是新面孔**（Lean v4.36.0 起随工具链发布）。本页记录了它的一个真实限制：**不能构建用旧版 Lean 的项目，只能吃导出**，且 `--paranoid` 依赖的 lean4lean 读不了旧版导出（报 `unknown constant 'Decidable.intro'`）。
3. **同一作者、同一流水线。** Sutherland 也是 `math.mit.edu/~drew/shortgrh/` 那页的作者，页面自陈「This procedure differs from the one on the RH page in two ways, both because these developments use older versions of Lean」。**若把这两页对照读，能看到这套流水线在 Lean 版本夹缝里的适配史**——这是本库「RH 侧」与「四维球面侧」可以直接互证的接口。

本读解的推论（非页面原话）：**这套流水线的价值不在「通过」，而在「它把不可能通过的部分说得清清楚楚」**——补丁、绕过、未确认项、Caveats，四个口子全开着。一个愿意告诉你自己漏了什么的检查者，比一个只说 PASS 的检查者可信。

---

## 九 算据与边界

**算据**：`verify_exotic4sphere.py`，纯标准库，不联网，38 项断言 38 项通过。输入为六份快照（页面原件、两份 sha256 清单、`explicit-statements.out`、目录遍历结果、两份抽样）。脚本对缺失输入一律报错退出，不设默认值。

**本读解自己判错一次**：初版「页面标题与承诺的文件集一致」判 FAIL，根因是判据写成 `poincare`（无重音），而标题原作 `Poincaré`。**FAIL 先怀疑判据**——这条又中了。

**边界三条**：

1. **外部锚点的核查是一次性的**（需要 GitHub token 与网络），未收入可离线复跑的脚本：两个仓库 commit、三个 Mathlib commit、四个工具 commit、`lean-toolchain`、`lake-manifest`、README 原文、commit message。全部记录在附录 §3，标「一次性核查」。
2. **行数核验是抽样外推**，不是逐文件统计：Anthropic 42 个样本、Yamabe 15 个样本。结论强度取决于「字节/行在目录内稳定」这一假设，中位数撞到小数点后一位支持该假设，但仍属估计。页面的 722,721 与 417,326 我**没有**逐文件重算（后者需要 2,545 个模块的可达闭包，无法在 API 限额内完成）。
3. **本读解不判断数学结论真伪**。它核的是这份页面自身的算术、定位与自陈是否兑现；至于「四维光滑庞加莱猜想是否真的被推翻」，本读解与这份页面一样，都不构成回答——页面自己在 Caveats 里已经写明这一点。
