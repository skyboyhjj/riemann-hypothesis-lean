# 读解：Sutherland 八内核核验 Alpöge 仓库 62 条「进一步定理」中的 60 条

> 对象：Andrew Sutherland（MIT）独立核验页「The further theorems」
> URL：https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html
> 最后更新：2026-12-16 15:38 UTC（所有检查完成）
> 读解日期：2026-12-17 · 核实方式：WebFetch 原始页全文（非截断）+ 逐项数字核对

## §0 定性 + 一句话结论

**体裁**：MIT 数学家 Andrew Sutherland 对其 12-12 收到的 Alpöge–Anonymous–Claude 仓库中「未由作者作为结果宣布」的进一步定理的独立机器核验页。不是数学论文，是核验结果公示，是 12-14「41 条声明核验页」的**姊妹页**（同一批 15 个项目、同一批源码）。

**一句话**：仓库 README 所列 62 条「进一步定理」中，Sutherland 版对其中 60 条补写了「只依赖 Mathlib 的独立陈述（Statement）+ challenge + bridge」，并执行与 41 条已发布声明同规格的八内核核验，**480 项（60×8）检查全部通过、仅依赖 3 条标准公理**。但「以何名义/名称陈述」由 Sutherland 选定、非作者；另 2 条（两条 Artin L 函数的条件形式）因需约 1500 行定义，本版仅核验其无条件形式。

## §1 锁定锚点

| 项 | 值 | 核实 |
| :-- | :-- | :-- |
| 核验页 | https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html | ✓ |
| 最后更新 | 2026-12-16 15:38 UTC | ✓ |
| 母页 | https://math.mit.edu/~drew/alpoge-anon-claude/（41 条声明核验，12-14） | ✓ |
| README 所列「进一步定理」数 | 62 | 页面自报（引仓库 README） |
| 已核验（有独立 Statement） | 60 | 页面自报 |
| 未核验（仅无条件形式） | 2（两条 Artin L 函数的条件形式） | 页面自报 |
| 检查项总数 | 480 = 60 × 8 | 页面自报（算术自洽） |

> 说明：本对象是 Sutherland 的核验页（静态网页），非 git 仓库，无 commit SHA 可锁。锚点以「页面 URL + 最后更新时间 2026-12-16 15:38 UTC」为准。

## §2 独立核实过程（本次实际做的）

1. `WebFetch` 抓取 `further/index.html` 全文（88 行 markdown 转写，非 16KB 截断）。
2. 逐项核对：62/60/2 三个数字、八内核清单、480 项检查数、3 条标准公理、3 条定理的 lake comparator 首跑失败细节。
3. 与 12-14 母页（41 条声明核验）交叉比对，确认两页为同一批 15 项目、同一套八内核检查规格。

## §3 数字核实表

| 说法 | 值 | 分级 | 依据 |
| :-- | :-- | :-- | :-- |
| README 所列进一步定理 | 62 | ◐ 页面自报 | 引仓库 README，未下载 225MB 源码重数 |
| 有独立 Statement 并核验 | 60 | ◐ 页面自报 | further/ 目录逐条列出 |
| 未核验（Artin L 条件形式） | 2 | ◐ 页面自报 | 需约 1500 行定义 |
| 检查项总数 | 480（60×8） | ★ 算术自洽 | 60 条 × 8 内核 = 480 |
| 八内核清单 | con-leche/con-ron `--compare`、Lean 默认内核 v4.36.0 `leanchecker --from-export`、paranoid（`leanchecker-paranoid`）、nanoda、bundled con-leche/con-ron、`lake comparator` | ★ 逐项核对 | 页面原文 |
| 全部通过 | 480/480 | ◐ 核验页自报 | 未重跑 |
| 仅 3 标准公理 | `propext`/`Classical.choice`/`Quot.sound` | ◐ 核验页自报 | 未重跑 |
| 3 条定理 comparator 首跑失败 | DynamicalHeightGap / UniformPreperiodicPoints / UniformSmallPoints（nanoda 线程栈溢出 exit 1，单线程复跑通过） | ◐ 核验页自报 | 页面详述 |

> 说明：本页所有数字均源自 Sutherland 核验页自报。本次读解**未**下载 14 个 tarball（225MB）源码、**未**重跑八内核核验——这与 12-15「41 条声明读解」口径一致：核验结论属「页面自报、未独立复跑」，如实标注。唯一独立坐实的算术关系是「60 条 × 8 内核 = 480 项」。

## §4 边界（Sutherland 自述，必须保留）

1. **陈述名义由 Sutherland 选定，非作者**：`What to state, and under what name, was chosen for this edition, not by the authors.` —— 这 60 条的 `Statement` 是 Sutherland 版从源码内部定义复制改写（每条 19–210 行，仅改 namespace 限定符），「以何名义陈述」是编辑选择，不必然是作者本意。
2. **作者未将其作为结果宣布**：`They were not announced by the authors as results.` —— 这 62 条是源码实际证明、但作者未在 12-07 的 41 条声明中作为正式结果发布。
3. **未覆盖 2 条条件形式**：两条 Artin L 函数定理的条件形式因假设需约 1500 行定义，本版仅核验其无条件形式。
4. **3 条定理 comparator 有复跑**：DynamicalHeightGap / UniformPreperiodicPoints / UniformSmallPoints 的 `lake comparator` 首跑因 nanoda（4 线程）worker 线程栈溢出 exit 1，改用单线程复跑后全部通过（计第二跑）；project 01 的 13 条进一步定理 nanoda 亦单线程运行（多线程对 3 个 export 栈溢出）。
5. **全闭包重放未重做**：`The whole-closure replays were not repeated` —— 除 AbcConjecture（project 15 的 Main.lean，无 proof 文件 import 它）外，其余进一步定理所在模块已被各自 project 的 proof 文件 import，由其 project 的全闭包重放覆盖。

## §5 判定

| 结论 | 分级 |
| :-- | :-- |
| 60 条 × 8 内核 = 480 项检查、页面更新时间 12-16 15:38 UTC | ★ 独立坐实（算术自洽 + 原文核对） |
| 62 / 60 / 2 / 八内核清单 / 3 条 comparator 复跑细节 | ◐ 页面自报，未下载源码/未重跑复算 |
| 480/480 全过、仅 3 标准公理 | ◐ 核验页自报，未重跑 |

## §6 与 RH/VERIFY 的关系

- 本条目是 12-14「41 条声明核验」的**延续**（同一批源码的第二份公示），不改变本站对 11-20 主线 RH/GRH 证明的既有定论，也不改变 12-15 对「41 条声明」的判定。
- 两条 Artin L 函数定理（含其条件形式）属广义黎曼猜想范畴（Artin L 函数的 GRH），与本站核心 RH 验证**间接相关**；但本版仅核验其无条件形式，条件形式未覆盖，如实标注。
- 关键新增信息点：Sutherland 明确这 60 条的**陈述名义由他（编辑）选定、非作者**——这延续了本站「陈述语义是否名副其实」的一贯关切：核验通过 ≠ 陈述即作者本意。
