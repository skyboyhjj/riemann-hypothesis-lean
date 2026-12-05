# 读解：《Riemann con leche》——一个形式验证检查器是怎么长出来的

> 对象：Joachim Breitner 博客，2026-12-03，栏目 English / Lean
> 原文：<https://www.joachim-breitner.de/blog/820-Riemann_con_leche>（英文，约 29,000 字符，4 个代码块）
> 读解日期：2026-12-04
> 配套算据：`附录_Riemann_con_leche_算据脚本.md`

---

## §0 定性：第一人称的技术过程记录

不是论文（无摘要、无引用体例），不是科普（技术细节密度极高：`main_json_model` 的完整陈述、certification tax、rule inversion），也不是营销稿。它是**项目作者对「这东西是怎么被造出来的」的第一手回顾**，带仓库链接、带提交记录、带自己的失败。

读法因此不是「核结论对不对」，而是三件事：核技术陈述（能不能在源码里对上）、核可算数字（日期、规模、吞吐）、核它与 RH 事件的时序关系。

**一句话结论**：技术叙述经得起核——我抓了 `ConLeche/MainTheorem.lean` 原文，博客里引的定理逐字一致，且该文件头部写明「证明只用 `propext`、`Classical.choice`、`Quot.sound`」；日期「Friday, Nov 20th」正确；「17 million lines」与实测 17,374,215 行相差 2.2%。它的价值不在结论，而在两样东西：一个概念（认证税）和一段过程（三次放弃、两次转向）。唯一要提醒的是「con-leche 那次最快」属特定并行运行的口径，Lean Kernel Arena 上更快的是 con-ron。

---

## §1 骨架：一条从产房到黎曼猜想的线

| 段 | 讲什么 | 关键节点 |
| :-- | :-- | :-- |
| Parental "leave" | 为什么要做这件事 | 7 月起休假；2026 年 Lean 内核连爆 bug，AI 又变强，两个担忧叠加 |
| We need proofs! | 为什么必须是「验证过的检查器」 | Lean Kernel Arena 已有 36 个检查器，但没有一个自带正确性证明 |
| Not verified, but verifying | 第一次尝试：验证式检查器 | 7-30 向 Claude 描述方案：fork nanoda（Rust）＋ 集合论 LCF 内核算 |
| Inductives, be gone! | 副产品救了整件事 | 8-17 发布 lean-inductive-models，把归纳类型「消掉」 |
| Verified, one way or another | 第二次尝试：setlec → con-leche | 8-19 开工；8-25—9-1 试无注解方案失败；9 月初 mathlib 全通过 |
| 一个插曲 | FLT 抢在两天前发布 | 9-10 凌晨 3:30，con-leche 并行版查完 FLT：1,044,222 declarations |
| More drinks, por favor | 三个实现互证 | con-ron（Rust）、con-agua（X86 汇编），各带与原算法的关系证明 |
| Simpler main theorems / Modular checking | 10 月去注解、11 月做模块化 | 主定理从「关于 checkDecls」升级为「关于 Driver.runArgs」 |
| A second comparator | 把 comparator 的第 3 步形式化 | `con-leche --compare`，主定理的结论里根本不出现 solution |
| Riemann drops | 正题 | 11-20 当天；17M 行；Sutherland 先报 nanoda 与 con-leche 通过；Teżewski 64 线程 4 分钟内查完 |

这条线的张力在第三、四段：第一次方案（在 Rust 里逐步构造集合论证明）因为「认证税」太重而放弃，转而先做掉归纳类型这个拦路虎，才让「真正验证过的检查器」变得可行。

---

## §2 逐条核验表

