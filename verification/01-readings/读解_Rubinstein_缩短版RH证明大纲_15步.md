# 读解：Rubinstein《缩短版 RH 证明大纲》——49 页的 15 步「人类可读地图」

> 读解对象：M. O. Rubinstein 综述手稿（expository manuscript）
> 读解日期：2026-12-05 · 分级：★（出处/结构）· ◐（与证明链的对应）
> URL：https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf

## §0 定性 + 一句话结论

**体裁**：综述手稿（expository manuscript），49 页，version 1.5.7（2026-11-29）。注意：此前我误记为「15-step survey」，正式标题是 *An Outline of the Shortened Proof of the Riemann Hypothesis*——作者自己就把它定位成「outline（大纲）」，不是「proof（证明）」。

**一句话**：这是缩短版 RH 证明（Alpöge/Sernau 那条链）的第一份**人类可读完整地图**——15 步、41 条参考文献，与我们方向 A/C/D 逐环对上。

## §1 本体卡

| 项 | 值 |
| :-- | :-- |
| 标题 | An Outline of the Shortened Proof of the Riemann Hypothesis |
| 作者 | Michael O. Rubinstein（滑铁卢大学纯数学系） |
| 版本 | 1.5.7 · 2026-11-29 |
| 页数 | 49 页 |
| 参考文献 | 41 条 |
| 正文规模 | 150,941 字符（PDF 实测） |

## §2 逐条核验（15 步 vs 我们的方向）

| 步骤 | Rubinstein 的内容（摘要原文） | 我们的方向 |
| :-- | :-- | :-- |
| 1–4 | Landau 准则 + 惰性素数加权求和 + 正性论证 + 二次扭转零密度估计 | 方向 A（上界链 / 零自由区） |
| 5–8 | 切比雪夫原理 + CM 强制整除 + 高斯范数 / Chowla–Selberg 周期 + **Gram 行列式代替单个整数** | **方向 C（行列式夹逼）** |
| 9–10 | 三定理（A、B 上界 + C 下界）相对「**永不求值的巨大主项**」→ 主不等式 → y^(−1/2+ε) | 主不等式（MainInequality） |
| 11–14 | 跷跷板恒等式 + 大小 vs 整除 + 二阶矩 + 乘积公式 / Euler 系下界 | **方向 D（Lib 几何）** |
| 15 | 推广到 Dirichlet L 函数 | New/ 到 L 函数的归约 |

## §3 要害

1. **「永不求值的主项」= 方向 C 的协体积下界 = Holtz 的「not derived here」**。Rubinstein 明写三定理相对「一个 enormous 但 never evaluated 的主项」——这正是 grh-lean `TwistedLattice.covolume_add_index_nonneg` 那层。三份材料（Rubinstein / Holtz / grh-lean）用三种话讲**同一处空档**。

2. **「Gram 行列式代替单个整数」= 方向 C 的行列式夹逼**。第 8 步把「重数」（单个整数）换成 Gram 行列式，正是我们核出的「行列式方法替代正性」——方向 C 从 △ 升 ★ 的那条结论，在这份大纲里有了第三方的独立表述。

3. **第 11–14 步落在方向 D 的 Lib 几何层，且逐条给出数学出处**。参考文献 Shimura[31] / Shin[32] / Chenevier–Harris[33] / Taylor–Wiles[34] / Hida[35] / Rubin[36] / Coates–Sinnott[37]，逐条是 grh-lean `Lib/Shimura`、`Lib/Cohomology`、`Lib/GaloisRep`、`Lib/SiegelWeil` 的数学出处——方向 D「名副其实」又多一条旁证。

## §4 先算后说

算据脚本 `verification/04-scripts/extract_rubinstein.py`（离线，缺输入即报错）实测：

| 组 | 数字 |
| :-- | :-- |
| PDF 字节 | 695,740 |
| 页数 | 49 |
| 全文字符 | 150,941 |
| 参考文献 | 41 条 |
| 关键步骤命中 | Landau / Chowla / Gram / seesaw 全中 |

## §5 文本问题

正文是「文字 + 少量公式」的 expository 风格，比原始 Lean 代码可读得多；但仍是**大纲**——它解释「每一步在干什么」，不展开每一步的全部证明（Steps 11–14 明写「outline the proofs」）。这正好是它的定位，不是缺陷。

## §6 公平

这份材料做对了几件关键事：① 标题即「outline」，不冒充证明；② 15 步的骨架与三定理（A/B 上界 + C 下界 + 永不求值主项）对齐，读者一眼看清「哪步证了、哪步没证」；③ 41 条参考文献把 Shimura/Shin/Euler 系等几何机器一条条钉到出处，可直接回溯。

## §7 可靠性总表

| 结论 | 分级 |
| :-- | :-- |
| 元数据（标题/作者/版本/页数/URL） | ★（PDF 实测） |
| 15 步结构 | ★（摘要原文逐字） |
| 与方向 C/D 的对应 | ◐（结构层对应，未逐行验 49 页证明） |
| 自我定位「是提纲不是证明」 | ★（标题与摘要均明写） |

## §8 三句话

1. 这是整条 RH 证明链的第一份「人类可读完整地图」：49 页、15 步、41 条参考文献。
2. 它的 15 步与方向 A/C/D 逐环对上，尤其「永不求值的主项」「Gram 行列式」两处，正是方向 C 的协体积下界与行列式夹逼。
3. 它是提纲不是证明，但作为「看懂这条链」的入口，价值高于任何一份原始 Lean 代码。

## 附录

- 算据脚本：`verification/04-scripts/extract_rubinstein.py`
- 原文快照：`verification/04-scripts/rubinstein-outline-snapshot/`（rh-outline.pdf + rh-outline.txt）
- 摘要首段原文（15 步全貌，见快照 `rh-outline.txt` PAGE 1）
