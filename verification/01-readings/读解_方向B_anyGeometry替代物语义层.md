# 读解：短版 New/ 是否存在 anyGeometry 的替代物（方向 B · 语义层）

> 归档日期：2026-11-29 · 对象：lsernau/grh-lean 的 `grh/src/New/`（重写版核心证明层）
> 对应：文献表 §6 第 7 缺口 + §4.3 第一个待跟踪问题——「短版删掉 `anyGeometry` 后，原版『几何谓词 Γ』这一环由什么承担」
> 方法：Grep 字面层 + 读 `New/Reduction/Data/`、`New/UpperBound/Objects/` 数据结构 + import 图 + 调用点实测

---

## 一、结论先行

**短版不存在 `anyGeometry` 的「替代物」——既没有另一个恒真占位，也没有等价物。** 短版的重写方式是：**删除原版「几何谓词 Γ + 成员判定 OAt」这一整套抽象层，让真实几何论证（Shimura 均匀化 / étale 上同调 / Galois 表示 / Kisin 模）以 `Lib` 定理的形式直接进入 `New/` 证明链，并被实质调用。**

因此，原版「几何谓词被恒真 `anyGeometry` 掏空、真实几何 `IsGeoOf` 从不进链」这一**定义层缺口，在短版的 `New/` 这一层不成立**。方向 B 从「○ 字面已核 / 语义未做」升级为「★ 语义层已核」。

---

## 二、四层证据

### 2.1 字面层：0 次（连误匹配都排除）

对 `grh/src/New/` 全量 Grep `anyGeometry | IsGeoOf | geoOf | HasTrueSurf | GeoP | GeoCl | geoCl | Lam3 | LamAre | OAt | oAt`：

**0 命中。** 对 `grh/src/`（全仓库）同式 Grep 得 58 处，逐条核对，**全部是子串巧合**，与几何谓词无关：

| 命中来源 | 实际内容 |
|---|---|
| `Lib/Adelic/Reduction/MinkowskiTheorems.lean`、`FiniteVolume.lean`（48 处） | `twoAtInfinity E`——「无穷远取值 2、有限处取值 1」的 idele，命中 `...AtIn...` 里的 `AtI`/`oAt` |
| `Lib/DiscreteSeries/Holomorphic/PeaksAwayFromCusp.lean`、`Lib/CM/Sigma/Basic.lean`（4 处） | `IsZeroAtImInfty`——「在无穷远为 0」，命中 `...AtIm...` |
| `Lib/SiegelWeil/Formula/WeilRange.lean`（6 处） | 同上 `twoAtInfinity` |

**结论（★ 严格）**：短版 `New/` 里原版几何谓词抽象层的全部符号 `anyGeometry / IsGeoOf / geoOf / GeoP / GeoCl / Lam3 / LamAre / OAt / oAt` 均为 **0 次**，无一遗漏。

### 2.2 数据结构层：无「几何谓词」参数位（★ 严格）

读 `New/Reduction/Data/AdmissibleData.lean`（`New.Data` 定义）与 `New/UpperBound/Objects/Parameters.lean`（`New.Data.GridIndex / gridParam / gridSigns` 定义）：

- `New.Data` 随长度 x 增长的对象是：scales（x, x₁, b）、ranks（m, r, k, t）、field `E = K(ζ)`、a-places / b-places、weights（`D.liftWeight`、`D.targetParameter`）、三素数（p₀, p₁, N）。
- 对象是**直接的代数对象**：`D.targetForms`（U(Y₀) 上的 good form）、`D.SourceForm`（U(X₀) 上的代数模形式）、`D.RowIndex` / `D.GridIndex` / `D.gridParam`（谱参数，Harish-Chandra 参数）。

**短版没有任何「几何谓词 Γ」这样的参数位**——对象不是「带几何谓词参数的成员结构」（原版 `OAt Γ`），而是「厄米空间 + 代数模形式 + theta lift 链 + 谱参数」的直接构造。

### 2.3 几何论证进链：被 `New/` 实质 import + 调用（★ 严格）

`New/` 大量 import `Lib` 的几何/算术几何模块，共 42 处，举其要者：

| Lib 模块 | 数学内容 | 被 New/ import 的例证 |
|---|---|---|
| `Lib.Shimura.HeckeTower.HeckeData` | Shimura Hecke 塔 | `New/UpperBound/Objects/LiftChains`、`New/Spanning/Unfolding/BesselLevelStructure` |
| `Lib.Shimura.Uniformisation.HolomorphicFamilies` | Shimura 均匀化全纯族 | `New/Spanning/SecondMoment/FewTranslates`、`New/Derivatives/Vacuum/TightFrames`、`New/Appendix/DiscreteSeries/StationaryPosition` |
| `Lib.Cohomology.Etale.Basic` | étale 上同调 | `New/Spanning/Frames/RealBandLimits`、`New/Derivatives/Divisibility/NullFrames` |
| `Lib.GaloisRep.Main.*`、`Lib.GaloisRep.TaylorWiles`、`Lib.GaloisRep.LocalGlobal.*` | Galois 表示 + Taylor–Wiles | `New/Congruences/Selmer/*`、`New/Congruences/GaloisRepresentations/*`、`New/Congruences/FirstOrder/*`、`New/Congruences/LocalLoss/*` |
| `Lib.SiegelWeil.*` | Siegel–Weil / Rallis 公式 | `New/Spanning/*`、`New/OneLift/*`、`New/Determinant/Exchange/*` |
| `Lib.CM.*` | CM 理论 / Chowla–Selberg | `New/Derivatives/*` |
| `Lib.PadicComparison.*` | p-adic 比较 / Kisin 模 | `New/Congruences/Lifting/*` |

