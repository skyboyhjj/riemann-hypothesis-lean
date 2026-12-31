# 读解：匿名仓库 constantterm/gln 声称 Lean 证得 GL(n) 数域 Langlands 互反律

> 对象：GitHub 仓库 `constantterm/gln`（署名仅「anonymous」）+ MIT Andrew Sutherland 独立核验页
> 仓库 URL：https://github.com/constantterm/gln
> 核验页 URL：https://math.mit.edu/~drew/gln/
> 发布：2026-12-29（repo 建 06:10 UTC，main 推送 06:49 UTC）
> 读解日期：2026-12-31 · 核实方式：`git clone --depth 1` + 数 .lean 行 + grep axiom/constant + 解析 comparator.json + `git ls-remote` + GitHub API

## §0 定性 + 一句话结论

**体裁**：一个**匿名**（README 只写 "anonymous"）、**无论文无作者**的 GitHub 仓库，声称以 Lean 4 形式化证得 GL(n)/数域上的 Langlands 互反律、Ramanujan–Selberg、λ=1/4 Maass 形式代数性、grand Riemann/Riemann、motives 自守性、Fontaine–Mazur 等一大批结果，以「challenge」形式公开（comparator.json 命名 3,858 条定理，Challenge.lean 用 `sorry` 占位，解法在 `Results.All`）。MIT 的 Sutherland 已在隔离机上做八项核验，6/8 通过、2 无结论、无一拒绝——但核验只坐实「这些定理在三条标准公理下可证」，**定义是否名副其实无人通读**。

**一句话**：匿名仓库 `constantterm/gln`（129,497 个 .lean 文件 / 18,202,147 行、0 条自定义公理、comparator.json 命名 3,858 条定理）声称证得 Langlands 互反律等；Sutherland 八内核核验 6/8 通过、无一拒绝，但 37,779 行自定义定义「是否名副其实」无人读过，属「机器验证通过 ≠ 数学定论」的最新案例。

## §1 锁定锚点

| 项 | 值 | 核实 |
| :-- | :-- | :-- |
| 仓库 | `constantterm/gln` | ✓ GitHub API |
| 创建 / 推送 | 2026-12-29T06:10:22Z / 06:49:31Z | ✓ GitHub API |
| 默认分支 | main | ✓ GitHub API |
| license | Apache-2.0 | ✓ GitHub API |
| stars / forks / issues | 2537 / 522 / 242（抓取时） | ✓ GitHub API |
| commit 结构 | 2 个：`2e2c0bfdd88e`（"Lean sources..."）+ `9924a353`（"README"） | ✓ GitHub API commits |
| Sutherland 核验 commit | `2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474` | ✓ Sutherland 页 |
| lean-toolchain | `leanprover/lean4:v4.34.1` | ★ clone 实测 |
| 仓库 size | 370,287 KB（git 对象 ≈361 MB） | ✓ GitHub API |

## §2 独立核实过程（本次实际做的）

1. `git ls-remote` 确认仓库存在、main HEAD = `9924a353…`。
2. GitHub API 拉取仓库元数据（created/pushed/license/stars/forks/size）与 commits 列表，坐实「2 commit」结构。
3. `git clone --depth 1` 到临时目录，`git ls-files '*.lean'` + 逐行计数：
   - .lean 文件数 = **129,497**（总 tracked 129,503，6 个非 .lean：LICENSE/README.md/comparator.json/lake-manifest.json/lakefile.toml/lean-toolchain）
   - .lean 总行数 = **18,202,147**（Python 与 PowerShell 双法交叉一致）
4. `git grep -n -E '^\s*axiom\b'` / `^\s*constant\b`：**axiom 0 条、constant 0 条**（命中的 21 处 `constant` 均为标识符/字段名，非声明）。
5. 解析 `comparator.json`：`theorem_names` 共 **3,858**（`Results.*` 29 + 辅助 3,829），`challenge_module=Challenge`、`solution_module=Results.All`。
6. 读 README.md 全文：署名 anonymous、日期 `12/25/66–12/25/26`、主张清单。
7. WebFetch Sutherland 核验页（math.mit.edu/~drew/gln/）原始全文，核对 5/8→6/8 状态与边界声明。

