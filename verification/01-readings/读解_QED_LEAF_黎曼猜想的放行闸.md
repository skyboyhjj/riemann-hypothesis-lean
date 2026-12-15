# 读解：QED_LEAF —— 黎曼猜想 Lean 证明的放行闸

> 对象：Vaibhav Bajpai, Oliver Rheinbach. *Re-checking the Lean Formalization of the Riemann Hypothesis — QED_LEAF: a Release Gate for Lean 4 with a Proved Decision Policy*. arXiv:2612.17783v1 [cs.LO], 10 Dec 2026, 22 页。
> 作者机构：Technische Universität Bergakademie Freiberg（两人同校）。
> 代码：`github.com/vaibhav-baj/QED_LEAF`（Apache 2.0，commit 18af10a）。
> 读解日期：2026-12-15。材料：arXiv v1 PDF（596,449 B，22 页，`%%EOF` 完整）与 `pdftotext -layout` 抽取文本。

## 复核附注（2026-12-15 归档会话二次复核）

> 本读解随验证包 `QED_LEAF_读解包_20261215.zip` 归档。以下为归档会话的独立复核记录，与读解正文可分离阅读。

| 复核项 | 结果 |
| :-- | :-- |
| 包内 7 文件 sha256 | ★ 全对（逐项比对 `CHECKSUMS.txt`；解压落点目录名实为 `pkg_qedleaf_20261215`） |
| `verify_qedleaf.py` 复跑 | ★ 退出码 0，输出与 `verify_out.txt` 逐字节一致（44 PASS / 0 FAIL） |
| 论文定性 | ★ 一致：论文本体（工具 + 实证研究），非报道非元文本；不判「定义是否即黎曼猜想」 |
| 读解核心发现 | ★ 复核成立：44 项算据自洽，硬错 0；唯一表述偏差是 GRH 两版行数取 README 约数（76,000/300,000），非本库实测（112,854/477,151） |

复核环境：Python 3.13，仅标准库，不联网。归档落点：读解→`01-readings/`，附录→`04-scripts/`，脚本与原文→`04-scripts/qedleaf-snapshot/`（paper.txt + verify_qedleaf.py + verify_out.txt）。`paper.pdf`（596,449 B）保留在工作区根 zip 内、sha256 锁于 `CHECKSUMS.txt`，未随 git 提交。

## §0 定性 + 一句话结论

**体裁：论文本体（工具 + 实证研究），不是报道、不是元文本。** 它提出一个工具（QED_LEAF），用 23 个测试样本、279 个定理变体和两个大规模案例（GRH 两版、RH 一版）报告测量。读法：核数字自洽、核它自己声明的证明范围、核它没有说的地方。

**一句话结论：这是一份把「离线复检」做成有判据的放行闸的工程报告；它把最难的那一格（这些形式命题是不是我们说的黎曼猜想）明说留在人手里，其余都做成了可证或可查的。**

## §1 本体卡

| 项 | 值 |
| :-- | :-- |
| 标题 | Re-checking the Lean Formalization of the Riemann Hypothesis — QED_LEAF: a Release Gate for Lean 4 with a Proved Decision Policy |
| 作者 | Vaibhav Bajpai, Oliver Rheinbach（TU Bergakademie Freiberg） |
| arXiv | 2612.17783v1 [cs.LO]，10 Dec 2026（仅 v1） |
| 篇幅 | 22 页；7 张表、3 张图、24 条参考文献 |
| 代码 | `github.com/vaibhav-baj/QED_LEAF`，commit 18af10a，Apache 2.0 |
| 资助 | DFG grant 553406827（计算时间：TU Bergakademie Freiberg 数学与计算机学院集群） |
| 结构 | 1 引言 / 2 背景与范围 / 3 威胁模型 / 4 设计原则 / 5 架构与方法 / 6 小规模试验 / 7 大规模案例 / 8 相关工作 / 9 讨论与局限 / 10 结论 / 附录 A（每条数字的出处） |
| 主要对象 | Lean 4.35.0 新加的 `lake check` / `lake comparator` 之上的「放行闸」；被审的三份形式化：RH（commit 91b2735）、GRH 紧凑版与可读版（commit 72fead10） |
| 披露 | 软件用 Claude Code（Anthropic Claude）辅助写；论文文本用了 Claude、ChatGPT 6.2、Grok 4.7。原文：no verdict depends on the assistant |

## §2 逐条核验表