**关键：这些几何定理被实质调用，不是「定义后不用」**（实测调用点）：

- `frame_theorem`（Kisin 模 frame theorem，p-adic Hodge 桥梁）：在 `New/Congruences/Lifting/LongGap.lean:248`、`ExponentLattices.lean:682/703/728/744`、`CupProductBound.lean:548/1074` 等 **10+ 处**被引用（如 `frame_theorem.tau_pow_smul_mem_kisinAinf`）。
- `sphericalCompat_std`（Galois 表示的局部–整体兼容，自守↔几何的桥梁定理）：在 `New/Congruences/GaloisRepresentations/AttachedRepresentations.lean:689`、`RowsFromEigensystems.lean:522`、`New/Congruences/FirstOrder/HeckeStrings.lean:301` **3 处**被引用。

这两条正是原版 `IsGeoOf`（「几何实现 + 忠实 Reads」）想表达却**从未兑现**的「自守 L = 几何 L」桥梁——短版里它以**真实定理**（`sphericalCompat_std` / `frame_theorem`）的形式存在并被证明链使用。

### 2.4 Lib 字面干净（★ 严格）

对 `grh/src/Lib/` 全量 Grep `\b(sorry|admit|axiom|unsafe|native_decide)\b`：**19 处，逐条核对全部是误匹配**：

- `admit` → 英文「容许」（`a, b admit an idempotent e`、`admit dévissage`），非 Lean `admit`；
- `axiom` → 注释里的数学术语「公理」（`Every axiom is an equality of morphisms`、`Each ring map axiom`、`They add no axiom`），非 Lean `axiom` 关键字；
- `unsafe` → 无真命中；
- `sorry` / `native_decide` → **0 命中**。

即 Lib 的几何定理（Shimura / Cohomology / GaloisRep / PadicComparison）**字面层无占位**。

---

## 三、与原版对照

| 维度 | 原版 riemann-hypothesis-lean | 短版 grh-lean |
|---|---|---|
| 几何谓词抽象 | 有：`GeoP` / `geoOf` / `anyGeometry` / `IsGeoOf` / `HasTrueSurf` | **无**（整套删除） |
| 成员判定结构 | `OAt Γ`（带几何谓词参数 Γ） | **无**（对象直接是代数模形式） |
| 几何成分如何填 | `anyGeometry = fun _ _ _ => True` 恒真填充，`IsGeoOf` 从不进链 | 真实几何定理（Shimura/cohomology/GaloisRep/Kisin）直接进链 |
| 自守↔几何桥梁 | `oAt_geoOf` 定义了 `IsGeoOf` 为独立假设，但**全 src 无 `Lam3 → IsGeoOf` 桥接定理**，从不兑现 | `sphericalCompat_std`（局部整体兼容）、`frame_theorem`（Kisin 模）**真实存在且被调用** |
| 定义层结论 | ⚠️ 几何实现 + 成员级算术赋值被恒真掏空（倾向 B） | ✅ 在 `New/` 层无几何占位，真实几何论证进链 |

**一句话**：原版用「恒真几何谓词」把几何成分掏空；短版把这个谓词连同它的参数位一起删掉，改成直接构造几何对象（theta lift / Shimura / cohomology / Galois 表示）。

---

## 四、结论分级

| 结论 | 级别 |
|---|---|
| `New/` 字面 0 次 anyGeometry 系符号（58 处命中全为子串巧合） | ★ 严格 |
| `New.Data` 无「几何谓词 Γ」参数位 | ★ 严格（读定义） |
| 几何论证（Shimura/cohomology/GaloisRep/Kisin）被 `New/` import 且实质调用 | ★ 严格（import 图 + 调用点实测） |
| Lib 几何模块字面 0 占位（19 处全为误匹配） | ★ 严格 |
| 「短版不存在任何几何占位替代物，真实几何论证进链」 | ★半（上四层支撑，但 Lib 285k 行几何定理的**语义层名副其实性**未逐行审） |

---

## 五、边界（诚实标注）

方向 B 回答的是「`New/` 里是否存在 `anyGeometry` 的替代物」——答案是**否**，且短版不是「换个占位」，而是「删抽象、真几何进链」。

**未覆盖（留待后续）**：`Lib` 285k 行里那些几何定理**本身**的定义是否「名副其实」（即是否也存在类似原版 `IsGeoOf` 被恒真/退化填充的情况）。本读解只确认了：

1. Lib 字面层 0 占位（`sorry`/`axiom`/`unsafe`/`native_decide` 全 0）；
2. 这些几何定理被 `New/` **实质调用**（排除「定义后不用」的占位嫌疑）。

但「Shimura 均匀化 / étale 上同调 / Galois 表示 / Kisin 模这些 `Lib` 定理的**数学内容**是否真的实现了它们声称的几何」——这需要逐行读 `Lib/Shimura`、`Lib/Cohomology`、`Lib/GaloisRep`、`Lib/PadicComparison`，是比方向 B 更深的一层（可列为「方向 D」）。

---

## 六、对文献表 §6 第 7 缺口的落账

- §6 第 7 缺口「`New/` 里是否存在 `anyGeometry` 的替代物」：**已核 → 无替代物，重构掉了几何谓词抽象层，真实几何论证直接进链**。
- §4.3 第一个待跟踪问题「真实几何那一环是否真有桥接」：**短版有桥接**（`sphericalCompat_std` + `frame_theorem` 真实进链），但「桥接定理本身是否名副其实」移到 Lib 层（方向 D）。
