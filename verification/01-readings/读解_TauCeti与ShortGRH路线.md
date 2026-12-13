# 读解：Tau Ceti 与它的 ShortGRH 路线

> 对象：`github.com/TauCetiProject/TauCeti`（主库）与 `github.com/TauCetiProject/TauCetiRoadmap`（路线图库）
> 抓取：2026-11-29 21:40（GitHub API + raw）
> 读解日期：2026-11-29
>
> **跟踪记录（2026-11-30 实测复核）**：`GRH-targets.md` 仍 949,917 字节，`[x]`=0 / `[ ]`=3,799（完成数无变化）；`PROGRESS.md` 由 1 段增至 2 段（新增「11-27→11-29」窗口），落了几条 theta 提升的原料定理，但该段明写「not yet the adelic theta kernels or the seesaw identity」、协体积界「remain open」。TauCetiRoadmap 仓库整体活跃（最新 push 11-30 08:09），但近期提交多为新增其它 roadmap，ShortGRH 目标完成仍为 0。归档时 950KB 的 `GRH-targets.md` 未落盘，以字节数与计数引用（见 §4.3 与 `04-scripts/tauceti-shortgrh-snapshot/`）。
>
> **跟踪记录（2026-12-08 实测复核）**：`GRH-targets.md` 743,284 字节，`[x]`=0 / `[ ]`=3,033、area 116（较 12-07 的 3,031/116 微扩 +2，完成数仍 0）；`PROGRESS.md` 由 7 段增至 11 段（新增 12-06→12-07 共 4 段）；`STATUS.md` `state:complete` 仍 0，`to_sha`=faebe01（12-07）；main commit e3d2722（12-08 00:43Z）。关键推进：**单边路线「终点」接通**——条件于主不等式（TauCeti#49675），已形式化证出 signed prime remainder 单边界 `y^{−1/2+ε}` → Dirichlet L-函数在 `Re s>1/2` 右无零点 → Dirichlet GRH（覆盖 §6.2–6.3、§6.4(a)），但主不等式 §6.1 本身未证、仍压 Theorems A–C；其余三段在整表示（Hall↔Harish-Chandra 诱导、Casselman 比较、Schur 正交性、Capelli 恒等式）与 CM lattice（坐标展开 `y=z+O(z²)`）支线推进。判读：完成数仍 0，属「地基在推」非「完成数动」，不触发归档。
>
> **跟踪记录（2026-12-09 实测复核）**：`GRH-targets.md` 900,907 字节，`[x]`=0 / `[ ]`=3,546、area 126（较 12-08 的 3,033/116 暴增 +513/+10，为 11-30 后单日最大扩张，清单回推至 3546/126，逼近最初 3799/131，仍处「外扩生成」而非「收敛」）；`PROGRESS.md` 由 11 段增至 12 段（新增 12-07→12-07 一段：光滑态射 étale 坐标 §4.4(a)、CM lattice Galois 自同构作用于 Weierstrass 坐标 §5.2(a)、有限域 `β_η` 提升 §5.2(d)）；`STATUS.md` `state:complete` 仍 0，`to_sha`=f98bd9c（12-07）；main commit 5c0df3e（12-09 01:29Z）。判读：完成数仍 0，不触发归档。
>
> **跟踪记录（2026-12-11 实测复核）**：`GRH-targets.md` 895,651 字节，`[x]`=0 / `[ ]`=3,537、area 126（较 12-10 的 3,562/126 微缩 −25，连续两日从 +513 回落到温和外扩/微缩，波动趋稳）；`PROGRESS.md` 由 14 段增至 18 段（新增 12-08→12-10 共 4 段，核心在 CM lattice 的 Chowla–Selberg 线：坐标 `x` 是 `y` 的积分级数 §3.2(b)、Chowla–Selberg 公式 class-mean 形式 §5.4、共轭 CM lattice `C^σ` 存在并完成 §5.2、酉群 Mahler 判据、单边 bound 半平面估计 §7.4(d)）；`STATUS.md` `state:complete` 仍 0，`to_sha`=4b0afec（12-10）；main commit ded866e（12-10 23:48Z）。判读：完成数仍 0，不触发归档。
>
> **跟踪记录（2026-12-12 实测复核）**：`GRH-targets.md` 989,150 字节，`[x]`=0 / `[ ]`=3,775、area 128（较 12-11 的 3,537/126 增 +238/+2，回涨并略超 3799/131 初始基准，umbrellas 同步所致）；`PROGRESS.md` 由 18 段增至 20 段（新增 12-10→12-11 两段：abelian-schemes Layer 4 Lie charts/theta 结构刚性、酉群 theta lift 收敛并完成 Weil §6.4、Chowla–Selberg 共轭 §5.5）；`to_sha`=53445a2；main commit d39b787。判读：完成数仍 0，不触发归档。
>
> **跟踪记录（2026-12-13 实测复核）**：`GRH-targets.md` 1,034,606 字节，`[x]`=0 / `[ ]`=3,923、area 133（较 12-12 的 3,775/128 增 +148/+5，突破初始基准）；`PROGRESS.md` 由 20 段增至 22 段（新增 U(1) base change §7.3、CM lattice 形式群定义在整数上 §3.2(c)）；`STATUS.md` `state:done`=1（SiegelWeilAndRallisFormulasOnUnitaryGroups 的 Layer 2，层级完成、非目标完成）；`to_sha`=8453fb1；main commit ecd3869。判读：完成数仍 0；经第三方复核修正 state 枚举 complete→done。