| # | 原文说法 | 核验 | 依据 |
| -: | :-- | :-- | :-- |
| 1 | 23 个测试例 = 20 攻击 + 3 合法候选 | ★ 严格 | §6.1；算据 B |
| 2 | 69 条预注册预测全部成立 | ★ 严格 | 23 行 × 3 基线 = 69 格，Table 3 逐格清点一致（算据 D：B2/B3 放行 9 个攻击，B3x 放行 8 个） |
| 3 | 关于决定函数证了 20 条定理 | ★ 严格 | Table 1 可数列出 20 个标识符（3 + 9 + 1 + 6 + 1 分组） |
| 4 | 279 变体 = 183 变异 + 96 对照；183 = 93 被 Lean 驳 + 56 证真 + 34 未定 | ★ 严格 | 算据 B |
| 5 | 定义等价性漏 57/96 = 59.4% | ★ 严格 | 算据 B（57/96 = 59.38%；bootstrap 区间未复算） |
| 6 | 70,418 模块 = 70,411 私有视图 + 7 导出视图 | ★ 严格 | 算据 B；与 §7.4 末一致 |
| 7 | 8 h 39 min = 29 + 43 + 64 + 112 + 271 分钟 | ★ 严格 | Figure 3 五块相加，算据 B |
| 8 | 59,238 个文件 vs Lake 报 59,233 个模块，差 5 | ★ 严格，作者自陈未分析 | §7.1 引语 |
| 9 | 14,328,682 行 / 951,469,402 字节 | ★ 严格 | 附录 A；折 66.4 字节/行（算据 C） |
| 10 | RH 开发的文件数约是 GRH 任一版的 75 倍 | ★ 严格 | 59,238 / 793 = 74.7；/ 802 = 73.9（算据 C） |
| 11 | GRH 紧凑版 76,000 行、可读版 300,000 行，约四分之一 | ★ 数值自洽，但取 README 约数 | 本库 2026-11-27 实测 112,854 与 477,151（见 §2.5.2） |
| 12 | 可读版 802 个文件 | ★ 严格 | 与本库 11-27 实测一致 |
| 13 | lean4lean 在可读版慢约五倍 | ★ 严格 | 10,339 s / 2,079 s = 4.97 |
| 14 | 私有视图 1.2 TiB 对导出视图 5.7 GiB，至少 200 倍内存 | ★ 严格 | 1.2 TiB / 5.7 GiB = 215 倍 |
| 15 | 墙钟 27 到 77 倍 | ★ 严格 | 4.6–12.1 h 对 568–605 s 得 27.4 与 76.7 |
| 16 | 三个导出内核 36 分钟到 4.5 小时 | ★ 严格 | con-ron 2,203 s = 37 min；nanoda 16,233 s = 4.51 h |
| 17 | 单侧蕴含覆盖 35 / 183 个变异 | ★ 严格 | 19.1%（算据 C） |
| 18 | 五例用编译代码的合法证明，comparator 三种模式都收，Gate 拒 | ★ 严格 | Table 3 的 r05 / r18 / r19 / r20 / r24 五格，算据 D 已清点 |
| 19 | 三内核（con-leche、con-ron、nanoda）接受整个 export（56.5 GB，1,379,174 个声明） | ★ 严格 | §7.2 / §7.4 一致 |
| 20 | 「预注册」的文件确实先于评测 | 未核 | 本库未取 `docs/preregistration/comparator-head-to-head.md` |
| 21 | Lean 4.35.0 于 2026-10-12 发布 | 未核 | 未访问 lean-lang.org 的发布页 |

## §2.5 不实与过时说法的清单

### 2.5.1 硬错

| 原文说法 | 实际情况 | 依据 |
| :-- | :-- | :-- |
| 无硬错条目 | 44 项算据全过（组 A–F） | `verify_out.txt` |

### 2.5.2 表述偏差

| 原文说法 | 偏在哪 | 依据 |
| :-- | :-- | :-- |
| 「compact edition, 793 files, about 76,000 lines」「readable one, 802 files, about 300,000 lines」 | 这两个行数是 README 的宣称口径，非实测。本库 11-27 实测为 112,854 与 477,151（高 48% 与 59%）。原文用了 about，形式上不算错，但读者容易把它当量 | 《读解_grh-lean与explainx_声称与已验证》§4.2 |
| 「the original release of 20 November, about 17 million lines ... without build or check times, memory figures or Lean version」 | 对 11-21 联合声明的这处描述未在本轮核对（只据本文转述） | 未取 [22] 的声明全文 |

