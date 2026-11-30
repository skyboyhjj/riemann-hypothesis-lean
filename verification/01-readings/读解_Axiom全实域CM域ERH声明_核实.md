# 读解：Axiom 全实域 / CM 域 ERH 声明核实

> 核实对象：news.html 2026-11-29 收录的 Axiom ERH 声明（自动化任务新增）
> 核实方式：clone 仓库 + 数行数 + 读 `external.lean` / `README.md`
> 核实日期：2026-11-30

## 锁定锚点

- 仓库：https://github.com/AxiomMath/erh-totally-real
- commit：`c578e9b1b80b7d649bde82eb8f0ff02d176ae301`（main，2026-11-29 创建）
- GitHub 描述：`conditional on three published theorems`

## 核实结论

### 1. 「3 条已发表定理作公理引入」—— 证实 ✓

`external.lean` 是仓库唯一声明公理的文件，恰好 3 条 `axiom`：

| axiom | 出处 | 定理 |
|-------|------|------|
| `External.averagedColmez` | Yuan–Zhang, *On the averaged Colmez conjecture*, Ann. Math. 187 (2018) | Thm 1.1 |
| `External.dkswDyadicUnits` | Dasgupta–Kakde–Silliman–Wang, *The Brumer–Stark conjecture over Z*, arXiv:2310.16399v1 | Thm 1.1 |
| `External.dasguptaKakde` | Dasgupta–Kakde, *On the Brumer–Stark conjecture*, Ann. Math. 197 (2023) | Thm 1.3 |

每条 axiom 旁附精确出处（期刊 / 卷 / 页 / 定理号 / DOI）+ Lean 特化说明。README 明确「The repository does not prove the cited theorems」——**条件证明，非无条件证明**。

### 2. 「+ 3 条标准公理」—— 证实 ✓

README 明确：每个公共定理依赖上述 3 条 axiom + `propext` / `Classical.choice` / `Quot.sound`，**别无其他**。

### 3. 「约 133 万行」—— 修正 ⚠

clone 后实测：

- `.lean` 文件：2,613 个
- 总行数：**1,240,420 行（约 124 万行）**

新闻原文「约 133 万行」偏高约 7%（约 9 万行），已修正为「约 124 万行」。

## 判定

新闻实质内容（3 条已发表定理作公理 + 3 条标准公理 + 条件证明）**准确**；行数数字需修正（133 万 → 124 万）。

## 与 RH/VERIFY 的关系

这是继 Alpöge×Claude（RH/GRH）之后又一份 Lean 形式化声明，但「公理依赖」性质不同：

| | Alpöge×Claude | Axiom ERH |
|---|---|---|
| 额外公理 | **0**（仅 3 标准公理） | **3**（已发表定理作公理） |
| 性质 | 无条件 | 条件证明 |

本站仅收录为「待独立认证」动态，不背书。
