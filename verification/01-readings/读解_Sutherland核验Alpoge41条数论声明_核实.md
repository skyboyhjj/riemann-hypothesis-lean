# 读解：Sutherland 核验 Alpöge 12-07 全部 41 条数论声明

> 对象：Andrew Sutherland（MIT）独立核验页
> URL：https://math.mit.edu/~drew/alpoge-anon-claude/
> 最后更新：2026-12-14 16:28 UTC（所有检查完成）
> 读解日期：2026-12-15 · 核实方式：WebFetch 核验页 + curl 下载声明包实测 + 读声明源码

## §0 定性 + 一句话结论

**体裁**：MIT 数学家 Andrew Sutherland 对 Alpöge 12-07 发布的 41 条数论声明的独立机器核验页（检查用 Claude Code 运行）。不是数学论文，是核验结果公示。

**一句话**：12-07 发布的 41 条声明（`statements_only.tar.gz`），在 12-12 收到的 15 个 Lean 项目中，41/41 全部通过、每条仅依赖 3 标准公理、内核接受。但声明文件本身是 **`sorry` 占位**，真实证明在 15 个项目里；Sutherland 明确把范围限定在「Lean 接受这些证明」，陈述语义正确性留给读者判断。

## §1 锁定锚点（含本次独立坐实的部分）

| 项 | 值 | 核实 |
| :-- | :-- | :-- |
| 核验页 | https://math.mit.edu/~drew/alpoge-anon-claude/ | ✓ |
| 最后更新 | 2026-12-14 16:28 UTC | ✓ |
| 声明源 | 12-07 发布 `statements_only.tar.gz`，下载 URL `https://alpo.ge/statements_only.tar.gz` | ✓ |
| 声明包大小 | 69,913 字节 | ✓ 实测 |
| 声明包 sha256 | `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796` | ✓ 实测坐实（页面仅给前缀 `8320c39d8c43ba74`，前缀一致） |
| 声明文件数 | 41 个 `.lean`（+1 个目录 `statements_only/`，共 42 条目） | ✓ 实测数出 |
| 证明源 | 12-12 收到 15 个 Lean 项目（14 个 tarball，225 MB，hashes 见 `source/index.html`） | 页面自报 |

## §2 独立核实过程（本次实际做的）

1. `WebFetch` 核验页 → 拿到 41 条声明清单、15 项目明细、边界声明。
2. `curl` 下载 `statements_only.tar.gz`（69,913 字节）到本地。
3. 计算 sha256 = `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`，与页面截断前缀 `8320c39d8c43ba74` 一致。
4. `tar -tzf` 列出 41 个 `.lean` 声明文件，逐一对应页面 41 条声明。
5. 提取 `ExtendedRiemannHypothesis.lean`、`AbcInequalityFields.lean` 源码，核实声明结构与语义。

## §3 数字核实表

| 说法 | 值 | 分级 | 依据 |
| :-- | :-- | :-- | :-- |
| 41 条声明 | 41 个 `.lean` 文件 | ★ 实测 | `tar -tzf` 数出 41 |
| 声明包 sha256 | 完整值见 §1 | ★ 实测 | 本地 `Get-FileHash` |
| 声明文件用 `sorry` 占位 | `theorem statement : Statement := sorry` | ★ 实测 | 读 ERH/abc 源码 |
| ERH 陈述语义 = 标准 ERH | ∀ 数域 F，Dedekind ζ 零点在 Re s=1/2 | ★ 实测 | 读 `ExtendedRiemannHypothesis.lean` |
| abc 陈述语义 = 数域 abc | Sharp abc 多版本 | ★ 实测 | 读 `AbcInequalityFields.lean` |
| 15 项目 100,327 模块 / 14,577,554 行 | 页面自报汇总 | ◐ 页面自报 | 未下载 225MB tarball 复算 |
| 41/41 pass、仅 3 公理、内核接受 | Sutherland 核验结论 | ◐ 核验页自报 | 未重跑核验 |

> 说明：模块数、行数为核验页自报的汇总值（15 项目合计约 1,458 万行、225MB 源码），本次读解未下载复算，如实标注「页面自报、未独立复算」。「41/41 通过 / 仅 3 公理 / 内核接受」是 Sutherland 的核验结论，独立坐实需重跑全部 15 项目（超出本次读解范围）。

## §4 边界（Sutherland 自述，必须保留）

1. **语义未决**：`These checks show that Lean accepts proofs of the published statements. Whether those statements say what is intended is a separate question, not settled here.` —— 核验的是「Lean 接受证明」，陈述是否表达其本意（如某 `Statement` 是否真的是 abc 猜想）另说。
2. **检查器限制**：`Some checkers reached limits of their own on some targets (step budgets, recursion or stack depth), without rejecting anything` —— 部分检查器在个别 target 触到自身限制，但未拒绝任何一条。

## §5 语义层独立发现（部分回应 Sutherland 留白）

本次读解直接读了声明源码，可对「语义是否名副其实」给出**局部证据**：

- **ERH（第 20 条）**：`Statement` 定义为「对任意数域 F，存在整函数 Z，使 Re s>1 时 Z(s)=(s-1)·ζ_F(s)，且临界带 0<Re s<1 内 Z 的零点都在 Re s=1/2」——这是**标准 ERH**（RH 是 F=ℚ 的特例）。
- **abc（第 1 条）**：`Statement` 定义为数域 F 上的 Sharp abc 不等式（`SharpInequalityAllDegrees` ∧ `SharpInequalityFixedDegree` ∧ `InequalityFixedDegree` 三版本合取）——语义为**数域 abc 猜想**。

即：至少 ERH 与 abc 两个声明的语义是标准的（名副其实）。其余 39 条未逐一读源码，不作断言。

## §6 与 RH/VERIFY 的关系

- 这是 Alpöge 的**第二波**发布：11-20 是 RH + GRH 主线，12-07 是 41 条数论声明扩展（含 abc、Bombieri–Lang、Mordell、Szpiro、Vojta、Zilber–Pink、Serre 一致性等）。
- 41 条中含 **ExtendedRiemannHypothesis（第 20 条，project-zeros 证明，同项目含 ArtinHolomorphy、DedekindConjecture）**，与本站核心 RH 验证直接相关；但本次核验对象是「数论声明集合」，不改变本站对 11-20 主线证明的既有定论。
- 与本站已读解的 OpenAI ERH（12-12，Rubinstein 核验）是**两个不同对象**：OpenAI 是另一机构的新主张，本条目是 Sutherland 对 Alpöge 12-07 声明的核验，不混淆。

## §7 判定

| 结论 | 分级 |
| :-- | :-- |
| 41 声明文件 + sha256 + `sorry` 占位结构 | ★ 实测坐实 |
| ERH / abc 声明语义标准（名副其实） | ★ 实测源码 |
| 41/41 通过 + 仅 3 公理 + 内核接受 | ◐ 核验页自报，未重跑 |
| 15 项目 100,327 模块 / 14,577,554 行 | ◐ 页面自报，未下载复算 |