### 2.5.3 已被推翻

| 原文说法 | 发稿时状态（2026-12-10） | 现况（至 2026-12-15） |
| :-- | :-- | :-- |
| 无此类别条目 | — | 论文 v1 发布 5 天，未见公开推翻记录 |

### 2.5.4 未确证

| 原文说法 | 查了哪里 | 为何未确证 |
| :-- | :-- | :-- |
| 预注册先于评测 | 本库未取仓库里的 pre-registration 文档 | 算据无法代核时间戳 |
| 20 条定理的源码 | 未取 `policy/QEDLeafPolicy/Theorems.lean` | 只从 Table 1 数出 20 个标识符 |
| 「we are not aware of an earlier report」 | 作者自述 | 文献优先权无法自证 |
| 六个模块的声明是否被五个目标定理用到 | 作者自己写「We have yet to check」 | 作者已承认未查 |
| 59,238 − 59,233 的差 5 | 作者自陈「not analyzed here」 | 未解释 |

> 本清单只说明上述语句与一手材料有出入或未经核实，不构成对相关说法真伪的判断。

## §3 三个要害

### 要害一：它把「定义层」切成三段，并把最难那段留在人手里

论文开篇就把防线分清：Lean 内核给定定义与公理检查证明，**不检查命题是否就是原意**；构造候选可能跑任意代码，所以恶意候选甚至能改掉「被检查的陈述」自己。

它把这件事分成三段处理：

| 段 | 做法 | 谁负责 |
| :-- | :-- | :-- |
| 结构化匹配 | 与受保护规格（受 digest 保护）逐字匹配，是放行的必要条件 | 机械 |
| 语义比较 | 只作 advisory（`Advisor` 的提示），不进入判决 | 工具，不算证据 |
| 对非形式意图的判定 | 单独一条 review 记录，与 Gate 判决分开 | 人 |

原文把这个界限写得不能再清：

> The Gate does not judge whether these state the Riemann Hypothesis; a reader must.

它还做了一次很精的「降阶」：拿 `rfl` 证 `RiemannZetaZerosOnLine = RiemannHypothesis`（对 Mathlib commit 56a00585，2026-11-29），把「这个定义是不是 Mathlib 的 RiemannHypothesis」变成机器可判；但紧接着说，Mathlib 的那个定义是否就是文献里的黎曼猜想，「is a judgment about Mathlib, which the Gate does not make」。

**这就是「定义层」的第二次工程化：** 能机械的那一格被机械了，不能的那一格被标出来，而不是假装它已被解决。

### 要害二：导入视图（private vs exported）——一个口径差决定了六个模块能否在 1.5 TB 节点上复检

这是论文里最有技术含量的一条发现，原文自己说「we are not aware of an earlier report of the underlying observation」。

- 模块系统下，Lean 编译一个文件时用的导入视图是**导出层**：未标 `@[expose]` 的定义在模块外不可见（只有类型）。
- `leanchecker` 的逐模块重放用的却是**私有层**：所有导入实体的 body 都可见。
- 同一批证明项、同一个内核：私有视图下 6 个模块（111–1,323 行、3–69 条定理）各自撞到 1.2 TiB 的每进程上限；导出视图下 568–605 s、每个分片 550 个模块，进程不超过 11 GiB。
- 结论被写得很克制：**限制来自复检器，而不是证明本身**（The limit is the re-checker's on module-system developments, not the proof's）。而且六个声明是否真的被五个目标定理用到，「We have yet to check」。

它还老老实实写了「why」未查（the cause is not yet identified），把下限写清（both lower bounds）。

### 要害三：证明的范围被前置声明——20 条定理只管决定函数

论文第一条贡献就写了：

> The theorems cover the decision function only; the code that gathers its evidence is trusted, not proved.

这等于把信任计算基（TCB）写出来：内核（固定版本）、lean4export、Gate 的 Python 代码与适配器、编译后的策略二进制、密码学实现、检查器进程、沙箱、OS、硬件。

它的三值判决（passed / failed / inconclusive）写得也硬：缺依赖、digest 不符、超时、OOM、崩溃、缺隔离、检查器分歧，一律不可能变成 passed；资源异常（内存、心跳、递归深度、中断）被单独归类，不当作拒绝。

**这一条是本篇对 v7 最直接的接口：** v7 §4.2 说「不得把无法判定当通过」——本文是把它做成了一个 Lean 函数，并证了 20 条关于它的定理。