| # | 博客说法 | 核验 | 依据 |
| -: | :-- | :-- | :-- |
| 1 | Alpöge 的 RH 证明 11 月发布，社区用 con-leche 检查 | ★ 成立 | 发布日期见下第 6 条；Sutherland 验证页与 Lean 社区声明可对 |
| 2 | con-leche 是「我刚做出来的」形式验证检查器 | ★ 基本成立（措辞偏轻） | 7-30 起意、9 月公开、11-20 用于 RH；「刚」是修辞 |
| 3 | 2026 年 Lean 内核连爆 bug，且 AI 更擅长找 bug | ★ 成立（作者亲历） | 文中给出具体时间与厂商反应；属第一人称叙述 |
| 4 | Lean Kernel Arena 当时有 36 个检查器 | 时效偏差 | 本次查看为 35 个（con-leche、con-ron、nanoda、lean4lean、ind-models 均在列） |
| 5 | 7-30 向 Claude 描述方案：fork nanoda ＋ 集合论 LCF | ★ 成立 | 仓库有 `INITIAL-PROMPT.md`，博客直接给了该文件的链接 |
| 6 | RH 证明于「Friday, Nov 20th」发布，次日发新闻稿 | ★ 成立 | 2026-11-20 确为星期五，11-21 为星期六 |
| 7 | RH 证明约 17 million lines | ★ 成立 | 实测 17,374,215 行（偏离 2.2%，属四舍五入） |
| 8 | con-leche 在 64 线程上「under four minutes」查完全部证明 | 未能独立复核 | 需同一工具链与硬件；属作者/第三方自述 |
| 9 | 那次检查中 con-leche「even the fastest」 | 口径偏差 | 仅指那次 RH 运行；Arena 的 mathlib 基准上 con-ron 9.55 min 快于 con-leche 17.0 min |
| 10 | FLT 在 con-leche 公开前两天发布 | 未核 | 需核 Anthropic FLT 证明的发布日期 |
| 11 | con-leche 查 FLT：1,044,222 declarations，wall 2h22m，task 11h38m，RSS 59.2 GB | 自洽（内部） | 三数互算得并行度 4.92 倍、59.4 KB/declaration |
| 12 | mathlib 里程碑：695,202 declarations | 自洽（内部） | 文中引用的是自己运行输出 |
| 13 | `main_json_model` 定理陈述 | ★ 逐字一致 | `ConLeche/MainTheorem.lean`（master）原文与博客所引四行完全相同 |
| 14 | con-leche 的证明只用三条标准公理 | ★ 成立 | 该文件头部原文：「The proofs use the axioms propext, Classical.choice and Quot.sound and no other」 |
| 15 | 「每个被接受的输入都有模型」是主定理的形状 | ★ 成立 | 仓库同文件：`∃ model, IsModel V model (· ∈ constantsOf r.decls.toList)` |
| 16 | `--compare` 的主定理结论里不出现 solution | ★ 成立 | 原文 `main_compare_json_model`：solution 只出现在假设 `h` 中 |
| 17 | comparator 由 Henrik Böving 开发，现作为 `lake comparator` 随 Lean 发布 | ★ 成立 | 链接指向 `leanprover/comparator`；工具名与作者可对 |
| 18 | comparator 三步：沙盒编译导出、多检查器外部复核、与可信陈述比对 | ★ 成立（技术描述） | 与 comparator 的设计一致；第三步正是 con-leche 要形式化的那步 |
| 19 | leanchecker 未并行化，导致 `lake comparator --paranoid` 数日未「官方完成」 | 未核（技术细节可信） | leanchecker 的并行能力未在本次取证；与第 8 条的对比逻辑自洽 |
| 20 | 社区对这项工作的负面反应源于「AI 参与」，而非工具本身 | 属自述（作者的主观判断） | 文中已注明是自己「接触对方后」的理解 |
| 21 | 本篇博客由人工撰写，AI 只协助事实核查、改错字、加链接 | 属自述 | 文末原句；无外部可核，但与此前「AI 参与」的公开讨论一致 |

---

## §2.5 不实与过时说法的清单

### 一、硬错（发稿时就不成立）

| 原文说法 | 实际情况 | 依据 |
| :-- | :-- | :-- |
| （本类为空） | 逐条核过 21 项，未发现「发稿即错」的陈述；引用的定理、日期、规模三处均可一手核对 | 见 §2 第 6、7、13 条 |

### 二、表述偏差（数字对但性质偏）

| 原文说法 | 偏在哪 | 依据 |
| :-- | :-- | :-- |
| 「it was even the fastest」 | 只在「那次 RH 检查、64 线程、模块化直读 olean」这个条件下成立；Arena 的单次 mathlib 基准里 con-ron 更快（9.55 对 17.0 分钟），con-leche 居中 | arena.lean-lang.org 当前 round |
| 「Lean Kernel Arena, currently with 36 checkers」 | 写作时的数；本次查看为 35 个 | 同上（属时效，不算错） |
| 「a formally verified checker ... that I had just created」 | 「created」把 AI 协助的份量压得较低；作者自己在后文承认「I may have enlivened that reaction by humbly understating my own contributions relative to Claude's」 | 文内第 56 段自述 |

### 三、已被推翻（发稿时准确，后被新事实推翻）

| 原文说法 | 时点 | 依据 |
| :-- | :-- | :-- |
| （本类为空） | — | 博客发于 12-03，距其叙述的事件最远不过两周，且无后续反转可查 |

> 本类为空不是遗漏：这篇的时间跨度太短，尚无「当时准确、现已被推翻」的空间。

### 四、未确证（查不到出处）

| 原文说法 | 查了哪里 | 为何查不到 |
| :-- | :-- | :-- |
| con-leche 在 64 线程上「under four minutes」查完 RH | 博客原文、Arena 数据 | 需复跑同工具链与硬件；Arena 的数字是 mathlib 单次基准，不是 RH |
| FLT 证明「早两天」发布 | 博客、Anthropic 公开信息 | 未定位到 FLT 的确切发布日期 |
| leanchecker「isn't parallelized」 | Lean 仓库文档 | 本次未取到官方说明，仅据作者陈述 |
| 社区负面反应的动机归于「AI 参与」 | 博客自述 | 属作者与对方沟通后的理解，无法外部取证 |

