# 危险 token 扫描结果（方向 B）

> 2026-11-28 · IP121 · 目标 `grh-compact/src/New` · 脚本 `scan_danger_tokens.sh`

## 结果

| token | 整词命中 | 说明 |
|---|---|---|
| `sorry` | **0** | 无占位 |
| `admit` | **0**（关键字） | 全 src 另 3 处 "admit" 均在 `Lib/` 英文注释里（"admit an idempotent" / "admit dévissage"），非关键字 |
| `axiom` | **0** | 无新增公理 |
| `unsafe` | **0** | 无不安全原语 |
| `native_decide` | **0** | 无原生命令 |
| `run_cmd` | **0** | 无运行外部命令 |

## 统计

- `New/` 模块数：219
- `New/` 总行数：34,948

## 结论

**`New/` 无隐式占位（字面层）。** 新的核心目录（219 模块）没有用 `sorry`/`admit`/`axiom`/恒真占位兜底。

- 字面层（本次）：○ → ◐ 已核。
- 语义层（`#print axioms` 只查「依赖了哪些公理」，不查「定义是否名副其实」）：**未做**，留待方向 C。
