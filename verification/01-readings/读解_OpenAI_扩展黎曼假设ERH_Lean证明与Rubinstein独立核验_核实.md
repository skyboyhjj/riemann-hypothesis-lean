# 读解：OpenAI「扩展黎曼假设（ERH）Lean 4 证明」与 Rubinstein 独立核验核实

> 核实对象：news.html 2026-12-12 收录的 OpenAI ERH Lean 证明动态（用户只选第①条，严守 24 小时窗口）
> 核实方式：GitHub REST API 实测 commit 元数据 + 文件树实测 + 逐行读 Michael Rubinstein 独立核验页原始 stage log，全部回原始来源、不抄二手
> 核实日期：2026-12-13

## 锁定锚点

### 仓库与 commit

| 字段 | 值 | 来源 |
|------|----|------|
| 仓库 | [openai/math](https://github.com/openai/math)（family 384） | GitHub API |
| commit SHA | `0a7d702ba75db81ba09de7600adeefcd637588c1` | GitHub API |
| commit 信息 | Merge pull request #8 from openai/codex/update-12-12 · Add December 12 mathematics manuscripts and Lean formalizations | GitHub API |
| 作者 | dr-openai | GitHub API |
| committer 时间 | 2026-12-12T17:28:30Z | GitHub API |
| Lean 目录 | 211,642 个 `.lean` 文件（4.3G） | 核验页 stage log（`lean_files=211642`） |
| ERH 手稿 | 145 页《The extended Riemann hypothesis for Dedekind zeta functions》 | 核验页「What exactly is claimed」 |

### 独立核验结果（Rubinstein）

| 检查项 | 结果 | 来源 |
|--------|------|------|
| 核验范围 | 5 定理（RH/GRH/ERH + `dedekindZeta_criticalLine`）+ Hecke/Artin 2 定理 = 1083 模块（约 20 万行，仅 import Mathlib/Lean） | 核验页 |
| 编译 | 1083/1083 模块，0 错误（Lean v4.34.1，160 核 7min28s） | 核验页 stage log |
| 公理 | 五定理仅 `propext` / `Classical.choice` / `Quot.sound` | `#print axioms` 原始输出 |
| 内核重放 | 1083/1083 模块接受，0 拒绝（leanchecker） | 核验页 |
| comparator | `ExtendedRiemannHypothesis.json`、`HeckeArtin.json` 均「Your solution is okay!」 | 核验页 |
| 独立内核 | nanoda(60s) / con-ron(43s) / con-leche(94s) / Lean kernel(601s) / paranoid(705s) 全过 | 核验页 |
| lean4lean(Lean 4.34) | 重放 820,536 声明，55min，exit 0 | 核验页 |
| 导出 | 25,802,371 行 / 1.4GB / sha256 `b24ae313…` | 核验页 |
| Mathlib 锁定 | `d13f23b723b8a846827a245b89c10fc7d3f11612` | 核验页 |
| 核验机器 | university compute server（160 核 / 754GB） | 核验页（非本项目机器） |

## 核实过程

### 1. commit 核实 ✓

GitHub API `repos/openai/math/commits/0a7d702` 实测返回完整 SHA `0a7d702ba75db81ba09de7600adeefcd637588c1`，commit message 为「Merge pull request #8 from openai/codex/update-12-12 · Add December 12 mathematics manuscripts and Lean formalizations」，committer 时间 2026-12-12T17:28:30Z，与核验页 stage log 的 `commit=0a7d702b… date=2026-12-12T09:28:30-08:00` 完全一致。

### 2. 文件树核实 ✓

下载 commit 0a7d702 的递归文件树（18MB），实测确认：

- `lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean` 存在（ERH/RH/GRH 陈述 challenge）；
- `lean/ComparatorChallenges/ClassicalABC.lean`、`EffectiveABC.lean`、`SharpHigherABC.lean` 三个 abc challenge 存在；
- ComparatorChallenges 目录下有数百个 challenge 文件（`AbhyankarSathaye`、`ArtinCAT0`… 按字母序排布），印证核验页「several hundred results」之说。

### 3. 核验结论逐条回核 ✓

Rubinstein 核验页以原始 stage log（UTC 时间戳逐条）记录全流程：clone（20:49）→ 工具编译 → 1083 模块 workspace 复制（sha256 与 clone 相等）→ 编译 0 错误（21:01）→ `#print axioms` 仅 3 公理（21:01）→ 内核重放 1083/1083（21:16）→ 导出 6 定理（21:16）→ 5 检查器并行（21:16-21:18）→ comparator 两 challenge 通过（21:21/21:32）→ lean4lean 重放 820,536 声明 exit 0（22:17）。关键数字全部落于日志原文，无二手转述。

## 判定

动态核心事实经 GitHub API + 文件树 + 核验页 stage log 三层原始来源核实**属实**，所有数字均为实测值（无需「未经核实」标注）：

1. OpenAI 12-12 在 openai/math（commit `0a7d702`）发布 ERH 手稿 + Lean 4 形式化属实；
2. Rubinstein 独立核验 ERH 部分：1083 模块编译 0 错误、仅 3 标准公理、内核重放 + 5 检查器 + lean4lean 全过，属实；
3. 核验结论精确边界为「ERH 定理在 Lean 中由三标准公理得证」，条件于 **Lean 内核 soundness + Mathlib 定义名副其实**（核验页原话「Reading the statements is a human task」）。

**关键边界（如实保留）：** Rubinstein 核验**仅覆盖 ERH 部分（1083 模块）**，abc 猜想（ClassicalABC/EffectiveABC/SharpHigherABC）及仓库其余数百结果**不在核验范围**；核验页明言「It would say nothing about the other results in the repository」。abc 证明模块（Zenodo 记录称定理 `OAI.NumberTheory.ABC.abc…`）本站未展开逐模块核实。

本站对 ERH 证明的**数学正确性不背书**：机器检查通过 ≠ 定义层名副其实，此与 Alpöge×Claude 证明的「定义层质疑」同属一类需人读陈述的问题。

## 与 RH/VERIFY 的关系

OpenAI 的 ERH 证明与 Alpöge×Claude 的 RH/GRH 证明是**不同来源、不同仓库**的两套独立形式化，但针对同一猜想家族（黎曼猜想 / 广义黎曼猜想 / 扩展黎曼假设）。核验方法论**同构**——「锁定陈述（comparator challenge）→ 限制公理（`#print axioms` 仅 3 公理）→ 多内核交叉重放（nanoda/con-ron/con-leche/leanchecker/paranoid/lean4lean）」——与本项目核验 RH 证明所用「断网沙盒复现 + PrintAxioms 仅 3 公理 + 多检查器交叉重放」完全一致。核验页同样强调「机器只能确认『证明推出这些陈述』，『陈述是否名副其实』是人工任务」，这正落在本项目「定义层验证」的立足点上，可作旁证参考。