> 本清单只说明这些话未见可核出处，不构成对其所述事件真伪的判断。

---

## §3 三个要害

### 一、定理的形状，就是它的边界

博客里给的 `main_json_model` 值得逐字读：

```
theorem main_json_model (V : Type w) [SetTheory V] {file : String} {fs : FS} {b : ByteArray}
    (h : ModelIO.CanGive (Driver.runArgs ["--", file]) fs 0) (hb : fs.file file = some b) :
    ∃ r, parseChunks [b] = .ok r ∧ ∃ model, IsModel V model (· ∈ constantsOf r.decls.toList)
```

它说的是：**只要二进制在某个文件上以 0 退出，那么这个文件里的每条声明，在任意集合论里都有一个模型**；推论是「不可能接受一个 `False` 的证明」（`main_no_False`）。

这条定理强到什么程度、弱在哪，写在它的形状里：

- 强：它不依赖 Lean 的类型论元理论，只依赖集合论；连「Lean 的依赖类型论本身有没有问题」这个担忧也一并绕过了；
- 弱：它说的是「存在模型」，不是「这个模型就是你想谈的那个数学对象」。它管不到「命题 P 是不是你真正想证的东西」，也管不到「P 里的定义是否名副其实」。

这正是我在此前几轮 RH 核验里反复画的那条线：**信任链条的第三层（内核）被 con-leche 从「信任」变成了「证明」，第四层（定义）一步没动。** 站点上 `anyGeometry := fun _ _ _ => True` 那一类问题，con-leche 一个字都不会说——不是它失职，是它的定理根本没提这件事。

（本读解的推论：把 con-leche 的定理陈述复印一份放在任何「AI 证明了 X」的报道旁边，比任何辟谣都有效——因为它精确地告诉你，被证明的到底是哪个命题。）

### 二、认证税：形式验证的真实成本，是一次次放弃

博客最诚实的地方，是把「认证税」（certification tax）这个词造出来，然后用三段失败给它作注：

1. **7-30 的方案**：fork nanoda，在 Rust 里每做一步就构造一份集合论证明。死于两件事——传递语句的开销，和「rule inversion」的缺失：知道 `[(fun x => b) a]` 属于某个集合，推不出 `[(fun x => b)]` 是函数、`[a]` 在其定义域里，因为这里没有一个可靠类型系统可依。补救办法是「先推断类型再归约」，这正是他说的税。
2. **8-17 的转向**：既然归纳类型是主要障碍，就把它消掉——`lean-inductive-models` 把所有归纳声明化为五种基本类型上的构造，并附带归约规则、eta 规则、投影规则的等式证明。
3. **8-19 到 10 月的第三轮**：setlec → con-leche；中间 8-25—9-1 又试过「不要注解」的路线并失败，10 月才以「纯语法导向 + 定理减弱一档」的方式成功，把税压到只剩 lambda 的 defeq 一致性检查。

一个「验证过的检查器」在论文里是一页定理，在工程里是三次推翻重来。这段过程比结论更有信息量。

### 三、「最快」是口径，不是排行

博客说 RH 那次 con-leche「even the fastest」。这话没错，但条件很具体：那天用的是**模块化检查 + 直读 `.olean` + 64 线程**，而且是刚做完、只在 feature 分支上的版本。

同一套工具在 Lean Kernel Arena 的 mathlib 单次基准上是另一回事（当前 round，虚拟 CPU 时间）：

| checker | CPU 分钟 | 内存 | 相对 con-leche |
| :-- | --: | --: | --: |
| con-ron | 9.55 | 4.1 GB | 1.78 倍更快 |
| nanoda | 16.0 | 5.9 GB | 1.06 倍更快 |
| con-leche | 17.0 | 4.9 GB | 1.00 |
| ind-models | 36.0 | 6.0 GB | 0.47 倍 |
| lean4lean | 40.3 | 9.9 GB | 0.42 倍 |

Arena 的口径是「按指令数折算的虚拟时间，不反映并行能力」——这恰好解释了为什么「4 分钟」与「17 分钟」都不假：一个说的是并行加模块化的墙钟，一个说的是单次基准的 CPU 时间。

（顺带一个可核的细节：`lean4lean` 在 Arena 的「应接受」组里有 7 个被标为拒收，即它拒了 7 个有效证明——这与博客里「Mario 的元理论还没做完」的说法一致。）

---

## §4 算据摘要

