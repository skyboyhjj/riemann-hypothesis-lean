# 读解：GRH-targets.md 依赖图测绘

> 对象：`TauCetiProject/TauCetiRoadmap` 的 `umbrellas/GRH-targets.md`
> 抓取：2026-12-01 11:03（raw，main HEAD `b8a32447feb77683ef2b15b1c6f5c53c7035b6ff`）
> 读解日期：2026-12-01
> 算据脚本：`04-scripts/verify_tauceti_targets_graph.py`（纯标准库，输入 `GRH-targets.md`，缺即报错）
>
> 本文是对 ShortGRH 路线「3,799 个待证目标」的**依赖图测绘**，与 [读解_TauCeti与ShortGRH路线.md](读解_TauCeti与ShortGRH路线.md)（本体读解）互补：那份回答「它是什么、进度如何」，这份回答「它的论证被拆成了怎样一张网」。

---

## §0 一句话结论

**GRH-targets.md 不是一份清单，是一张 3,799 节点、17,429 条依赖边、最长 109 层的机器生成的证明依赖图。** 它把「重做 GRH」这件事，从根到顶拆成一条可机读的链：647 个「叶子」（只依赖 Mathlib 的基础命题）汇聚到仅 **28 个「根」**（不被任何目标依赖的终端结论），其中一条关键路径从「概形层的直接像」一路走完 perfectoid / 钻石 / 晶体上同调 / theta 提升 / 行列式链，最后抵达 `OneSidedPrimeSumBounds.6.4`——即 `GRH.toml` 写的终端定理「the Riemann hypothesis for Dirichlet L-functions」。

**这张图 46% 的依赖边是跨 area 的**——131 个 area 不是互不相干的清单，而是一张紧密交织的网。这是「重做」路线比「清理」路线多出来的东西：前者有显式的命题级依赖图，后者只有模块级 import 图。

---

## §1 规模（硬数字，全部可回原文复算）

| 量 | 值 |
| :-- | --: |
| 目标条目 | **3,799**（`[x]` 完成 0，`[ ]` 待证 3,799） |
| area（`##` 分节） | 131 |
| slug 前缀去重 | 181（> 131，差为 `ReductiveGroupsPartII` 等 Part 子前缀） |
| needs 依赖边 | **17,429** |
| 叶子（`needs: none`） | **647** |
| 根（不被任何 needs 引用） | **28** |
| 破环边（`> Dropped`） | 80 |
| 悬空引用（needs 指向条目外） | **0** |
| 最长依赖链（边数） | **109**（110 个节点） |

两个结构性结论：

1. **悬空引用 = 0**：17,429 条 needs 引用里，没有一条指向文件之外的条目。这张图是**自洽闭合**的——生成器保证「ShortGRH 目标所需的所有条目」都在传递闭包里。
2. **647 叶子 → 28 根**：入边远多出边的收敛结构。647 个基础命题最终汇到 28 个「没有下游」的结论，符合「证明是一棵倒过来的树」的形态（这里是一张带 80 处人工破环的 DAG）。

---

## §2 度分布：谁是瓶颈

**枢纽（被 needs 引用最多 = 被最多目标依赖）top 5：**

| 被引用 | 目标 | 它是什么 |
| --: | :-- | :-- |
| 48 | `ReductiveGroups.Layer7` | 约化群的结构理论（整层） |
| 39 | `StableReduction.2.5` | 线丛、射影态射、相对 Proj |
| 39 | `AdelicUnitaryGroups…3.1` | 带 adele 框架的 Hermite 空间与酉群 |
| 38 | `OneSidedPrimeSumBounds…3.2` | 可容数据（admissible data） |
| 37 | `StableReduction.2.1` | 族上的凝聚层上同调 |

**大目标（needs 引用最多 = 依赖最深）top 5：**

