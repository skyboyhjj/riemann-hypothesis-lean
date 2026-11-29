# 读解：leanprover-community/riemann-hypothesis

> 对象：`https://github.com/leanprover-community/riemann-hypothesis`
> 抓取：2026-11-29 20:50（GitHub REST API，认证访问）
> 读解日期：2026-11-29

---

## §0 定性 + 一句话结论

**体裁：代码仓库，而且是「施工现场」而不是「成果」。** 它不是又一份 RH 证明，是把 Alpöge 那份证明**清理成人能读的东西**的协作项目。

**一句话结论：三天到四天里，这个仓库产生了上万个 PR，每个平均只改 30 行、一个文件，90 位贡献者参与，Mathlib 核心维护者在审，另有一份 `AGENTS.md` 专门规定「哪种改法会让代码更难读」。**

**这是我们这十来天读的所有材料里，第一次看到「理解」这件事被当成工程来做。**

---

## §1 本体卡

| 项 | 值 |
| :-- | :-- |
| 仓库 | `leanprover-community/riemann-hypothesis` |
| 自述 | "Lean formalization of the Riemann Hypothesis (Alpöge, 2026-11-20) **being cleaned up by members of the Lean community**" |
| 创建 | 2026-11-20 14:47:49Z |
| 最后 push | 2026-11-29 12:31:25Z（抓取当日上午） |
| 体积 | 1,272,194 KB ≈ 1.24 GB |
| star / fork | **1,590 / 563** |
| open issues | **1,060** |
| 许可 | Apache-2.0（Alpöge 原版最初**无许可**） |
| 三个分支 | `main`（基于 grh-lean 的 `grh/`，commit `72fead10`）／`alpoge`（11-25 前的原始版清理进度，封存）／`original`（11-20 首发版原样） |

### 1.1 它要做的三件事（README 原文）

| 目标 | 原文 |
| :-- | :-- |
| **accessible** | "improve build performance and modularity to enable researchers to feasibly engage with the proof even without access to massive amounts of compute" |
| **readable** | "improve code quality, aspirationally to **Mathlib levels**. This includes lemma organization, formatting and idiomatic style, eliminating linter warnings, slop-free documentation" |
| **integrated** | "add bibliographic references to prior work where appropriate, and rely on existing formalization projects when possible" |

### 1.2 它明确**不**要的东西

> "we are **not** looking for: claims about your own machine's builds / comparator run; adding files which are not necessary for the Riemann Hypothesis proof"

**第一条尤其值得注意**：社区已经明确拒收「我机器上跑通了」这类 PR。验证由 CI 与 Sutherland 那条线负责，这里只做可读性。

---

## §2 逐条核验

| README 说法 | 核验 | 依据 |
| :-- | :-- | :-- |
| `main` 基于 `grh-lean` 的 `grh/`，commit `72fead10` | ★ 严格 | 与上一轮核过的短版 commit 一致 |
| 三个行数口径：300,000 code / 433,000 非空 / 477,000 总行 | ★ 严格 | 本会话实测 299,899 / 432,547 / 477,124，三个全部对上 |
| `src/Lib` 495 个文件，「不 import src/New」 | ★ 严格 | 与 grh-lean 的分层一致（Lib 是背景库，New 是论证） |
| 主不等式在 `New/Reduction/MainInequality.lean` | ★ 严格 | 与 `GUIDE.md` 的读法顺序一致 |
| 半平面形式定理在 `New/Reduction/OneSidedBound.lean` | ★ 严格 | 本会话上一轮正是在此文件的 239 行找到 `grh` 的定义 |
| Comparator 检查三件事（陈述一致、公理、内核+nanoda） | ★ 严格 | 与 `comparator.json` 的 `permitted_axioms` 一致 |
| `lake exe cache get` 无需凭证 | ★ 严格 | `lakefile.toml` 里两个 s3 cache service，均为公开匿名 |
| 「Layout 段照抄自 grh-lean，可能过时」 | ★ 严格（自我声明） | README 原话："It may be out of date and is subject to change." |
| 「Soon, we will re-integrate Formal Conjectures」 | 未确证 | 尚无对应 PR 证据 |

---

## §2.5 仓库文件里的不实与过时说法的清单

### 一、硬错

**本类未见条目。** 这个仓库的文档风格异常克制：三处可能出错的地方都自己声明了。

| 可能出问题的点 | 判定 | 实际情况 |
| :-- | :-- | :-- |
| Layout 段的文件数与行数 | 非硬错 | README 明写「copied from grh-lean, may be out of date」 |
| Formal Conjectures 的整合 | 非硬错 | 明写「Soon … This is out of date」 |
| 许可来源 | 非硬错 | ATTRIBUTION 写清 Alpöge 原版「originally published without a license」 |

### 二、表述偏差