## §3 数字核实表

| 说法 | 值 | 分级 | 依据 |
| :-- | :-- | :-- | :-- |
| .lean 文件数 | 129,497 | ★ clone 实测 | Sutherland 页 129,496（差 +1，计数口径） |
| .lean 总行数 | 18,202,147 | ★ clone 实测 | Sutherland 页 18,164,373（差 +0.21%，尾换行口径） |
| 自定义公理 | 0（axiom 0 / constant 0） | ★ clone grep 实测 | — |
| comparator 定理数 | 3,858（29 Results + 3,829 辅助） | ★ 解析 comparator.json 实测 | 与 Sutherland 页一致 |
| lean-toolchain | v4.34.1 | ★ clone 实测 | — |
| 定义行数 | 37,779（自定义定义） | ◐ Sutherland 页自报 | 未独立复算 |
| 核验状态 | 5/8（12-29 15:31Z）→ 6/8（comparator 12-30 13:01Z 通过） | ◐ Sutherland 页 + 后续报道 | 页仍停 5/8，6/8 据 traictory |
| 导出规模 | 99.7 GB / 1,714,615,667 行 / 2,314,919 声明 | ◐ 报道自报 | 未下载导出 |

## §4 边界（必须保留）

1. **定义层未通读**：Sutherland 核验页明示「the challenge defines everything its statements use on top of Mathlib, in 37,779 lines」——八项检查只回答「这些语句在三条标准公理下可证」，**不回答「定义是否名副其实」**。一个 37,779 行的「同名异义」定义层同样能通过全部检查。
2. **匿名、无论文无作者**：README 署名仅 "anonymous"，仓库 2 commit、无 paper、无机构。OfficeChai 实测其与 Alpöge 12 月发布约共享 5,150 文件（约 4%），只说明「共享代码」非「同作者」；Alpöge 未认领。
3. **核验状态口径**：Sutherland 页本身「last updated 2026-12-29 15:31 UTC」仍记 5/8（1 running），「6/8」来自 12-31 的 traictory 复盘（comparator 12-30 13:01 UTC 出 "Your solution is okay!"）。两数字分别标注来源。
4. **行数口径差异**：本站 129,497 / 18,202,147 vs Sutherland 页 129,496 / 18,164,373，差 +1 文件 / +0.21%，属计数口径（尾换行、构建态），非实质差异，两者并列标注。
5. **非 RH 主线**：本仓库是**新匿名仓库**，非 `riemann-hypothesis-lean`、非 Alpöge×Claude 主线；其「grand Riemann/Riemann」主张是自报清单之一，与本站复现对象不同。本条仅作「Lean 社区重要事件」记录，不并入主线定论。

## §5 判定

| 结论 | 分级 |
| :-- | :-- |
| 仓库存在、2 commit、license、工具链 v4.34.1 | ★ 独立坐实 |
| 129,497 文件 / 18,202,147 行 / 0 公理 / 3,858 定理 | ★ clone + grep + JSON 实测 |
| 6/8 核验通过、无一拒绝 | ◐ Sutherland 页（5/8）+ 后续报道（6/8） |
| 「证明成立」=「定义名副其实」 | ✗ 未坐实，37,779 行定义无人通读 |

## §6 与 RH/VERIFY 的关系

- **同构的核心关切**：本案是「内核接受 ≠ 定义名副其实」的又一极端案例，与本站「定义层验证」的立足点完全同构；Sutherland 本人把「是否名副其实」列为核验不覆盖的盲区，是对本站长期主张的第三方呼应。
- **不并入主线**：此为独立匿名仓库，非 11-20 主线 RH/GRH 证明，不改变本站既有定论。
- **规模/公理口径旁证**：0 自定义公理、仅三条标准公理、lean-toolchain v4.34.1，再次印证「三公理 + 定义层」是当前 AI 形式化的公共结构。
