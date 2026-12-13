# Tau Ceti 与它的 ShortGRH 路线 · 调研报告

> 调研对象：TauCetiProject/TauCeti（主库）与 TauCetiProject/TauCetiRoadmap（路线图库）的 ShortGRH 路线
> 数据截至：2026-12-13（GitHub API + raw，回原始仓库实测）
> 项目归属：RH/VERIFY 第三方复核
> 经第三方复核（读解_TauCeti调研报告_数字复现_包_20261213），已修正：状态枚举 complete→done、依赖图降 ◐半严格、733/29/25 口径注、待证数标注规模指标、[~] held 计数

**一句话结论**：这是「AI 写数学」的正式基建，不是一个具体的证明。ShortGRH 是对那份 RH 证明的「重做」而非「清理」——论证被拆成数千个可机读目标，当前 **0 个完成**，但论证的「地基」正被逐条、逐层填实。

| 指标 | 值（12-13 实测） |
| :-- | --: |
| 已完成目标 `[x]` | **0**（恒为 0） |
| 待证目标 `[ ]` | **3,923** |
| 数学领域（area） | **133** |
| PROGRESS 进度段 | **22** |

---

## §1 TauCeti 项目介绍

Tau Ceti 是一个**「欢迎 AI」的 Lean 数学库**，位于 Mathlib 下游。自我定位一句话：*“AI handle the implementation and review, humans write the roadmaps and review rubrics.”* [1]

它由 **Lean FRO 与 Mathlib Initiative** 孵化，不是某个具体定理的证明，而是一套「AI 写数学」的正式基础设施。规矩只有一条：**代码全部由 AI 写，路线图与评审标准由人写，AI 之间进行对抗式互审**。

### 1.1 分工与规矩

- **路线图归人**：路线图以 Markdown + 少量 Lean 形式存在 TauCetiRoadmap 仓库，变更必须走人工评审的 PR。
- **代码归 AI、审查也归 AI**：实现 PR 的评审由 AI 驱动，按一份固定、开源、由人维护的 rubric 执行。
- **对抗式互审**：结论分三档 `block` / `changes requested` / `approval`。
- **可复现的审查**：外部人可用 `tauceti-review <PR>`，拿自己的订阅、在 clean room 里跑同一个引擎与 rubric。

### 1.2 规模（两次实测对比）

| 项 | 2026-11-29 实测 | 2026-12-13 实测 |
| :-- | :-- | :-- |
| 主库 | github.com/TauCetiProject/TauCeti | 同左 |
| star / fork | 345 / 219 | **393 / 311** |
| open issues | 1,962 | **1,547** |
| 体积 | ≈ 0.89 GB | **≈ 1.28 GB** |
| 创建 / 最后 push | 2026-06-02 / 11-29 | — / **12-13** |
| 许可 | Apache-2.0 | 同左 |
| 路线图库 | github.com/TauCetiProject/TauCetiRoadmap | 同左 |
| star / fork | — | **67 / 121** |
| open issues | — | **488** |

路线图库下有 **733 个 roadmap 目录**（含 `Completed/` 归档 33 项，附 `CloseoutAudit-20261030` 结项审计）。

> 口径注：733 = TauCetiRoadmap 全库 roadmap 目录总数；ShortGRH 的主题目录为 29 个（§5.1 的「29 份 roadmap 正文」即指此）；`STATUS.md` 中已生成 `tauceti-coverage` 快照的 roadmap 为 25 个。三者口径不同，勿混。

---

## §2 ShortGRH：一条「重做」路线

ShortGRH 全名「广义黎曼假设（GRH）的较短路线」，对应那份 RH 证明的**「重做」（redo），不是「清理」（cleanup）**。

### 2.1 一句「不许抄」，把两条路线分开了

伞状配置 `umbrellas/GRH.toml` 的 `description` 写了全项目最要紧的约束 [6]：

> “Follow the roadmaps; results may be generalised and proved by other routes, and **the formal Lean proof is not to be copied**. Only where a roadmap of that family is demonstrably wrong or misses a step, and the formal proof shows what is right, correct it in a form consistent with the formal proof and say so in the pull request.”

两条并行工程：

| 路线 | 仓库 | 做什么 | 与原 Lean 证明的关系 |
| :-- | :-- | :-- | :-- |
| **清理** | leanprover-community/riemann-hypothesis | 改写法、拆 lemma、补 docstring，不改论证 | 直接用，逐行改 |
| **重做** | TauCetiProject/TauCeti（ShortGRH） | 按人类写的新 roadmap，从数学重做 | **禁止抄** |