---

## §0 定性 + 一句话结论

**这是「AI 写数学」的正式基建，不是一个具体的证明。** 它由 Lean FRO 与 Mathlib Initiative 孵化，规矩只有一条：**代码全部由 AI 写，路线图与评审标准由人写，AI 之间对抗式互审。**

**一句话结论：Tau Ceti 的 ShortGRH 路线是对那份 RH 证明的「重做」，不是「清理」——它的配置里明写「the formal Lean proof is not to be copied」。而它现在的进度是：3,799 个待证目标、0 个完成、131 个数学领域，框架的两端刚在 11-26/11-27 就位。**

**这回答了梅纳德那个问题——「能不能从证明里提炼出思想」——的方式很硬：要写路线图，就必须真的把论证拆成数学步骤，一步都蒙不过去。**

---

## §1 本体卡

### 1.1 主库 TauCeti

| 项 | 值 |
| :-- | :-- |
| 自述 | "An AIs-welcome Lean library downstream of Mathlib: **AI handle the implementation and review, humans write the roadmaps and review rubrics**" |
| README 自述 | "human-directed and human-reviewed roadmaps, implemented and maintained by AI contributors, **subject to adversarial review**" |
| 孵化 | Lean FRO + Mathlib Initiative，与学界、业界合作 |
| 硬约束 | "everything is written by AIs" |
| 创建 / 最后 push | 2026-06-02 / 2026-11-29T13:38:59Z |
| star / fork / open | 345 / 219 / **1,962** |
| 体积 | 914,636 KB ≈ 0.89 GB |
| 许可 | Apache-2.0 |
| 根目录文件 | `AGENTS.md`(9,869) / `COORDINATION.md`(7,327) / `README.md`(29,434) / `formalization.yaml`(4,747) / `bors.toml` / `.claude/` |

### 1.2 路线图库 TauCetiRoadmap

| 项 | 值 |
| :-- | :-- |
| 结构 | `TauCetiRoadmap/` 下 **733 个 roadmap 目录**（AInfCohomology、AbelianSchemes…、AbhyankarLemma…） |
| 已完成归档 | `Completed/` 33 项，含 `CloseoutAudit-20261030` |
| 伞状目标 | `umbrellas/`：**`GRH.toml`(51,066 B)** 与 **`GRH-targets.md`(949,917 B)** |
| 变更方式 | **human-reviewed PR**；roadmap 作者与审阅者可用 AI 辅助 |

### 1.3 ShortGRH 这一支

| 项 | 值 |
| :-- | :-- |
| 位置 | `TauCetiRoadmap/TauCetiRoadmap/ShortGRH/` |
| 主题目录 | **29 个** |
| 附带文件 | `README.md`(30,207) / `STATUS.md`(24,747) / `PROGRESS.md`(5,364) / `Suggested.lean` |
| 目标清单 | `GRH-targets.md`：937,434 字符，**3,799 个待完成条目，0 个已完成**，131 个 area |
| 状态文件 | `STATUS.md` 里逐层记录 `partial` / `unassessed`，无一条 `complete` |

---

## §2 它立了两套规矩