### 3.4 它没说、但值得问的三件事

| # | 问题 | 依据（原文自陈或未提） |
| -: | :-- | :-- |
| 1 | profile 由谁批准？ | 原文只说「项目把要求记进 release profile」，未规定谁来写、经谁批——而 v7 §4.3 的规则是「阈值须前置、经人读账批准」 |
| 2 | 证据收集代码不是被证的（trusted, not proved），它改了谁核？ | 论文有 CI 与红队目录，但目录由作者自己写；§9 自陈「does not measure how the Gate fares against an independent adversary」 |
| 3 | 这些大跑有没有独立复现？ | §9：同一集群、证书未签名、「the runs have not been repeated independently」 |

## §4 算据

脚本 `verify_qedleaf.py`（纯标准库；输入同目录 `paper.txt`），输出 `verify_out.txt`：**PASS 44 / FAIL 0**。

| 组 | 内容 | 结果 |
| :-- | :-- | :-- |
| A | 文本画像（22 页、7 表、3 图、24 条参考文献） | 4 / 4 |
| B | 文内计数自洽（23、69、279、183、70,418、519、59,238−59,233 等 12 项） | 12 / 12 |
| C | 比值换算（66.4 B/行、75 倍、25.3%、4.97×、215×、27–77× 等 8 项） | 8 / 8 |
| D | Table 3 逐格清点（23 行 × 3 基线） | 8 / 8 |
| E | 关键原句（空白归一后查找 10 条） | 10 / 10 |
| F | 跨材料对照（本库 11-27 实测 112,854 / 477,151；802 文件） | 4 / 4 |

## §5 与「定义层一条链」和 v7 的接口

12-13 那份《定义层一条链》说：检查强度沿链递减，吞吐沿链递增；缺口不是一格，是一格逐环变空。这篇文章恰好站在那条链的「环 3 到环 4」之间，把能工程的都工程了。它和 v7 逐条对得上：

| v7 的条款 | QED_LEAF 里的对应件 |
| :-- | :-- |
| §2.2 定义层：检查者缺席 | 三段切分（结构匹配是必要条件、语义比较只是 advisory、非形式意图单独一条 review） |
| §4.4 I1：接口唯一写入位置 | 受保护规格 SHA-256 digest；在跑候选代码**之前**先 export |
| §4.4 I2：不得两处同名账本 | 快照候选时排除 candidate-supplied pins（lean-toolchain、lake-manifest.json、lakefile.*），并排除与受保护模块同名的文件；r13 曾「静默忽略同名文件」，现在改为 refused |
| §4.4 I3：绕过由检查拒绝 | 12 步 Gate 流水线；r14 一例：候选里的 `#eval` 可覆盖 Challenge.olean，所以规格先于候选构建 export |
| §5.6 缺一个闭环 | 审计一改就重跑红队目录——r20 因此在 11-28 一次审计重写后静默通过时被抓回 |
| §4.2 三层一致性（不能把无法判定当通过） | 三值判决；资源异常永不映射为 accepted |
| §4.3 指标 | 20 定理给出 passed 的全部必要条件（passed_iff） |

一句提醒：它做的是**接口层**，不是定义层。它的自我保护做得很足（受保护规格 + digest + 不可被候选篡改的 pins），但它自己反复说：**「这些命题说的是不是那件事」不是它能回答的。**

## §6 边界与我未核的

- 我只读了论文文本（pdftotext -layout 抽取），未看图 1–3 的渲染；未取 QED_LEAF 仓库（commit 18af10a），未跑 Lean，未验 20 条定理源码，未核 24 条参考文献的 DOI。
- 论文自陈的未做：held-out confirmatory study（200 条独立陈述）未跑；大规模运行同一集群、证书未签名、未经独立复现；private view 的内存机理未查明；六个声明是否被用到未查。
- 口径提醒：GRH 两版的行数取 README 的约数（76,000 / 300,000），与本库实测（112,854 / 477,151）差 48% 与 59%。
- 另：本文的时间线（11-25 main 搬到约 300,000 行的 condensed 版）与本库记录一致；commit 91b2735 是本库此前未见的第三个形态（14.3M 行 / 59,238 文件），原版 17,374,215 行、重写版 479,000 行之外的一个中间版本。

## §7 一句话

**它没有替我们回答「这些定义说的是不是黎曼猜想」——它把这句话钉在一个显眼的位置：Gate 不判，读者判。除此之外，它把一台放行闸的每一条都做成了可证或可查的。**
