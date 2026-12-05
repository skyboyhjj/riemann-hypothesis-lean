# 读解：Holtz《给人类看的黎曼猜想》——一份归约提纲，不是证明

> 读解对象：微信公众号「数学家」报道 + arXiv:2612.03144 论文
> 读解日期：2026-12-05 · 分级：★ 严格（逐条核到一手）
> 报道 URL：https://mp.weixin.qq.com/s/nh_E19Vxyy6wDz9SVHhgVw

## §0 定性 + 一句话结论

**体裁**：微信公众号「数学家」的科普解读报道，及其解读对象 arXiv 预印本 [2612.03144](https://arxiv.org/abs/2612.03144)。

**一句话**：这是又一份「压缩版」——把黎曼猜想归约成一条「素数四次方取样的单边不等式」，用 Mellin 变换 + 二次大筛 + Landau 定理搭起「不等式 ⇒ 猜想」的骨架；但关键的带符号有限位算术界明确没给，是归约提纲，不是证明。

## §1 本体卡

| 项 | 值 |
| :-- | :-- |
| 论文标题 | The Riemann Hypothesis for humans（中译「给人类看的黎曼猜想」） |
| 作者 | Olga Holtz（加州大学伯克利分校，独立署名） |
| 提交日期 | 2026-12-02（论文落款 2026-11-30） |
| 页数 | 6 页 |
| 学科 | Number Theory (math.NT) |
| arXiv | 2612.03144 |
| 报道方 | 微信公众号「数学家」 |

## §2 逐条核验

| 报道说法 | 一手出处（实测） | 分级 |
| :-- | :-- | :-- |
| 标题「给人类看的黎曼猜想」 | arXiv `The Riemann Hypothesis for humans` | ★ |
| 作者 Olga Holtz 独立署名 | arXiv `Authors: Olga Holtz` | ★ |
| 落款 11-30、12-02 发布 | arXiv `[Submitted on 2 Dec 2026]` | ★ |
| 6 页 | arXiv `Comments: 6 pages` | ★ |
| 「归约不是证明，算术估计不在本篇」 | 摘要末句 `…is not derived here`（加粗斜体） | ★ |
| 方法 = 四次方取样 + 大筛 + Landau + theta 提升 | 摘要 `quadratic large sieve / Landau / iterated theta lifts` | ★ |
| AI 声明「ChatGPT Astra 6.2 Max 全写」 | 全文 `…performed using ChatGPT Astra 6.2 Max…` | ★ |

七条全中，无硬错、无吹高、无遗漏。

## §3 要害

1. **「归约 ≠ 证明」被论文自己钉死**——摘要末句 `not` 加粗斜体，报道也反复强调「不要把归约当证明」「一份未完成的地图」。这是一份边界诚实的提纲。

2. **与方向 C/D 是同一根线的「人类可读」变体**——方法骨架（迭代 theta 提升 → 行列式/协体积 → Landau 型收口）正是 Alpöge 那条线；报道转述的「体积比较关系、外积、高度」「带符号有限位贡献」逐字对应方向 C 的 `covolume` 下界。真正难关（signed finite-place arithmetic bound）对应方向 D 的「比较同构缺席」同一空档，仍未填。

3. **AI 角色史无前例地透明**——一名伯克利正教授声明「含写作在内全部由 ChatGPT Astra 6.2 Max 完成，作者对准确性负全责」。这是这条人机协作链（Alpöge/Claude → Sernau/Anthropic → Rubinstein → Holtz）里最诚实交代 AI 分量的一份。

## §4 先算后说

算据脚本 `verification/04-scripts/verify_holtz_2612.py`（离线、缺输入即报错）实测：

| 组 | 数字 |
| :-- | :-- |
| arXiv abs 页 | 38,297 字节 |
| arXiv 全文 HTML | 189,362 字节 |
| 微信报道正文 | 4,791 字符 |
| 报道声称条数 | 7 条，全部 ★ 核验通过 |

## §5 文本问题

报道是「科普向解读」，把公式全部转成文字描述（四次方准则、极点、筛法、Landau 反证）。好处是零门槛可读；代价是**没有一条公式**，读者无法独立核对定理 1.1 的精确陈述。这不是错，是体裁取舍。

## §6 公平

报道做对了几件关键事：① 把「归约」与「证明」分得清清楚楚，反复提醒读者别混；② AI 声明如实转述、不藏；③ 明确交代这是「在 Alpöge/Sernau/Rubinstein 之后」的衍生压缩，不是凭空新证。

## §7 可靠性总表

| 结论 | 分级 |
| :-- | :-- |
| 论文元数据（标题/作者/日期/页数） | ★ |
| 「归约不是证明」 | ★ |
| 方法骨架 | ★ |
| AI 声明 | ★ |
| 报道整体准确性 | ★ |

## §8 三句话

1. 又一篇「压缩版」：把 RH 压成素数不等式，关键算术估计没给——是地图，不是终点。
2. 报道准确克制，没把归约吹成证明，是这波新闻的「正面样本」。
3. 与方向 C/D 同源，真正待攻的仍是「带符号有限位算术界」。

## 附录

- 算据脚本：`verification/04-scripts/verify_holtz_2612.py`
- 原文快照：`verification/04-scripts/holtz-2612-snapshot/`（arxiv_abs.html / arxiv_fulltext.html / wx_body.txt）
- arXiv 摘要原文（关键句）：`…The arithmetic bound for its signed finite-place contribution is not derived here.`