### 2.1 路线图归人

> "Humans own the roadmap for Tau Ceti, which lives in the TauCetiRoadmap repository (mostly in the form of markdown files, together with a small amount of Lean); **changes are made via human-reviewed pull requests there.**"

路线图的粒度细到什么程度？看 `GRH-targets.md` 的一条：

```
- [ ] `AInfCohomology.AI.1.3` — §AI.1.3 Multiplicativity
      (needs: AInfCohomology.AI.1.1, AInfCohomology.AI.1.2,
              EnhancedDerivedSheaves.E1.2, EnhancedDerivedSheaves.E1.4,
              PerfectoidSpaces.P0.3)
```

**每条 = 一个可证目标 + 它依赖谁。** 3,799 条这样的条目，构成一张以数学命题为节点的依赖图。

### 2.2 代码归 AI，审查也归 AI，标准归人

> "Review of implementation PRs is **entirely driven by AIs**. These operate according to a fixed open source rubric. **Humans write the rubric**, and update it as the project evolves."

| 机制 | 细节 |
| :-- | :-- |
| 判决 | 三档：`block` / `changes requested` / `approval` |
| CI 分层 | PR preflight（改动模块的完整 environment-linter、docstring、suppression、source style）／staging checks（批量构建、依赖 bump、范围不确定时）／`full-lint` 标签与每日扫描（全库 linter，扫出别处坏了会开修复 PR） |
| 现状 | 自动触发 review 的基础设施已建好，**但「it is currently switched off」**，暂时命令行跑 |
| 外部复现 | `tauceti-review <PR>`（TauCetiReview 仓库），用你自己的 Claude/Codex 订阅跑**同一个引擎与 rubric**，在 clean room 里执行以保证可复现 |
| 治理标签 | `dont-repair-in-queue` / `hold` / `keep` / `mathlib-overlap` |

**这套东西的要点不在「AI 能审代码」，在于「审查标准是公开的、可复现的、由人维护的」。** 一个人可以拿自己的订阅，把同一份 rubric 跑一遍，看结论是否一致。

---

## §2.5 仓库文件里的不实与过时说法的清单

### 一、硬错

**本类未见条目。** 这个项目的文档在多处主动声明了自己的时效与可疑度，列出来说明为什么核完都不成立：

| 可能出问题的点 | 判定 | 实际情况 |
| :-- | :-- | :-- |
| `PROGRESS.md` 的叙述 | 非硬错 | 文件开头自标「Generated; the prose is not security-validated」 |
| `STATUS.md` 的覆盖率 | 非硬错 | 机器生成，带 `to_sha` 与时间戳，可追溯到具体提交 |
| `Completed/` 的结项 | 非硬错 | 附 `CloseoutAudit-20261030`，结项要过审计 |

### 二、表述偏差

| 原文 | 偏在哪 | 实际应有 |
| :-- | :-- | :-- |
| 「formalize as much mathematics as we can … at **the highest quality** we can」 | 志向写成陈述 | 这是目标不是现状；ShortGRH 现在 0 个目标完成 |
| 「AI handle the implementation **and review**」 | 易读成「审查已自动化」 | README 后文自承：自动触发 review 的基础设施「is currently switched off」，现在命令行手跑 |
| `PROGRESS.md` 首报「**both ends of its analytic frame are now in place**」 | 可与「3,799 项 0 完成」并列，读成「快好了」 | 两端就位、中间 3,799 个空格；这是「刚开始」的准确表述 |

### 三、已被推翻

| 说法 | 时刻 | 说明 |
| :-- | :-- | :-- |
| 无 | 2026-11-27（首份进度报告日） | 该路线 11-26/11-27 才启动，到抓取日 11-29 尚无被后续事实推翻的判断 |

### 四、未确证

| 项 | 查了哪里 | 为何查不到 |
| :-- | :-- | :-- |
| 29 份 roadmap 正文的数学正确性 | 只取了 ShortGRH 的 README／STATUS／PROGRESS | 29 个主题目录的正文未逐份读 |
| `STATUS.md` 里 Layer 1–9 与 roadmap 章节号的对应 | coverage 块只有 Layer id | 需对照每份 roadmap 的正文结构 |
| forgejo 镜像上的 `#6959` 是什么 | `PROGRESS.md` 的 PR 列表里出现 | 自建 Git 服务，未逐个查 |
| 「adversarial review」的实际判据强度 | 只读了机制描述 | rubric 本体在 TauCetiReview 仓库，未读 |