ShortGRH 的价值不在「复现代码」，而在**把论证重新组织到数学的坐标系里**——把「理解」变成一张可机读的待证清单。

### 2.2 目标清单：3,923 个待证目标，0 个完成

粒度细到「每条 = 一个可证目标 + 它依赖谁」，文件 `umbrellas/GRH-targets.md`，示例 [3]：

```
- [ ] `AInfCohomology.AI.1.3` — §AI.1.3 Multiplicativity
      (needs: AInfCohomology.AI.1.1, AInfCohomology.AI.1.2, …)
```

截至 2026-12-13 实测：**3,923 个待证 `[ ]`、0 个完成 `[x]`、4 条 `[~]` held（等待 README 明确依赖）、133 个 area**。四个状态文件各司其职：`README.md`（人写的总纲）、`STATUS.md`（机器生成快照，带 `to_sha` 与时间戳）、`PROGRESS.md`（只增不改的落地记录）、`Suggested.lean`（建议的 Lean 骨架）。

---

## §3 依赖图：3,799 个目标的骨架

GRH-targets.md 是一张**机器生成的证明依赖图**。2026-12-01 的测绘（基于当时 3,799 目标版本）[3]：

| 量 | 值 |
| :-- | --: |
| needs 依赖边 | **17,429** |
| 叶子（needs: none） | **647** |
| 根（不被任何目标引用） | **28** |
| 最长依赖链（边数） | **109** |
| 悬空引用 | **0** |
| 跨 area 依赖占比 | **46%** |

- **悬空引用 = 0**：图自洽闭合。
- **647 叶子 → 28 根**：基础命题汇聚到少数终端结论，符合「倒过来的树」形态。
- **跨 area 占 46%**：131 个 area 不是孤立清单，而是一张交织的网。
- **80 条破环边**：生成器删 80 条边打破循环，最长链 109 是 DAG 语义上限。

关键路径从「概形层的直接像」一路走完 perfectoid / 钻石 / 晶体上同调 / theta 提升 / 行列式链，抵达 `OneSidedPrimeSumBounds.6.4`——GRH.toml 写的终端定理「Dirichlet L-函数的黎曼假设」。

> 注：测绘基于 12-01 的 3,799 目标版本，且为行内 `needs:` 朴素解析（未按文件头要求的层级展开），是下界；清单现已变 3,923，依赖图未重新测绘。

---

## §4 进度追踪（2026-11-30 → 12-13）

两周复核把「完成数」与「推进节奏」分开看：**完成数恒为 0**，但清单反复伸缩、PROGRESS 段加速累积。

### 4.1 完整轨迹

| 日期 | 完成 `[x]` | 待证 `[ ]` | area | PROGRESS 段 |
| :-- | --: | --: | --: | --: |
| 11-30 | **0** | 3,799 | 131 | 2 |
| 12-02 | **0** | 2,705 | 102 | — |
| 12-04 | **0** | 3,008 | 114 | — |
| 12-05 | **0** | 3,008 | 114 | 5 |
| 12-06 | **0** | 3,008 | 114 | 5 |
| 12-07 | **0** | 3,031 | 116 | 7 |
| 12-08 | **0** | 3,033 | 116 | 11 |
| 12-09 | **0** | 3,546 | 126 | 12 |
| 12-10 | **0** | 3,562 | 126 | 14 |
| 12-11 | **0** | 3,537 | 126 | 18 |
| 12-12 | **0** | 3,775 | 128 | 20 |
| 12-13 | **0** | 3,923 | 133 | 22 |

清单在「外扩—收缩—外扩」间反复，12-13 已越过 11-30 的初始基准（3,799 / 131）。PROGRESS 段从 12-05 的 5 段加速到 12-13 的 22 段。

**注意**：清单未收敛，「待证数」只作规模指标、不作进度指标——它回落不代表目标被证明（如 11-30→12-02 的 −1,094 是清单被重切，非完成 1,094 项）。

### 4.2 关键里程碑

| 日期 | 里程碑 | 位置 | 性质 |
| :-- | :-- | :-- | :-- |
| 12-08 | **单边路线「终点」接通**——条件于主不等式（#49675），证出 prime remainder 单边界 → L-函数右半平面无零点 → Dirichlet GRH | §6.2–6.4(a) | 推理链闭合，**主不等式 §6.1 未证** |
| 12-10 | 循环 Hasse 范数定理 | Idelic §2.3(b) | 类域论 |
| 12-11 | Chowla–Selberg 公式 class-mean 形式 + 共轭 CM lattice `C^σ` 完成 | CM §5.4 / §5.2 | 解析数论 |
| 12-12 | 酉群 theta lift 收敛、其伴随是 descent（Weil 表示 §6.4 完成） | Weil-rep §6.4 | 自守形式 |
| 12-13 | CM lattice 形式群定义在整数上 + U(1) base change | CM §3.2(c) / Idelic §7.3 | 几何 / 基变换 |