| needs 数 | 目标 | 它是什么 |
| --: | :-- | :-- |
| 147 | `CrystallineCohomology.CR.6.4` | 管上收敛复形与 Witt 模型 |
| 118 | `EnhancedDerivedSheaves.E1.7` | 有界饱和赋值模 |
| 91 | `CrystallineCohomology.CR.3.5` | 计算与测试 |
| 70 | `CrystallineCohomology.CR.6.1` | Hyodo–Kato 复形、Frobenius、单值 |
| 69 | `AdicSpacesPartIV.R4.4` | 刚性比较 |

**判读**：瓶颈集中在 `StableReduction`（稳定约化，重做路线里处理退化曲线/模空间的部分）与 `CrystallineCohomology`（晶体上同调，Hyodo–Kato 比较）。后者单条 `CR.6.4` 就压着 147 个前置，是整张图里「依赖最深」的单一命题——它卡住，下游一大批就动不了。

---

## §3 area 规模：数学重心压在哪

131 个 area 的目标数 top 10：

| 目标数 | area | 主题 |
| --: | :-- | :-- |
| 159 | PerfectoidSpaces | perfectoid 空间 |
| 121 | SchemeAndStackFoundations | 概形与叠基础 |
| 96 | DerivedDeRhamCohomology | 导出 de Rham 上同调 |
| 93 | BelyiMaps | Belyi 映射 |
| 85 | AnalyticNumberTheoryPartI | 解析数论 I |
| 71 | ProfiniteCohomology | 投射有限上同调 |
| 70 | CrystallineCohomology | 晶体上同调 |
| 68 | ExplicitZetaBounds | 显式 ζ 界 |
| 62 | DiamondsAndVStacks | 钻石与 v-叠 |
| 62 | MetaplecticAutomorphicForms | 元辛自守形式 |

反方向，有 **10 个 area 各只有 1 个目标**（如 `PadicLocalLanglandsForGL2Qp`、`PerfectoidTowers`、`PseudodifferentialOperators`）——这些是「重做」路线借用的**外围背景结论**，只被引用一次，不是论证主干。

**判读**：重心压在 Scholze 的工具链（perfectoid + 钻石）与 p-进 Hodge 理论（导出 de Rham、晶体上同调），这是「短证明」的几何侧；数论侧由 `ExplicitZetaBounds`（68）与 `AnalyticNumberTheoryPartI`（85）承载。两者体量相当，印证 ShortGRH 是「几何 + 解析」双线。

---

## §4 跨 area 依赖：这是一张网，不是一座岛

- 跨 area 依赖边：**8,015 / 17,429 = 46.0%**

将近一半的依赖边跨越了 area 边界。含义有二：

1. **不能按 area 逐个啃**：131 个 roadmap 主题不是 131 个可独立交付的模块，彼此深度耦合。`PerfectoidSpaces` 的结论被 `DiamondsAndVStacks`、`CrystallineCohomology` 大量消费。
2. **「重做」的难度比「清理」高一档**：清理路线只需维持原版模块的 import 结构；重做路线要在一个跨 area 的命题依赖网上，逐条把「谁先谁后」的数学顺序走对。

---

## §5 最长依赖链：一条从「直接像」到「RH」的骨架

拓扑排序（破环后是 DAG）给出**最长依赖链 109 条边、110 个节点**，全图 3,799/3,799 节点可达（无未入拓扑的残留环）。这条关键路径的里程碑（非全部节点）：

| 里程碑 | 目标 | 数学环节 |
| :-- | :-- | :-- |
| 起点 | `SchemeAndStackFoundations.0.4` | 拟凝聚/凝聚层的直接像与延拓 |
| ↓ | `PerfectoidSpaces.P1.8 → P3.8` | tilt、Fontaine–Wintenberger 定理 |
| ↓ | `DiamondsAndVStacks.D4.4` | 钻石是 v-层 |
| ↓ | `CrystallineCohomology.CR.6.1` | Hyodo–Kato 复形 |
| ↓ | `AbelianSchemesWithThetaStructures.7.3/7.4` | Drinfeld 提升、universal theta 族 |
| ↓ | `GaloisRepresentationsOfUnitaryEigenforms.6.2–7.3` | 酉特征形式的 Galois 表示 |
| ↓ | `CongruencesOfTwistedThetaLifts.1.1–7.3` | 扭 theta lift 的同余 |
| ↓ | `DeterminantsOfThetaLiftChains.6.3` | **Theorem C**（整形式是长的） |
| 终点 | `OneSidedPrimeSumBounds.6.1→6.4` | 主不等式 → 单边界 → 临界线 → **RH** |