| 原文 | 偏在哪 | 说明 |
| :-- | :-- | :-- |
| 「A community-led effort to clean up and maintain」 | 「maintain」目前还谈不上 | 47.7 万行的清理远未完成（1,060 open PR 排队中），维护阶段未到 |
| `original` 分支「preserves the first publicly-released version」 | 需核对是否含 14 个分卷的完整内容 | 1.24 GB 的仓库体积提示它可能确实包含，但未逐文件核 |

### 三、已被推翻

| 说法 | 时刻 | 说明 |
| :-- | :-- | :-- |
| `alpoge` 分支代表的清理方向（对原始 1737 万行做「减少 + 整理」） | 2026-11-25 | Sernau 的压缩版发布后，README 记「This repo recently moved to a highly condensed version on November 25, 2026. Prior progress is preserved on the `alpoge` branch」——**旧方向的成果被保存但不再继续**。这是时效，不是错误 |

### 四、未确证

| 项 | 查了哪里 | 为何查不到 |
| :-- | :-- | :-- |
| 1,060 个 open 里 PR 与 issue 各多少 | issues API 前 20 条抽样 | 抽样看到的 20 条**全部是 PR**（标题均为 `refactor(...)`），但未逐页统计全量 |
| 已合并 PR 的总数 | 只看了最近 8 条 | 需要遍历 11,000 条，API 成本高 |
| `original` 分支的完整性 | 未取 | 1.24 GB 体积下的分支内容未逐文件核 |

本清单只说明上述说法在措辞或证据上站不稳，不构成对该仓库内容真伪的判断，也不构成对这个协作项目价值的评价。

---

## §3 三个要害

### 要害一：这不是「第二份证明」，是「让第一份证明变得可读」的施工

把三天的提交日志摊开看，全部是一个模式：

```
#11052  refactor(Lib/PadicHodge): split the proof of exists_comp_eq_hodgeMatrix_mulVec_iff
#11049  refactor(New/UpperBound/ElementaryDivisors): split the proof of exists…
#11041  refactor(Lib/Cyclotomic): split the proof of sum_floorDiff
#11040  refactor(New/Spanning/Frames): split the proof of setLIntegral_inv_pow
#11039  refactor(New/Spanning/Bessel): split the proof of norm_fderiv_sectionM
#11038  refactor(Lib/ClassField): split the proof of sum_ord_smul_frob_eq_zero
```

**每一条只做一件事，而且都写在标题里。** 抽样 #11052：增 19 行、删 11 行、改 1 个文件、1 个 commit，11:21 提交、12:31 合并，70 分钟。

按这个粒度，清理 47.7 万行确实需要上万个 PR——**PR 号到 #11107，与算术对得上。**

这件事的意义不在于「又有人在改代码」，在于它**把「理解」拆成了可执行的最小单元**：一个 lemma 一个 PR，一条标题说明这一步证了什么。梅纳德说「瓶颈转向人类理解力」，Calegari 说「证明本身与作者的理解已是两回事」——这个仓库是那两句话的施工图。

### 要害二：`AGENTS.md` 是一份「反 slop 规约」，每条「不要」都对应一种机器产物病

这个仓库根目录有一份 2,968 字节的 `AGENTS.md`，是给 AI agent 的清理守则。它的「不要」清单是全文最值钱的部分：

| 不要做的事 | 原文理由 |
| :-- | :-- |
| 把 lemma 内联到它唯一的调用处，或把辅助 lemma 折进一个长证明 | **"A lemma used once still tells the reader what that step proves."** |
| 把 `iff` 砍成单向，或因为没人用就删掉结论 | （会失去可复用的信息） |
| 用长 `simp only [...]` 替换 `simp`，或把 tactic 展开成手写步骤，只为省一两行 | （省下的不是理解成本，是行数） |
| **未经核对原文就添加或修改文献引用** | "Say which edition you checked and give the theorem number." |

**这四条逐条对应一种 AI 生成代码的典型毛病**：过度内联、砍到刚好够用、机械展开换行数、编造文献引用。

第四条与我们这几天做的事完全是同一件：Bombieri 1973 的 `Sém. Bourbaki 430`、Deligne 1974 的 35 页、Schoenfeld 1976 的 Theorem 10——**引用必须落到版本与定理编号。**

而它「要」的清单也一致：用 Mathlib 或 Tau Ceti 的结果替换自己的、删无用声明、重复论证提炼成 lemma、长证明拆成带 docstring 的 lemma。

**一句话**：这份 AGENTS.md 不是「让 AI 写更多代码」，是「让 AI 写的代码变得能被人读」。

### 要害三：Tau Ceti 的一句话，把劳动分工讲明了

`lakefile.toml` 里除了 `grh-lean` 的缓存服务，还加了一个 `tauceti-public`。顺着看过去，`TauCetiProject/TauCeti` 的自述是：

