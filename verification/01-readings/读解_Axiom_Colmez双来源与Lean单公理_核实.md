# 读解：Axiom ERH「Colmez 双来源」与 Lean 单公理的计数差异核实

> 结论先行：**非缺口。** AGHMP [23] 是 averaged Colmez 公式的**独立证明者**，论文并列挂名以示严谨；Lean 侧 `external.lean` 只需 Yuan–Zhang Theorem 1.1 一个来源作公理即充分。这一处不是 Axiom 结果的漏洞。

## §0 定性

- 体裁：针对文献表 §5.3 第 3 问的定向核实（论文侧 vs Lean 侧的公理来源计数）。
- 一句话结论：论文侧并列引 [22]+[23] 是「同一公式的两个独立证明」的严谨措辞，Lean 取其一作公理数学上充分；计数不一致是**表观**的，非实质缺口。

## §1 本体卡

| 项 | 值 |
| :-- | :-- |
| 论文仓库 | AxiomMath/erh-preprint |
| 论文关键行 | `paper.tex` L83（摘要）、`sections/introduction.tex` L90、`sections/literature.tex` L15/L24–34 |
| Lean 仓库 | AxiomMath/erh-totally-real @ `c578e9b1` |
| 关键文件 | `external.lean`（3 条公理） |

## §2 证据链

1. **摘要**（`paper.tex` L83）："the averaged Colmez formula of **Yuan–Zhang and Andreatta–Goren–Howard–Madapusi Pera**"——并列两来源。
2. **正文定性**（`introduction.tex` L90）："the averaged Colmez formula of Yuan and Zhang [Thm 1.1], **proved independently by** Andreatta, Goren, Howard and Madapusi Pera"——明确 AGHMP 是**独立证明**。
3. **文献定理**（`literature.tex` L15）：`thm:lit-colmez` 标题并列 "[Yuan–Zhang Thm 1.1]; Andreatta–Goren–Howard–Madapusi Pera"，但定理内容是单一公式（L16–21）。
4. **实际使用**（`literature.tex` L24–34 Remark）：实际只引 Yuan–Zhang 的 Thm 1.1、分解 Prop（Thm 2.2 + Cor 2.6）、Lemma 2.4/2.5；**AGHMP 不出现在任何实际命题里**。
5. **Lean 公理**（`external.lean` L23–39）：`averagedColmez` 只声明 Yuan–Zhang Thm 1.1，勘误修 Thm 2.7、此处假定 Thm 1.1；不含 AGHMP。

## §3 判定

- **性质**：非缺口、非漏引用。AGHMP 与 Yuan–Zhang **独立证明同一个 averaged Colmez 公式**；论文并列挂名是数学惯例（两来源均证得），Lean 形式化只需一个来源作公理。
- **对 Axiom 结果的影响**：无。外部公理仍为 3 条（`averagedColmez` / `dkswDyadicUnits` / `dasguptaKakde`），与论文摘要「Three results」完全对应。

## §4 可靠性

| 结论 | 分级 |
| :-- | :-- |
| AGHMP 是独立证明（`proved independently by`） | ★ 严格（一手原文） |
| Lean 取 Yuan–Zhang 其一充分 | ★ 严格（`external.lean` 声明 + `literature.tex` 实际使用） |
| 非缺口 | ★ 严格（由上面两条推出） |

## §5 三句话

1. 给读者：文献表标「最该盯」的这处，核实后是**同一公式的两个独立证明**，不是漏洞。
2. 给决策：Axiom ERH 的公理来源口径成立，[22]+[23] vs [22] 的差异不构成缺陷。
3. 给后续：§5.3 其余三问（anyGeometry 桥接、inputs.tex 忠实性、rank 32）仍待核。