本清单只说明上述说法在措辞或证据上站不稳，不构成对 ShortGRH 数学内容真伪的判断。

---

## §3 三个要害

### 要害一：`GRH.toml` 的一句「不许抄」，把两条路线分开了

这是全文最要紧的一句配置（`umbrellas/GRH.toml` 的 `description`）：

> "The generalized Riemann hypothesis (GRH), the Riemann hypothesis for Dirichlet L-functions: the family **ShortGRH** and the roadmaps it cites. **Follow the roadmaps; results may be generalised and proved by other routes, and the formal Lean proof is not to be copied.** Only where a roadmap of that family is demonstrably wrong or misses a step, and the formal proof shows what is right, correct it in a form consistent with the formal proof and say so in the pull request."

拆开看，三个动作：

| 动作 | 原文 | 含义 |
| :-- | :-- | :-- |
| 照着路线图做 | "Follow the roadmaps" | 数学步骤从人类的 roadmap 来，不从 Alpöge 的代码来 |
| 允许走别的路 | "results may be generalised and proved by other routes" | 证明路径可以不同 |
| **禁止抄代码** | "the formal Lean proof is **not to be copied**" | 这是关键的一条 |
| 例外 | 只有 roadmap「demonstrably wrong or misses a step」时，才按形式证明纠正，并在 PR 里说明 | 人类也会错，但要说明白 |

**所以我们以为的「社区在整理那份证明」，其实是两条并行的工程：**

| 路线 | 仓库 | 做什么 | 与 Alpöge 代码的关系 |
| :-- | :-- | :-- | :-- |
| **清理** | `leanprover-community/riemann-hypothesis` | 改写法、拆 lemma、补 docstring，**不改论证** | 直接用，逐行改 |
| **重做** | `TauCetiProject/TauCeti`（ShortGRH） | 按人类写的新 roadmap，从数学重做一遍 | **禁止抄** |

而 `riemann-hypothesis` 的 `AGENTS.md` 那句「If you have agent time to spare and no particular change in mind, work on the GRH roadmap of Tau Ceti instead」，现在读起来意思完全不同了——**它不是「去帮忙」，是「换一条路，去重做一份」**。

### 要害二：3,799 个目标、0 个完成——「理解」被量化成待证清单

`GRH-targets.md` 完整下载后是 937,434 字符、949,917 字节：

| 量 | 值 |
| :-- | --: |
| 待完成条目 `[ ]` | **3,799** |
| 已完成条目 `[x]` | **0** |
| 覆盖的数学领域（area） | **131** |

而 `STATUS.md` 里逐层记录的覆盖率，全部是 `partial` 或 `unassessed`，**没有一条 `complete`**。

`PROGRESS.md` 的第一条记录写得很清楚：

> "## ShortGRH: 2026-11-26 to 2026-11-27
> This is the **first report** for the shorter route to the generalized Riemann hypothesis, and **both ends of its analytic frame are now in place**."

两端就位，中间是 3,799 个空格。

**这件事的意义**：把「理解一份 1737 万行的证明」变成「填一张 3,799 项的清单」。填不出来的地方，就是没理解的地方。**这是我所见过的、对「理解」最不留情面的工程化。**

### 要害三：roadmap 的主题名，把「做法」换成了「对象」

把 ShortGRH 的 29 个主题与 `grh-lean` 的 `New/` 目录并排看：

| Lean 目录（做法） | roadmap 主题（对象） |
| :-- | :-- |
| `Spanning`（张成） | `CompositeThetaLiftsAndShortForms`（复合 theta lift 与短形式） |
| `Congruences`（同余） | `CongruencesOfTwistedThetaLifts`（扭 theta lift 的同余） |
| `Determinant`（行列式） | `DeterminantsOfThetaLiftChains`（theta lift 链的行列式） |
| `Derivatives`（导数） | `DivisibilityOfThetaDerivatives`（theta 导子的整除性） |
| `UpperBound + OneLift` | `OneSidedPrimeSumBoundsAndAdmissibleData`（单边素数和界与可容数据） |

