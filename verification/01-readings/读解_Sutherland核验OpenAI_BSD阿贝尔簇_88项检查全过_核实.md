# 读解 · Sutherland 独立核验 OpenAI「Birch–Swinnerton-Dyer 猜想（阿贝尔簇）」Lean 证明，88/88 检查全部通过

> 可靠性分级：◐（半严格 · 第三方核验已公开、可复现，但核验边界自述明确）
> 核实日期：2027-01-02
> 来源（原始）：Andrew V. Sutherland 核验页 <https://math.mit.edu/~drew/full-bsd/?check=20270101>（页面标注 2027-01-01 01:46 UTC）
> 锁定 SHA：`openai/math` commit `0364b3e06d1c3b91010358658966a9ae79491f15`（简称 `0364b3e06d1c`）；作者补丁所在 commit `a2bbc6fd79ca59f967fa6599169d1e688ca75185`（12-31）

## 一句话结论

MIT 数学家 Andrew Sutherland 对 OpenAI `openai/math` 仓库 scope 387（BSD 猜想，11 个 comparator 挑战）的 Lean 证明执行独立核验，**88/88 项检查全部通过**（8 项 × 11 挑战），仅依赖三标准公理 `propext` / `Classical.choice` / `Quot.sound`；但核验**只坐实「挑战文件陈述的定理在 Lean 内核下可证」，不回答「挑战文件陈述是否等于 scope 文档与论文声称的 BSD」**。

## 数据口径核实过程

本条目数字**全部回原始来源（Sutherland 核验页）核实**，非二手报道转述：

1. **WebFetch 直抓原始页全文**（113.4 KB / 519 行，已存档于工具输出），逐项读取「页面更新时间 / 检查结论 / 挑战清单 / 规模表 / 检查方法 / 公理」。
2. **GitHub API 独立确认 commit**：`GET api.github.com/repos/openai/math/commits/0364b3e06d1c3b91010358658966a9ae79491f15` 返回该 commit 存在，`verified: true`（PGP 签名有效），commit message 为「Merge pull request #11 from openai/codex/update-12-25 — Add December 25 mathematics manuscripts and Lean formalizations」，作者 `dr-openai`，日期 2026-12-27T07:10:00Z。即 `0364b3e06d1c` 是「12-25 手稿（含 BSD 强式）合并入主仓」的合并提交，与 Sutherland 页所述「scope 387 / December 25 manuscripts」一致。
3. **补丁 commit `a2bbc6fd79ca`**：与本项目 01-01 已读解的「OpenAI 55 篇手稿」条目所用 commit 一致（`a2bbc6fd79ca59f967fa6599169d1e688ca75185`，12-31），交叉吻合。

> 说明：`openai/math` 全库规模远超逐行 clone 核验能力（BSD 11 挑战闭合即 18,097 模块 / 273.9 万代码行）。本条目记录的「模块数 / 行数 / 代码行数」为 **Sutherland 核验页原始实测值**（其自建隔离机 build + `lean4export` 后统计），非本站 clone 重算，亦非 OpenAI 自报，来源可信度 = 第三方核验者实测。

## 关键数字（均据 Sutherland 页原文）

| 项 | 值 | 口径 |
|---|---|---|
| 页面更新时间 | 2027-01-01 01:46 UTC | 页眉标注 |
| 检查结论 | 88/88 通过（8×11） | 8 项检查 × 11 挑战 |
| 挑战数 | 11（scope 387 comparator challenges） | NumberFieldBSD / AbelianVarietyLFunctionNonvanishing / StrongBSD / FCStrongBSD / EllipticCurveRiemannHypothesis / ConjugateEigenformRanks / EquivariantBSDRank / SatoTate / MonodromyIndependence / PrescribedSha / KatoMainConjecture |
| 工具链 | Lean v4.34.1 / Mathlib v4.34.1 | 页原文 |
| 公理 | `propext` / `Classical.choice` / `Quot.sound`（仅此三条） | 页原文 |
| 总模块（11 挑战闭合，重叠合并） | **18,097** | Sutherland 实测 |
| 总行数 / 代码行 | **3,577,472** / **2,738,913** | Sutherland 实测（code = 非空非注释） |
| 发布 commit | `0364b3e06d1c` | GitHub API 已确认 |
| 补丁 commit | `a2bbc6fd79ca`（12-31） | 作者发来两个补丁后 |
| 通过分布 | 9 挑战在「作者补丁后 commit」通过；2 挑战（`EllipticCurveRiemannHypothesis` / `MonodromyIndependence`）在「发布 commit」通过 | 页原文 |

## 核验方法（Sutherland 自述，摘要）

- 隔离机两段式：build 机断网 `lake build` + `lean4export` 导出；check 机全新起、只拉 challenge 文件与工具链、断网去 sudo、从源码编译 Mathlib（无 build cache），再对 solution export 逐项重放。
- 8 项检查 = challenge export + `comparator`（Lean v4.36.0）+ `con-leche --compare` / `con-ron --compare`（v4.37.0-rc2）+ `Lean paranoid` / `nanoda`（v4.36.0）+ `con-leche` / `con-ron`（v4.37.0-rc2）。

## 边界与判定

1. **核验对象是「挑战文件陈述」，非「论文声称」**：Sutherland 明写「The statements checked are those of OpenAI's challenge files. Whether they say what the scope document and the papers claim is a separate question, which these checks do not answer.」——即本次 88/88 坐实的是「这 11 条 challenge 陈述的定理在 Lean 内核下由三标准公理可证」，**不坐实 challenge 陈述本身是否名副其实地等于 BSD**。
2. **发布 commit 内核内存不足**：9 个挑战的 export 检查在「发布 commit」上因 Lean 内核内存不足无法完成，需作者两个补丁后才通过（补丁自 12-31 commit `a2bbc6fd79ca` 起已在仓库内）。此细节须如实保留，不可省略。
3. **与 RH/GRH 的关系**：本条目为 **BSD 猜想（另一千禧难题）**，非本项目的 RH/GRH 主线；`EllipticCurveRiemannHypothesis` 挑战（椭圆曲线 L 函数的黎曼假设，Re=1）属 BSD 族内附随结果，与 Dirichlet L 函数的 GRH 不同。收录属「Lean 生态/独立核验进展」旁支，不改变本项目 RH/GRH 结论。
4. **独立核验者身份**：Sutherland = MIT 数学家，此前已独立核验 Alpöge 41 条声明（12-14）与 60 条进一步定理（12-16），为本项目已收录的权威第三方核验源。

## 判定

- 可收录（◐ 半严格）：核验结果可公开复现（Sutherland 页附 ndjson export 与逐项 exit 0 时间戳），commit SHA 已独立确认。
- 表述边界：站内条目必须保留「核验的是 challenge 陈述、不回答陈述语义是否等于 BSD」+「9 挑战需作者补丁」两条限定，不得写成「BSD 已被证明」。