| 组 | 算什么 | 结果 |
| :-- | :-- | :-- |
| A | 「Friday, Nov 20th」 | 2026-11-20 是星期五，11-21 是星期六 ✓ |
| B | FLT 吞吐 | 1,044,222 decl / 142 min = 7,354 decl/min；并行度 4.92 倍；59.4 KB/decl |
| C | RH 规模 | 与实测对齐：175,187 模块 / 17,374,215 行 / 1,030,531,854 字节；99.2 行/模块 |
| D | RH 检查速度 | 64 线程 4 分钟 → 730 模块/秒、72,393 行/秒、单线程当量 1,131 行/秒 |
| E | 口径提醒 | FLT 的分母是「声明」，RH 的分母是「模块/行」，不能相除 |
| F | Arena 同台 | con-ron 9.55 min 最快；con-leche 17.0 min 居中；lean4lean 40.3 min 且拒了 7 个有效证明 |

---

## §5 作为「文本」的问题

1. **技术门槛高，但作者预先豁免了**：「I'm sprinkling a bit of technical detail … feel free to skip that」。这句话让读者不会误以为自己漏读了什么。
2. **几乎不设引用**：全文靠仓库链接与提交号支撑，不给参考文献列表。对技术博客来说是常态，但对想复核的人来说，`INITIAL-PROMPT.md` 与 `MainTheorem.lean` 这两个链接是全文最关键的两处，作者都给了。
3. **自述与事实混写**：第 56 段「社区反应源于 AI 参与」是作者的解读，第 114 段「本文手写」是自述——两处都没有外部证据，读者需要自带分辨。
4. **命名梗未解释**：con-leche（加奶）、con-ron（朗姆）、con-agua（水）是一个酒水系列，文中没有明说；不影响理解，但少了点趣味。

---

## §6 公平起见：哪些值得留下

1. **「认证税」这个词**。它把形式验证的成本说成一件可以计价的事，而不是「难不难」。
2. **三次放弃的过程**。论文只会写最后那条路，博客写了被丢掉的两条，并说明为什么丢——这是后人少走弯路的唯一来源。
3. **主定理升级的意义**：从「关于 `checkDecls`」到「关于 `Driver.runArgs`」，即从「检查函数是对的」到「整个二进制（含读文件、解析命令行）是对的」。这一步把验证的覆盖面从核心扩到程序边界。
4. **「每个模块有模型，且互相看见的名字一致」**——模块化检查的主定理没有写成「存在一个全局模型」，因为 Lean 的模块系统允许同一名字在不相交区域有不同含义。这个细节说明作者是真的把系统想透了。
5. **文末的自我披露**：「本文手写，AI 只帮忙核事实、改错字、加链接」。在一个讨论 AI 参与的帖子里，这句话是必要的。
6. **作者对自身表述的反省**：承认自己「谦逊地低估了自己的贡献」，可能加剧了社区的敌意。这种反省在技术圈不多见。

---

## §7 可靠性总表

| 部分 | 可靠性 | 理由 |
| :-- | :-- | :-- |
| 主定理陈述、公理依赖 | 严格 | 仓库源码逐字核对 |
| 日期与星期 | 严格 | 可算 |
| RH 证明规模 | 严格 | 与独立点算一致（差 2.2%） |
| FLT / mathlib 的声明数与耗时 | 自洽（内部） | 三个数字互算一致，但无法复跑 |
| RH 那次「4 分钟」「最快」 | 半严格 | 属特定运行，缺对照数据；Arena 有另一套口径 |
| Arena 的 35 个 checker 与分数 | 严格（当前快照） | 页面可查，随 round 变动 |
| 社区反应动机、AI 参与程度 | 属自述 | 作者主观判断，已自我标注 |
| 「本文手写」 | 属自述 | 无外部可核 |

---

## §8 读者手册

- **想知道 con-leche 到底证了什么**：只看 §3 第一条那五行定理，加一句「它证的是『有模型』，不是『命题是你要的那个』」。
- **想理解为什么形式验证这么难**：读「Not verified, but verifying」那两段，抓住「rule inversion」这个词——所有麻烦都从它来。
- **想引用它的数字**：17M 行、1,044,222 declarations、2h22m、59.2 GB、64 线程 4 分钟都可以引，但要带上口径（哪一次运行、什么并行度）。
- **三句话**：con-leche 把内核从「信任」变成了「证明」（真）；它管不到定义层（真）；「最快」只在特定口径下成立（半真半口径）。

---

## 附：本读解的边界

- 未复跑 con-leche（需 Lean 工具链与数十 GB 的 `.olean` 树），因此「4 分钟」「最快」两处只能核到口径，核不到事实。
- Arena 的数字取自本次快照（35 个 checker、当前 round），会随测试与版本变动；文中「36 个」是作者写作时的数。
- 「FLT 早两天」「leanchecker 未并行化」两处未取到一手证据，已在 §2.5 标为未确证。