**名称一一对应，但词汇层级换了**：Lean 目录名说的是**做法**（张成、上界、行列式），roadmap 主题名说的是**数学对象**（theta lift 链、酉群上的 Siegel–Weil 公式、Poincaré 级数的二阶矩）。

还有几个主题在 Lean 目录里根本没有对应词：

- `SiegelWeilAndRallisFormulasOnUnitaryGroups`
- `HolomorphicDiscreteSeriesOfUnitaryGroups`
- `GaloisRepresentationsOfUnitaryEigenforms`
- `SelmerBoundsForAnticyclotomicTwists`

**这说明写 roadmap 的人在做的不是「翻译目录名」，是把论证重新组织到数学的坐标系里。** 那一步才是「理解」。

---

## §4 先算后说

算据脚本 `verify_tauceti.py`，七组。

### 4.1 两个仓库的规模（组 A）

见 §1。主库 1,962 open、0.89 GB、PR 编号已到 4.7 万（`PROGRESS.md` 里出现的 PR 号区间 46152–47375，另有 forgejo 镜像上的 #6959）。

### 4.2 ShortGRH 的结构（组 B）

29 个主题目录 + 四个状态文件。**四个文件的分工很值得学**：

| 文件 | 作用 |
| :-- | :-- |
| `README.md` | 路线图总纲（人写，human-reviewed） |
| `STATUS.md` | 当前快照（机器生成，逐层 `partial`／`unassessed`） |
| `PROGRESS.md` | 只增不改的落地记录（按合并 PR 的窗口分段） |
| `Suggested.lean` | 建议的 Lean 骨架 |

### 4.3 目标清单（组 D）

| 量 | 值 |
| :-- | --: |
| 字符 / 字节 | 937,434 / 949,917 |
| area | 131 |
| 待完成 | 3,799 |
| 已完成 | 0 |

**注**：首次抓取被截断到 13.6%（只拿到 525 条），重取完整后才是这个数。**这一条要留痕**——不然会低估两个数量级。

### 4.4 进度的机器可读性（组 E）

`STATUS.md` 里每条 roadmap 都带一段 `<!--tauceti-coverage:v1 {...}-->` JSON：

```
{"roadmap":"ShortGRH/AbelianSchemesWithThetaStructuresAndTheirCohomology",
 "layers":[{"id":"Layer 1","remaining":"no cited work yet for §1.4, 1.5; §1.1, 1.2, 1.3 begun","state":"partial"},
           {"id":"Layer 2","state":"unassessed"}, …]}
```

**这是我们上一轮说 riemann-hypothesis 缺的那个「进度指标」——Tau Ceti 有，而且细到 Layer 与 section。**

### 4.5 审查基础设施（组 F）

见 §2.2。

---

## §5 这个仓库作为「文本」的问题

| 现象 | 说明 |
| :-- | :-- |
| README 29,434 字节 | 极长，且混杂着缓存机制、Mathlib updater、Label 治理、Lean Pool 关系——新人很难找到入口 |
| 自动 review「currently switched off」 | 建好了不用，说明成本或稳定性还不够；现状是命令行跑 |
| `STATUS.md` 机器生成、`PROGRESS.md`「the prose is not security-validated」 | 都自我声明了可疑度，处理得当 |
| 1,962 open | 与 riemann-hypothesis 的 1,060 一样，产能大于审查产能 |
| forgejo 镜像 | 说明主平台之外还有一套自建 Git（`git.taucetiproject.org`），信息分散在两处 |
| ShortGRH 的 `metadata.toml` 只有 18 字节 | 近乎空文件，看不出用途 |

---

## §6 公平起见

**一、把「谁负责什么」写进了项目描述的第一句。** 「AI handle the implementation and review, humans write the roadmaps and review rubrics」——一句话说清分工，不用读者猜。

**二、审查标准是公开可复现的。** 同一份 rubric、同一个引擎、clean room 执行，外人可以拿自己的订阅跑一遍。**这是「可信」而非「请相信我」的做法。**

**三、`GRH.toml` 那句「not to be copied」是罕见的自我设限。** 抄一份能跑的代码是最省事的路，它主动禁掉了。

**四、进度是机器可读的。** 逐层 `partial`／`unassessed`，带 section 编号，可被脚本消费。

**五、`PROGRESS.md` 只增不改（append-only）**，且标明「the prose is not security-validated」——一份历史记录该有的样子。

