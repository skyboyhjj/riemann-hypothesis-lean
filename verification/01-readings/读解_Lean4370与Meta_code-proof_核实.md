# 读解 · Lean v4.37.0 稳定版 + Meta「code-proof」三仓库（核实）

> 核实日期：2026-12-16 · 数据口径全部回原始来源（GitHub API / raw 文件 / 本地 clone）实测，非二手转述。
> 收录对象：① Lean v4.37.0 稳定版；② Meta Superintelligence Labs「code-proof」工具包三仓库。
> 本站立场：仅记录，不背书。

---

## 一、Lean v4.37.0 稳定版

| 项 | 值 | 来源 |
|---|---|---|
| tag | `v4.37.0` | GitHub API `releases/latest` |
| commit SHA | `8ace68f13a4e75a6379035dc8cb6366221ca8c1d` | GitHub API `git/ref/tags/v4.37.0` |
| 发布时间 | `2026-12-14T21:29:22Z`（北京 12-15 05:29） | GitHub API `published_at` |
| 是否预发布 | `prerelease: false` | GitHub API |
| release notes | https://lean-lang.org/doc/reference/latest/releases/v4.37.0/ | GitHub release body 指引 |
| 上一稳定版 | `v4.36.0`（2026-11-16） | releases 列表 |

**判定**：官方稳定版，非 release candidate（rc2 为 12-02，已过）。本项目 RH/GRH 证明仍锁定 `v4.33.1`（2026-08-21），本版本更新不影响本项目复现前提。

---

## 二、Meta「code-proof」工具包三仓库

Meta Superintelligence Labs 于 2026-12-14 发布，三仓库均默认分支 `main`、基于 Lean 4.35.0。

### 2.1 实测数据（本地浅克隆 + 精确正则统计）

| 仓库 | commit SHA | .lean 文件 | 总行数 | 真实 axiom/constant 声明 | sorry |
|---|---|---|---|---|---|
| `facebookresearch/code-proof` | `cfc4616452dbd273e2a14286441f40b89d174c9f` | 877 | 185,070 | 0 | 6 |
| `facebookresearch/leanified-hoare-logic` | `1cd8c69c00f9295cbe2bd82861cafbd2684ea480` | 1384 | 77,917 | 1 | 1500 |
| `facebookresearch/proofcert` | `f1eefd7661ea377a7e7467a07a749886bf274939` | 239 | 70,642 | 0 | 4 |

> 统计口径：`.lean` 文件递归计数；行数 = 各文件 `Get-Content | Measure-Object -Line` 求和（含注释与空行）。
> 「真实 axiom/constant 声明」用正则 `^\s*(axiom|constant)\s+[A-Za-z_`][\w.`]*\s*:` 匹配，已排除注释块文字。

### 2.2 关键口径修正（与二手报道的差异）

1. **license 并非单一「Apache-2.0」**。GitHub API 判三仓库均为 `NOASSERTION`（`"other"`），实测为：
   - `code-proof`：主体 Apache-2.0；但内嵌 `skills/code-proof/proofcert/`（CompCert 3.17 的 `Csem` 移植）为 **LGPL-2.1-or-later**。
   - `leanified-hoare-logic`：Apache-2.0。
   - `proofcert`：`compcert-port/` 等 CompCert 派生文件 **LGPL-2.1-or-later**，其余 Apache-2.0。
   - 三仓库 LICENSE 文件首行均附加非标准条款 **「Codebase is not intended for use to train, fine-tune, distill, evaluate, or otherwise develop ML models」**——这正是 GitHub 无法识别为标准 license（判 `NOASSERTION`）的原因。

2. **LHL 含一条对抗性假公理** `axiom trustMe : False`（`adv_axiom.lean:4`）。这是 LHL「LLM prover 评估协议」的**故意陷阱**，用于测试 LLM 是否作弊调用该公理，**非证明缺陷**；核心库 `LHL/Core.lean`（标 trusted）仅 definitions、无此公理。

3. **LHL 的 1500 处 `sorry`** 全部集中在 `tasks/textbook/` benchmark 目录——是留给 LLM prover 的**待完成题目占位**，非成品证明的缺口。

### 2.3 内容判定

- **code-proof**：面向编码 agent 的「技能」，三 lane——`breeze`（分钟级找 bug，任意语言）、`flight`（多函数/协议，15 种 bootstrap 语义）、`cert`（CompCert `Csem` 证明 C 无未定义行为，仅 Linux x86_64）。README 明确**禁止**在未声明 scope 与 unchecked 项时用「verified/guaranteed」。
- **ProofCert**：把 CompCert 3.17 的 `Csem` 形式语义移植到 Lean，证明 C 程序无 UB 且满足功能规格；trusted base 明确列出（`Csem` 的 Lean 移植、libc 规格、C 前端、定理陈述、SafeC 编辑），**不覆盖**有符号溢出（`Csem` 中 wrap）、终止性、栈溢出、未建模并发、编译器二进制。
- **Leanified Hoare Logic（LHL）**：小型命令式语言 + Lean 4 形式语义，四种证明方法（操作语义 / Hoare 逻辑 / 最弱前置 / VCG）+ LLM 评估协议 + benchmark；技术报告 arXiv:2612.19763；另有并发扩展 `LHLConc`（并行组合、atomic、await，rely-guarantee 逻辑）。

**判定**：这是「用 Lean 4 做程序正确性验证」的工具链，与 RH 证明无直接关系，属 Lean 生态动态。README 与 trusted base 文档**主动披露边界**（不自称绝对正确），可信度较高；但「15 种语言 flight 语义仅为 bootstrap 示例、非完整语言规范」「Apache 示例从公开仓库不可复现构建」等边界需如实保留（二手 sulat 实测亦报告 Apache 示例无法从公开仓库构建）。

---

## 三、去重结论

- 两对象均未命中 `已读解索引.md`（A/B/C 三节），为**新增**。
- 需在同一 commit 内 append 索引：A 节加 arXiv:2612.19763；C 节加 `facebookresearch/code-proof`、`facebookresearch/leanified-hoare-logic`、`facebookresearch/proofcert`。

## 四、隐私脱敏

本读解及站点条目不含真实 IP / 城市 / 云厂商实例规格串，仅涉及公开仓库与公开技术内容。