**这条链的价值**：它是「重做路线」从地基到终端的**最长必经之路**，也是理解这份证明最硬的一条线索——把 3,799 个目标压成 110 个里程碑，就能看到论证的真正骨架。而它和我此前读解方向 C/D 的结论对得上：`DeterminantsOfThetaLiftChains`（方向 C 的「行列式夹逼」）与 `AbelianSchemesWithThetaStructures`（方向 D 的「Lib 几何」）都坐在这条最长链上，不是旁支。

---

## §6 完整性与局限

**图是完整的（悬空 0），但有三处要如实标注：**

1. **80 条破环边**：生成器主动删了 80 条依赖以打破循环（样例：`AdicSpacesPartII.R0.9 needs PerfectoidSpaces.P2.8`）。这意味着**原始依赖图有环**——数学上「A 依赖 B、B 又依赖 A」的互相引用是存在的，生成器用删边把它压成 DAG。破环本身不改变「哪些目标存在」，但改变了「最长链」的计算：真实的最长因果链可能比 109 更长（被删的边若保留会形成环而非更长的链，故 109 是 DAG 语义下的上限，可如实使用）。
2. **serves 被截断**：479 个条目带 `serves:`（谁在消费它），但其中 34 条的 serves 列表被生成器截断为「…and N more」。所以「入度」的精确值以 needs 反向统计为准（§2 已用），serves 只作定性参考，不能据其断言「某目标恰好被 K 个 roadmap 消费」。
3. **数学正确性未核**：本文测绘的是**依赖关系的结构**，不是任何一条目标的数学内容是否正确。3,799 条命题是否成立、needs 是否充分，需另读 29 份 roadmap 正文（本读解未做）。

---

## §7 可靠性总表

| 层 | 内容 | 判断 | 说明 |
| :-- | :-- | :-- | :-- |
| 规模数字 | 3,799 / 17,429 / 647 / 28 / 80 / 0 | ★ 严格 | 脚本从原文逐行解析，可复现 |
| 度分布 | 枢纽 / 大目标 top | ★ 严格 | needs 反向统计 |
| area 分布 | 131 分节、181 前缀 | ★ 严格 | 前缀去重与 `##` 分节差 50 已标注 |
| 跨 area 占比 | 46.0% | ★ 严格 | 边按 slug 前缀判定 |
| 最长链 | 109 边 / 110 节点 | ★ 严格（DAG 语义） | 拓扑排序 + DP，全图可达 |
| 破环 / 悬空 | 80 / 0 | ★ 严格 | 原文 `>` 行与引用集合差 |
| 关键路径的「论证骨架」解读 | 里程碑串联 | ◐ 半严格 | 路径是算法结果，解读为「必经之路」是本文判断 |
| 与原版 grh-lean 对照 | 尚未做 | ○ 未确证 | 见 §8 |

---

## §8 下一步：把 131 个 area 映回 grh-lean

这份测绘是「与原版对照」的直接输入。可做的一步是：把 131 个 area（尤其关键路径上的 30 余个）与 grh-lean 的 `New/` 目录逐一对上，区分「已被原版 Lean 代码覆盖」vs「重做路线新拆出的数学对象」——方向 C/D 已坐实 `DeterminantsOfThetaLiftChains`、`AbelianSchemesWithThetaStructures` 对应原版 `Determinant`、`AbelianVarietyTheory` 等目录，其余 area 的映射尚未系统建立。这是下一份读解的输入。

---

## 附录

- 算据脚本：`04-scripts/verify_tauceti_targets_graph.py`（解析依赖图，纯标准库）
- 输入：`GRH-targets.md`（949,917 字节，未落盘，可复取 URL 见文首）
- 配套本体读解：[读解_TauCeti与ShortGRH路线.md](读解_TauCeti与ShortGRH路线.md)
