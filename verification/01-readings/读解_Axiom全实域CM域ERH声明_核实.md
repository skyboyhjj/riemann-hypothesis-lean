# 读解：Axiom 两项 Lean 结果（ERH + Ramanujan–Petersson）核实

> 核实对象：news.html 2026-11-29 收录的 Axiom 两项 Lean 4 结果（自动化任务新增）
> 核实方式：clone 仓库 + 数行数 + 读 `external.lean` / `README.md`
> 核实日期：2026-11-30

## 锁定锚点

| 仓库 | commit |
|------|--------|
| [erh-totally-real](https://github.com/AxiomMath/erh-totally-real) | `c578e9b1b80b7d649bde82eb8f0ff02d176ae301` |
| [RamanujanPetersson](https://github.com/AxiomMath/RamanujanPetersson) | `dd91d581966c5c49e9b1221afe2530e326718dba` |

## 两项结果对照

| | ① ERH | ② Ramanujan–Petersson |
|---|---|---|
| 仓库 | erh-totally-real | RamanujanPetersson |
| 行数 | 124 万（2,613 文件） | 19.7 万（1,261 文件） |
| 显式公理 | 3 条（已发表定理） | 0 条 |
| 主定理 | 全实域 + CM 域 ERH | Deligne R-P（weight k≥2） |

## 核实结论

### ① ERH：3 条已发表定理作公理 —— 证实 ✓

`external.lean` 是唯一声明公理的文件，恰好 3 条 `axiom`：

| axiom | 出处 | 定理 |
|-------|------|------|
| `External.averagedColmez` | Yuan–Zhang, *On the averaged Colmez conjecture*, Ann. Math. 187 (2018) | Thm 1.1 |
| `External.dkswDyadicUnits` | Dasgupta–Kakde–Silliman–Wang, *The Brumer–Stark conjecture over Z*, arXiv:2310.16399v1 | Thm 1.1 |
| `External.dasguptaKakde` | Dasgupta–Kakde, *On the Brumer–Stark conjecture*, Ann. Math. 197 (2023) | Thm 1.3 |

+ 3 条标准公理（`propext` / `Classical.choice` / `Quot.sound`），README 明示「does not prove the cited theorems」——**条件证明**。

### ② Ramanujan–Petersson：0 条显式公理 —— 证实 ✓

全仓库 grep `axiom` 无声明。主定理是 Deligne 定理的 Lean 形式化：`|a_p| ≤ 2 p^((k-1)/2)`（Γ₀(N)/Γ₁(N) 两种）。依赖 Mathlib + Stacks + TauCeti；**Stacks 未核实**，若其引入公理则「0 条」仅指本仓库、不覆盖依赖链。

### 行数修正

- ERH：新闻「约 133 万」→ 实测 **124 万**（2,613 文件）
- R-P：实测 **19.7 万**（1,261 文件）

## 判定

新闻实质内容（两项结果 + 公理性质）经核实准确；行数需修正；措辞已拆清两项并分列公理性质。

## 与 RH/VERIFY 的关系

| | Alpöge×Claude | Axiom ERH | Axiom R-P |
|---|---|---|---|
| 额外公理 | 0 | 3（已发表定理） | 0（本仓库） |
| 性质 | 无条件 | 条件证明 | 无显式公理 |

本站仅收录为「待独立认证」动态，不背书。