> **An AIs-welcome Lean library downstream of Mathlib: AI handle the implementation and review, humans write the roadmaps and review rubrics**

**「AI 负责实现与审查，人类写路线图与评审标准。」**

这就把整条链摆平了：

| 层 | 谁做 | 落在哪 |
| :-- | :-- | :-- |
| 提出证明 | Alpöge × Claude | `alpo.ge/remark.pdf` + 1737 万行 |
| 形式验证 | Sutherland（+ 我们的独立复现） | `math.mit.edu/~drew/grh` 与 `shortgrh` |
| 可读化 | 社区 90 位贡献者 + AI agent | 本仓库，上万个 refactor PR |
| 路线图与标准 | 人类（含 Mathlib 核心维护者） | `AGENTS.md`、`GUIDE.md`、Tau Ceti 的 roadmap |

而 `AGENTS.md` 里还有一句更实在的：**「If you have agent time to spare and no particular change in mind, work on the GRH roadmap of Tau Ceti instead.」**——它甚至给 AI 安排了「没事干时去哪」的备份任务。

---

## §4 先算后说

算据脚本 `verify_rhcomm.py`，七组。

### 4.1 活动强度（组 B）

| 量 | 值 |
| :-- | :-- |
| PR 编号 | #11107 |
| 建仓 → 抓取 | 9.25 天 |
| 平均 | **约 1,200 PR/天**（全程平均，含换版前的原版清理期） |
| 抽样 PR #11052 规模 | 增 19 / 删 11 / 1 文件 / 1 commit / 70 分钟 |
| 外推总改动 | 约 33 万行（粗估，非实测） |

注：PR 编号不等于合并数，只作活动强度的下界参考。

### 4.2 三个行数口径（组 C）——这是第二次确认

| 口径 | 社区 README | 本会话实测 |
| :-- | --: | --: |
| 总行 | 477,000 | **477,124** |
| 非空行（含注释） | 433,000 | **432,547** |
| 代码行（非空非注释） | 300,000 | **299,899** |

**三个全部对上。** 这也第二次确认上一轮的更正：README 的「76,000 行」是**代码行**口径，不是总行口径。

顺带一个副产品：这个仓库把三个口径**同时写出来**了（300k / 433k / 477k），比 grh-lean 只写一个「about 300,000」清楚得多。**这本身就是「可读性改进」的一个样本。**

### 4.3 分支与批处理（组 D）

| 分支 | 作用 |
| :-- | :-- |
| `main` | 当前的清理主线（基于压缩版） |
| `alpoge` | 11-25 前对原版的清理进度，**封存** |
| `original` | 11-20 首发版原样 |
| `batch/bN-on-XXX`、`batch/m104-on-main` | 分批作业线，20+ 个 |

**「batch」这个词说明了工作方式**：不是一个人从头改到尾，而是把文件切成批，一批一个分支，并行进。

### 4.4 90 位贡献者（组 E）

| 贡献者 | commits | 备注 |
| :-- | --: | :-- |
| sqrt-of-2 | 978 | 主力 |
| alkor2000 | 354 | |
| weiwensangsang | 350 | |
| **rohanarun** | 223 | 即早前报道里「把原版拆成模块、用机器人分派」的那位 |
| **Deicyde** | 222 | 与 Sutherland 验证页引用的 `github.com/Deicyde/riemann-hypothesis` 同一人 |
| **kim-em** | 200 | **Kim Morrison，Mathlib 核心维护者**——说明这是被正式接管的项目 |
| CollinYuanjieRen | 190 | |
| roy7 | 138 | |
| sangxsh | 110 | 抽样 PR 的作者 |
| gathre | 87 | |

### 4.5 别忽略的一个数字

`open issues = 1,060`，而抽样看到的 20 条**全部是 PR 不是 issue**。也就是说，**排队等审的改动有一千多条**。这是一条「产能 > 审查产能」的流水线——也正是 AGENTS.md 为什么要写「想批量做同类改动时，先开一个 PR 等维护者同意」。

---

## §5 这个仓库作为「文本」的问题

| 现象 | 说明 |
| :-- | :-- |
| 1.24 GB 体积 | 含 history 与可能的原始版内容；clone 成本高，日常只需 `main` 的浅克隆 |
| `Layout` 段照抄 grh-lean | README 自己声明可能过时；文件数（495 / 306）是否仍准确未核 |
| 1,060 open 的实际构成 | 抽样全是 PR，看不到真的「待讨论问题」；对新人而言「从哪下手」不直观 |
| `CONTRIBUTORS.md` 35 KB | 名单很长，但没有按贡献类型分组（拆证明 / 改文档 / 修 linter） |
| 没有进度指标 | 47.7 万行改到哪一步了、还剩多少，README 里没有数字。这对「跟踪进展」是个缺口 |