> 贯穿两周的固定句：几乎所有 PROGRESS 段结尾都写 **“None of it proves the main inequality.”**——各支线在推进，但核心的「主不等式」仍压在 **Theorems A–C** 之上。

---

## §5 当前状态判定

- **硬指标未动**：完成数 `[x]` 恒为 0；`STATUS.md` 里 `"state":"done"` 仅 1 个（`SiegelWeilAndRallisFormulasOnUnitaryGroups` 的 Layer 2，是层级完成、非目标完成）。按「完成数 > 0 才算推进」，尚无目标被标记完成。
- **「地基在推」≠「完成数动」**：两周新增大量基础定理，但都是原料，尚未闭合到终端结论。
- **清单仍在外扩**：3,799 → 2,705 → 3,923，仍在生成/校准，未收敛。
- **最值得记的一点**：12-08 单边路线「终点推论链」已接好，只差「主不等式」一环——GRH 的证明逻辑已形式化到「条件于主不等式」的程度。

### 5.1 可靠性分级

| 层 | 判断 | 说明 |
| :-- | :-- | :-- |
| 规模数字（待证/完成/area/段数） | ★ 严格 | 逐日回原始仓库实测，可复现 |
| 依赖图规模（节点/边/叶子/根/最长链） | ◐ 半严格 | 行内 needs 朴素解析（未层级展开），下界；脚本未随文公开 |
| 关键路径的「论证骨架」解读 | ◐ 半严格 | 路径是算法结果，「必经之路」是判断 |
| 29 份 roadmap 正文的数学正确性 | ○ 未确证 | 本报告只核进度与结构 |
| 「主不等式是否近期落地」 | ✗ 无依据 | Theorems A–C 无形式化进度迹象 |

---

## §6 结论与展望

Tau Ceti 的 ShortGRH 路线目前可概括为一句：**「AI 写数学」的基建已就位，论证被拆成数千个可机读目标，但还没有一个被标记为完成。**

它真正的独到之处，是把「理解一份证明」工程化为「填一张数千项的待证清单」——填不出来的地方，就是没理解的地方。GRH.toml 里「the formal Lean proof is not to be copied」是罕见的自我设限：主动放弃最省事的「抄一份能跑的代码」，选择从数学重做一遍。

接下来观察重点：

1. **完成数何时首次 > 0**——触发归档的硬阈值；
2. **主不等式（§6.1 / Theorems A–C）是否有落地迹象**——整条路线的咽喉；
3. **目标清单是否从「外扩」转入「收敛」**——进入稳定期的信号。

---

## Sources

1. TauCetiProject/TauCeti — 主库：<https://github.com/TauCetiProject/TauCeti>
2. TauCetiProject/TauCetiRoadmap — 路线图库：<https://github.com/TauCetiProject/TauCetiRoadmap>
3. umbrellas/GRH-targets.md — 目标清单：<https://raw.githubusercontent.com/TauCetiProject/TauCetiRoadmap/main/umbrellas/GRH-targets.md>
4. TauCetiRoadmap/ShortGRH/PROGRESS.md — 进度落地记录：<https://raw.githubusercontent.com/TauCetiProject/TauCetiRoadmap/main/TauCetiRoadmap/ShortGRH/PROGRESS.md>
5. TauCetiRoadmap/ShortGRH/STATUS.md — 覆盖率快照：<https://raw.githubusercontent.com/TauCetiProject/TauCetiRoadmap/main/TauCetiRoadmap/ShortGRH/STATUS.md>
6. umbrellas/GRH.toml — 伞状配置（「not to be copied」出处）：<https://raw.githubusercontent.com/TauCetiProject/TauCetiRoadmap/main/umbrellas/GRH.toml>
7. Tau Ceti 官方站点：<https://taucetiproject.org/>

---

*抓取时间：2026-12-13（GitHub API + raw，北京时间）。本报告的跟踪数据由 RH/VERIFY 项目逐日实测累积，所有数字回原始仓库实测，不抄二手。归档触发收紧在「首次 `[x] > 0`」，在此之前仅记录、不归档。*