**六、`Completed/` 有 `CloseoutAudit`。** 结项要过审计，不是宣布完成就算。

---

## §7 可靠性总表

| 层 | 内容 | 判断 | 说明 |
| :-- | :-- | :-- | :-- |
| 元数据 | star / open / 体积 / 日期 | ★ 严格 | GitHub API，时间戳可查 |
| 分工声明 | 「人类写 roadmap 与 rubric」 | ★ 严格 | 项目描述与 README 两处一致，并有 `AGENTS.md`／`COORDINATION.md` 落实 |
| 禁止抄代码 | `GRH.toml` 的 description | ★ 严格 | 原文可查 |
| 目标数量 | 3,799 / 0 / 131 | ★ 严格（完整下载后统计） | 首次抓取截断，已重取 |
| 进度状态 | 全部 partial/unassessed | ★ 严格 | `STATUS.md` 的机器可读块 |
| 启动时间 | 11-26–11-27 首报 | ★ 严格 | `PROGRESS.md` 第一段 |
| 数学内容 | roadmap 的具体正确性 | **无法判断** | 需要读 29 份 roadmap 的正文，本读解未做 |

---

## §8 三句话

**第一句：这是「AI 写数学」的正式基建，规矩一句话——代码归 AI，路线图与标准归人，AI 互审。** 它由 Lean FRO 与 Mathlib Initiative 孵化，不是民间项目。

**第二句：它对那份 RH 证明的选择是「重做」，不是「清理」。** `GRH.toml` 明写「the formal Lean proof is not to be copied」——把证明路径重新走一遍，是理解的最硬检验。

**第三句：进度是 3,799 个待证目标、0 个完成、131 个领域。** 两端刚在 11-26/11-27 就位，中间全是空格。**填不出来的地方，就是没理解的地方。**

---

## §9 完整生态图（本会话的收束）

到这里，这条链上每一环都有了具体的人和仓库：

| 环 | 谁 | 产物 | 我们核过什么 |
| :-- | :-- | :-- | :-- |
| 提出 | Alpöge × Claude | `remark.pdf` + 1,737 万行 | 脚注 3、theta lift/√X、时间线 20 条 |
| 形式验证 | Sutherland（+ 我们的独立复现） | `/grh`、`/shortgrh` | 三内核、comparator、Schoenfeld 界、9,843 jobs |
| 压缩 | Sernau × Claude | `grh-lean`（47.7 万 / 11.3 万行） | 三个行数口径、五定理归约、anyGeometry 0 次 |
| **清理** | 社区 90 人 | `riemann-hypothesis`，1 万 PR | `AGENTS.md` 四条「不要」、1,060 排队 |
| **重做** | Tau Ceti（AI 写、人定路线） | 29 个主题、3,799 目标 | `GRH.toml` 的「不许抄」、`STATUS.md` 覆盖率 |
| 归宿 | Mathlib | — | 尚未 |

**人类的三个位置**（这条链上人还剩下什么）：

| 位置 | 在哪 | 干什么 |
| :-- | :-- | :-- |
| 写路线图 | TauCetiRoadmap，human-reviewed PR | 把论证拆成 3,799 个可证目标，并判断「哪一步漏了」 |
| 写评审标准 | rubric（开源、可复现） | 定「什么算好」 |
| 判断例外 | `GRH.toml` 的例外条款 | 当 roadmap 与形式证明冲突时，判断谁对，并说明理由 |

**这三件事都不能外包给 AI，因为它们的共同点是：判断标准本身要由人承担。**

而 Maynard 那句「关键的瓶颈在于人类的理解力」——在这个仓库里，它变成了三份文件：一份 949 KB 的目标清单、一份逐层的覆盖率、一份只增不改的进度记录。

---

## 附录

- 算据脚本：`verify_tauceti.py`（七组）
- 算据汇编：`附录_TauCeti与ShortGRH_算据脚本.md`
- 抓取原文件：`README.md`、`AGENTS.md`、`COORDINATION.md`、`GRH.toml`、`GRH-targets.md`(949,917 B)、`sgrh_STATUS.md`、`sgrh_PROGRESS.md`、`sgrh_README.md`
- 依赖图测绘：`读解_GRH-targets依赖图测绘.md`（配套，测绘 3,799 目标的 needs/serves 依赖网）