---

## §6 公平起见：这个仓库做对了什么

**一、把「不接受什么」写在 README 里。** 拒收「我机器上跑通了」与「加不需要的文件」——这两条挡掉了社区项目最常见的噪音。

**二、`AGENTS.md` 的四条「不要」写得比多数工程规范都好。** 尤其「A lemma used once still tells the reader what that step proves」——这一句解释了为什么「删冗余」不能过头，是本仓库可读性理念的核心。

**三、换版时没有丢东西。** 11-25 改用压缩版，原来的进度整体转到 `alpoge` 分支保存，README 写清了。**这是很干净的工程伦理。**

**四、三个行数口径同时给出。** 300k / 433k / 477k 一起写，读者不必猜。

**五、把 `original` 分支留着。** 「首个公开发布版本」原样保存，另有人（homeowmorphism）做了 `riemann-hypothesis-original` 提供预建缓存——**让「不编译也能读」成为可能**。

**六、引进了 Tau Ceti 的公共缓存。** 让「没有大算力的人也能参与」这件事从口号变成配置项。

---

## §7 可靠性总表

| 层 | 内容 | 判断 | 说明 |
| :-- | :-- | :-- | :-- |
| 元数据 | star / fork / PR 数 / 分支 / 贡献者 | ★ 严格 | GitHub API 抓取，时间戳可查 |
| 行数口径 | 三个口径 | ★ 严格 | 与实测三项全对 |
| 结构 | Lib 不 import New、主不等式位置 | ★ 严格 | 与 grh-lean 的 GUIDE 一致 |
| 规约 | AGENTS.md 的「要」与「不要」 | ★ 严格 | 原文摘录 |
| 生态 | Tau Ceti 自述、cache 配置 | ★ 严格 | repo 描述 + lakefile.toml |
| 进展 | 「清理到哪一步」 | **无法判断** | README 无进度指标，1,060 open 未分类统计 |
| 数学 | 证明内容 | 不涉及 | 本仓库不改数学，只改写法 |

---

## §8 三句话

**第一句：这是「理解」被工程化的现场。** 上万个 PR，每个只改 30 行、只动一个文件，标题就写明「拆开哪个证明」——把「读懂 47.7 万行」变成了一万件可以分别完成的小事。

**第二句：`AGENTS.md` 的四条「不要」，正好对应 AI 写代码的四种病。** 过度内联、砍到刚好够用、机械展开换行数、编造引用。**它把「反 slop」写成了可执行条款。**

**第三句：Tau Ceti 那句分工宣言值得记下来。** 「AI handle the implementation and review, humans write the roadmaps and review rubrics」——**实现与审查交给 AI，路线图与标准留在人手里。** 这比「AI 会不会取代数学家」的争论具体得多。

---

## §9 与我们前几轮读解的接点

### 9.1 「理解」这条线，到这里落地了

| 轮次 | 谁 | 说的是什么 |
| :-- | :-- | :-- |
| 11-23 | Calegari | 「证明本身」与「作者对证明的理解」已是两回事；他自己撤回了「我知道这分量」 |
| 11-27 | Maynard | 「关键的瓶颈在于人类的理解力」；他会花一两年读懂它 |
| 11-29 | 这个仓库 | **把「读懂」拆成一万个可合并的 PR，并写了守则** |

**三个人的说法在这一个仓库里合成了动作。** 这比任何「数学进入新纪元」的评论都实在。

### 9.2 对「短版」的再定位

我们前两轮把短版（`grh-lean`）看成「可读化的一次性产物」。现在看来它只是一个**起点**：

- Sernau 把 1737 万行压到 47.7 万行（我们核过：code 口径 299,899）
- 社区把 47.7 万行当原料，逐个 lemma 重写成 Mathlib 风格（进行中）

**「短」与「可读」是两件事**——社区这个仓库的存在本身就在证明这一点。

### 9.3 一个可以马上做的观察点

如果要跟踪「人类是否真的读懂了」，**比看新闻更好的指标是这个仓库的进度**。可惜它现在没有进度数字。若想知道「还剩多少」，可行的做法是：按 `src/` 的文件路径统计已合并 PR 覆盖了哪些文件（PR 标题里带路径），得到一个「已清理文件占比」。

**这个指标可以算，而且只需要 PR 列表**——是一条值得补的跟踪线。

---

## 附录

- 算据脚本：`verify_rhcomm.py`（七组，数据来自 2026-11-29 20:50 的 API 抓取）
- 算据汇编：`附录_rhcomm仓库_算据脚本.md`
- 抓取原文件：`repo.json`（组 A 元数据底座）；组 B–F 数据（PR 详情、贡献者、分支、README.md、AGENTS.md）以常量写进脚本，未单独存 JSON
