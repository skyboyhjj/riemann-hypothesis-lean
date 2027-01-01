# 读解：OpenAI 2026-12-31 追加 55 篇手稿（family 388–391）实测核实

> 对象：GitHub 仓库 `openai/math`（OpenAI 内部未公开模型产出的数学手稿 + Lean 形式化）
> 仓库 URL：https://github.com/openai/math
> 锁定 commit：`a2bbc6fd79ca59f967fa6599169d1e688ca75185`（main）
> 事件日期：2026-12-31（history.md「December 31, 2026」四个新 family）
> 读解日期：2027-01-01 · 核实方式：`git ls-remote` 锁 SHA → `git clone --depth 1 --filter=blob:none --no-checkout` + `sparse-checkout set lean` → 逐目录计 .lean 文件数与行数 → `git grep` 扫 axiom/sorry/admit/native_decide/opaque → 读 README / history.md / CONTENTS.md / lean/docs/{389,390}.md / ComparatorChallenges 与 Carta 源码
> 触发来源：腾讯元宝二手综述《OpenAI 发布 55 篇重磅科学论文》（`yb.tencent.com` 分享页，无任何原始引用），本站不采该页为源，一切数字回一手仓库实测

## §0 定性 + 一句话结论

**体裁**：一个由**未公开名称的内部模型**批量产出的数学手稿集合 + 配套单一巨型 Lean 4 形式化库；以「manuscript + comparator challenge」形式公开，OpenAI 自述其为「raw research data，而非 polished academic papers」，并**明确把功劳、优先权、并行工作的裁定权让给数学界**。

**一句话**：12-31 追加的 55 篇 = family 388（无外力 NS 爆破 5 篇）+ 389（算术张量曲线，GRH/朗兰兹 39 篇 = 29 主 + 10 伴）+ 390（真空宇宙审查失效 6 篇）+ 391（牛顿引力 N 体 5 篇），数字**全部一手可核**；全库 Lean 实测 **350,086 个 .lean 文件 / 65,756,208 行、0 条 axiom 声明、OAI 主库无一处证明体 sorry**；但**截至 2027-01-01 无任何独立第三方核验**，且 `CONTENTS.md` 手稿地图**缺 family 379–391 全部条目**，属「规模与数字可靠、结论待验、内部索引未同步」的状态。

## §1 锁定锚点

| 项 | 值 | 核实 |
| :-- | :-- | :-- |
| 仓库 | `openai/math` | ★ `git ls-remote` |
| main HEAD | `a2bbc6fd79ca59f967fa6599169d1e688ca75185` | ★ `git ls-remote` + `git rev-parse HEAD`（clone 后一致） |
| 抓取时间 | 2027-01-01（本地时区 Asia/Shanghai） | ★ 本次实测 |
| 克隆方式 | `--depth 1 --filter=blob:none --no-checkout` + cone sparse `lean` | ★ 避开 `preprints/` 内 823 个 PDF |
| `.git` 体积 | 897 MB（仅含 lean/ 所需 blob） | ★ `du -sh` |
| 目录结构 | 根 `README.md` / `CONTENTS.md` / `history.md` / `overview.pdf` / `preprints/` / `lean/` / `reasoning_traces/` | ★ 实测 |
| lean/ 结构 | `OAI/`（主库）+ `OAI.lean`（根聚合，932 行）+ `ComparatorChallenges/`（挑战语句） | ★ 实测 |
| 自述规模 | 821 manuscripts / 386 result families / ~42% top-line results formalized | ★ README + CONTENTS.md 头部同文；42% 未独立复算 |
| 生成方式 | 未公开内部模型，平均每结果 3 小时 ChatGPT Pro thinking compute，投喂约 4,000 个问题 | ★ README「How the results were produced」原文 |

## §2 独立核实过程（本次实际做的）

1. `git ls-remote` 取 main SHA，克隆后 `git rev-parse HEAD` 复核一致 → 排除「读的是漂移版本」。
2. blobless + sparse clone，只落地 `lean/`，避免下载 `preprints/` 的 823 个 PDF。
3. `find ... -name "*.lean" | wc -l` 与 `find ... -print0 | xargs -0 cat | wc -l` 分别计文件数与总行数；**首轮读数是在 checkout 未完成时取的，数值偏低（13,730 文件），已作废重测**，最终以「git 进程退出后」的读数为准。
4. `git grep` 全文扫 `^\s*axiom\s`、`\bsorry\b`、`\badmit\b`、`native_decide`、`^\s*opaque\s`，并逐条回读命中上下文，区分「Lean 关键字」与「英文散文同形词」。
5. 读 `history.md`「December 31, 2026」段逐条点数，与元宝的「55 篇 / 29+10」对齐。
6. 读算术张量曲线 `guide/README.md` 的 Pages 列，**逐篇相加**核对 19,125 页与最长篇 2,888 页。
7. 读 `lean/docs/389.md`、`390.md` 的 Comparator 表，核挑战条数。
8. 顺依赖链下钻：`ComparatorChallenges/GrandRiemannHypothesis.lean`（`sorry` 占位）→ `OAI/.../Langlands/Challenges/GrandRiemannHypothesis.lean`（真证明）→ `Carta.exists_autRH` → `Carta.autRH` → `AutRH.of_inputs` 的 7 项子输入。

## §3 数字核实表（对元宝综述逐条）

| 说法 | 一手证据 | 判定 |
| :-- | :-- | :-- |
| 12-31 发布 55 篇 | history.md 四个新 family 逐条点数：5+5+6+39 = **55** | ★ |
| 数论系列 29 主 + 10 配套 | guide 原文「The 29 numbered papers and 10 lettered companions」；逐条列出 VII.A/B、X.A、XV.A/B、XVI.A–D、XXVI.A 共 10 篇伴稿 | ★ |
| 总篇幅 19,125 页 | guide Pages 列 39 篇相加 = **19,125**（脚本复算一致） | ★ |
| 单篇最长 2,888 页 | XXVI《Integral Hecke actions and reciprocity over number fields》= 2,888 | ★ |
| 宇宙审查 family 390、6 篇 | history.md「family 390 … six papers」 | ★ |
| 四维真空、弱与强同时失效 | lean/docs/390.md「weak and strong cosmic censorship fail on the same open set of smooth, asymptotically flat vacuum data in four spacetime dimensions」 | ★ |
| 任意大曲率光照亮全天 | history.md「a black hole can form while light from arbitrarily large curvature still reaches the whole sky」 | ★ |
| Simon 猜想被推翻 / 6 体逃逸 | history.md「Paper I settles Simon's conjecture on almost-everywhere global motion… from six bodies on, and complete superlinear escape from five」 | ★ |
| 6 体存活概率 ⇔ 通用停机概率 | history.md「identifies the survival probability at time one with a universal halting probability」 | ★ |
| NS 无外力、5 篇、任意正黏度 | history.md「Robust blowup in unforced 3D Navier–Stokes… every positive viscosity」 | ★ |
| 无穷多稳定爆破剖面 | history.md「Paper V constructs infinitely many stable profiles」 | ★ |
| GRH + 广义 Ramanujan（GLₙ 酉尖表示） | history.md + lean/docs/389.md scope 同文 | ★（**OpenAI 自宣**） |
| 全局朗兰兹群 / 强 Artin / Hasse–Weil / Fontaine–Mazur / Bloch–Kato | history.md 逐项列出，与元宝四项一一对应 | ★（**OpenAI 自宣**） |
| 平均每问题约 3 小时 | README：*each **result** used three hours*，且模型被投喂约 4,000 问题后筛成 family/manuscript | ◐ 口径偏差（result ≠ problem） |
| 「大黎曼猜想是 1859 年黎曼猜想的高阶副本」 | GRH 是对所有自守 L-函数的推广，非 1859 命题的「高阶副本」 | ✗ 表述错 |
| Preskill 感慨「帮我们赢的居然是个 AI」 | 检索无任何一手出处（1997 赌约本体真实，Hawking 曾「技术性认输」） | 未确证 |
| 「斯坦福学者评价更接近 Deninger 最初的设想」 | 检索无出处；谈及「grand unifying synthesis」者为**康奈尔** Strogatz，非斯坦福，且未提 Deninger | ✗ 疑误 attribution |
| FrontierMath 负责人宣布 | 检索无出处 | 未确证 |
| 1950 年起悬置的着色谜题、答案 7 | 不在 12-31 四个 family 内，未定位到具体 family | 未确证 |

## §4 Lean 库实测规模

| 目录 | .lean 文件数 | 总行数 | 备注 |
| :-- | --: | --: | :-- |
| `lean/`（全库） | **350,086** | **65,756,208** | SHA `a2bbc6fd` 实测 |
| ├ `lean/OAI/`（主库） | 349,319 | 65,585,476 | 证明主体 |
| ├ `lean/ComparatorChallenges/` | 764 | 169,001 | 挑战语句（含 505 个带 `sorry` 缺口的挑战文件） |
| └ 其他根级 | 3 | — | `OAI.lean` 等 |
| `OAI/NumberTheory/Langlands/`（对应 family 389） | 63,741 | 7,218,349 | 单目录占全库 18.2% 文件 / 11.0% 行 |
| `OAI/MathematicalPhysics/VacuumCollapse/`（对应 390） | 19,521 | 9,774,628 | 14.9% 行 |
| `OAI/MathematicalPhysics/NavierStokes/`（对应 388） | 4,425 | 1,658,494 | — |
| `OAI/MathematicalPhysics/NewtonianGravity/`（对应 391） | 1,428 | 784,296 | — |
| 四者合计 | 89,115 | 19,435,767 | **注意：子目录为长期累积，不可整块归因于 12-31 一批** |

**Comparator 挑战数**：`ComparatorChallenges/` 共 1,010 个条目 = 764 个 `.lean` + 246 个 `.json`；其中 **505 个 `.lean` 含 `sorry`**，即 505 条「待证语句」。family 389 映射 12 条挑战（HeckeRiemannHypothesis / GrandRiemannHypothesis / GeneralizedRamanujan / StrongArtin / GlobalLanglandsGroup / LanglandsFunctoriality / HasseWeil / BlochKato / WeightMonodromy / GaloisReciprocity / UnramifiedFontaineMazur / HeckeRH 辅助）；family 390 映射 8 条挑战。

## §5 Lean 健全性审计（实测）

| 检查项 | 结果 | 说明 |
| :-- | :-- | :-- |
| `axiom` 声明 | **0 条** | `^\s*axiom\s` 命中 8 处，逐条回读**全部位于文档注释的英文散文**（"axiom glues these…"、"axiom of the system…"），无一处 Lean 声明 |
| `OAI/` 内 `sorry` | **5 个文件、7 处，全部在注释里** | 均为 "sorry-free"、"remains `sorry`" 等说明文字；**证明体内无 `sorry`** |
| `ComparatorChallenges/` 内 `sorry` | 505 个文件 | **设计使然**：挑战文件以 `sorry` 占位陈述，由 Comparator 工具比对主库证明；不构成证明缺口 |
| `admit` | 0（仅英文散文 "admit a fraction" 等） | — |
| `native_decide` | **0 处** | 无「绕开内核的编译期求值」通道 |
| `opaque` 声明 | 311 条（分布于 259 个文件） | 脚本核对：**未发现无值 `opaque`**（13 处被标记，逐条回读为注释散文或多行签名，`:=` 在后续行） |

> 结论：就「axiom / sorry / native_decide / 无值 opaque」四条常规后门而言，**本次实测未发现后门**。这**不等于**「定义名副其实」——见 §7。

## §6 family 389 依赖链实测（名副其实性第一跳）

`ComparatorChallenges/GrandRiemannHypothesis.lean`（挑战，`sorry` 占位，328 行）→
`OAI/NumberTheory/Langlands/Challenges/GrandRiemannHypothesis.lean`（67 行，真证明）→
第 47 行 `obtain ⟨B, h⟩ := Carta.exists_autRH F` →
`OAI/NumberTheory/Langlands/Carta/HilbertSpaceFormulation.lean`：
`autRH : AutRH (atlas F) := AutRH.of_inputs (haveDictionary F) (globalization F).nonempty (Closure.ramanujan F) (HilbDual.almostL2_of_tempered …) (Closure.rankin_product F) ?_`，
末项由 `Closure.existsTower` + `Closure.ze T (.of (algebraMap ℚ F))` 的 `.rh` 字段供给。

`AutRH` 结构（`Carta/AutRHStatement.lean`）字段直载 GRH 内容：`standard`（酉尖表示的标准 L 函数满足 `IncompleteRH`）与 `pair`（Rankin–Selberg 乘积满足 `IncompleteRH`），`IncompleteRH` 明文要求「Re>0 的零点必在 Re=1/2，极点在 Re=1 且单重」。

**判定（诚实边界）**：已核到**常量依赖层第一跳 + 结构定义层**——GRH 不是一行假设，而是由 `Carta.autRH` 经 7 项子输入（字典、全局化非空、Ramanujan、almostL2、Rankin 乘积、tower、`ze`）组合得出，实质负担落在 `Closure.*` / `HilbDual.*` / `GlobalLanglandsGroup.Closure.*` 上。**未做** 63,741 文件 / 7,218,349 行的逐层语义审计，故**不能**断言这些子输入自身不空转、不自证。

## §7 内部一致性实测（发现一处不一致）

| 检查 | 结果 |
| :-- | :-- |
| README 自述 | 「821 manuscripts organized into **386** families」 |
| CONTENTS.md 头部 | 「**821 manuscripts covering 386 result families**」→ 与 README 一致 |
| CONTENTS.md 实际条目 | `^\*\*NNN\.` 解析得 **372** 条（distinct 372），**最大编号 378** |
| history.md 引用 family 号 | 379–391 全部出现（13 个新 family） |
| **冲突** | CONTENTS.md 手稿地图**完全没有 379–391**（grep 命中 0），而 history.md 与 README 的 386 家族数已把它们算进去 → **地图滞后于正文**，372 + 13 ≈ 385，与自述 386 差 1（疑一处编号跳空） |

**影响**：任何依赖 CONTENTS.md 做「全量清单校验」的第三方（含自动脚本）都会漏掉最新 13 个 family，包括本次的 55 篇。这是**索引同步缺陷，非数学错误**，但会系统性低估最新进展。

## §8 边界（必须保留）

1. **零独立核验**：截至 2027-01-01，未见任何第三方对 family 388–391 做重编译 / 多内核重放 / Comparator 跑通。FourWeekMBA（01-01）明写「we found no check by outside experts as of January 1, 2027」。已公开的独立核验只覆盖 **12-12/12-13 那批**（ERH / abc / Schanuel，Sutherland + Rubinstein，ERH 双路全通过、abc 4 项中 3 项通过）。
2. **自述 42% 形式化**：README 称「~42% top-line results formalized」，其余 58% **无 Lean 配套**，README 亦自认「some of the unformalized results could have issues」。
3. **子目录规模不可归因**：Langlands 63,741 文件、VacuumCollapse 19,521 文件是长期累积目录，**不能**当成 12-31 一批的新增量。
4. **语义层未审**：见 §6 末段。Comparator 通过只回答「语句在三条标准公理下可证」，不回答「定义是否名副其实」。
5. **两家并行声称**：无外力三维 NS 爆破上，arXiv 2612.09131 记载 **Alpöge 与 Buckmaster 亦已声称**同类结果；OpenAI 为并行一方，priority 未定。
6. **本读解不构成真伪判断**：全部结论限于「数字实测」与「文本一致性」，不含「GRH 已证」或「宇宙审查已推翻」的背书。

## §9 判定表

| 结论 | 分级 |
| :-- | :-- |
| 12-31 追加 55 篇 = 5+5+6+39 | ★ history.md 逐条点数 |
| 19,125 页 / 最长 2,888 页 / 29+10 | ★ guide Pages 列相加复算 |
| 全库 350,086 文件 / 65,756,208 行 | ★ clone 实测（SHA 锁定） |
| 0 axiom 声明 / 主库无证明体 sorry / 0 native_decide / 无值 opaque 未发现 | ★ grep + 逐条回读 |
| family 389 有真证明链（非一行假设） | ★ 已核到常量依赖第一跳 + 结构定义 |
| `Closure.*` 等 7 项子输入自身是否空转 | 未确证（7.2M 行未审） |
| CONTENTS.md 缺 family 379–391 | ★ grep 实测，内部不一致 |
| family 388–391 有无独立核验 | ✗ 截至 2027-01-01 无 |
| 元宝三处名人引语 | 未确证 / 疑误 attribution |

## §10 与 RH/VERIFY 的关系

- **GRH 四条声称并列，必须互不混读**：A = Alpöge×Claude 经典 RH + Dirichlet L（本站复现对象，社区认证 + Sutherland 复核）；B = OpenAI 12-12 ERH（Dedekind ζ，已获双路独立核验）；C = **OpenAI 12-31 family 389 GRH**（仅 Lean 挑战，零独立核验）；D = 匿名 `constantterm/gln`（12-29，Sutherland 5/8→6/8，无一拒绝）。C 与 D 同为「grand RH」，**不同作者、不同仓库、不同日期**。
- **对本站方法论的意义**：family 389 的 `AutRH` 结构把 GRH 内容直接写在字段里（`standard` / `pair` 要求 `IncompleteRH`），这是「把结论写进结构体、再用子输入拼装」的典型形态——恰是本站「定义层验证」要盯的位置。本次只走到第一跳，若要并入「定义层」结论，需另做 `Closure.*` 专项追踪。
- **优先级提示**：Alpöge 亦涉无外力 NS 爆破（与 Buckmaster 合作），与 family 388 构成并行声称；若后续要追踪 Alpöge 全链条，此点需纳入。

## 附录：算据命令（可复现）

```bash
git ls-remote https://github.com/openai/math.git refs/heads/main
git clone --depth 1 --filter=blob:none --no-checkout https://github.com/openai/math.git oaimath
cd oaimath && git sparse-checkout init --cone && git sparse-checkout set lean && git checkout
git rev-parse HEAD                     # 必须 = a2bbc6fd79ca59f967fa6599169d1e688ca75185

# 规模
find lean -name "*.lean" -type f | wc -l
find lean -name "*.lean" -type f -print0 | xargs -0 cat | wc -l
find lean/OAI -name "*.lean" -type f | wc -l
find lean/ComparatorChallenges -name "*.lean" -type f | wc -l

# 健全性
git grep -n -E "^[[:space:]]*axiom[[:space:]]" -- "lean/*.lean"
git grep -l -w "sorry" -- "lean/OAI/*" "lean/OAI.lean"
git grep -l -w "sorry" -- "lean/ComparatorChallenges/*"
git grep -n "native_decide" -- "lean/OAI/*"
git grep -n -E "^[[:space:]]*opaque[[:space:]]" -- "lean/OAI/*"

# family 389 依赖链
git grep -n "exists_autRH" -- "lean/OAI/*"
sed -n '1,67p' lean/OAI/NumberTheory/Langlands/Challenges/GrandRiemannHypothesis.lean

# 页数（guide Pages 列 39 篇相加）
python -c "print(sum([410,291,207,159,522,850,434,542,218,74,57,244,56,436,330,456,294,65,651,382,217,80,148,198,39,267,66,386,92,1197,1780,354,34,1473,2888,976,117,1285,850]))"
```

**坑记录**：① blobless clone 的 `git checkout` 在 Windows + 35 万小文件下耗时约 7 分钟，**checkout 未完成时取到的计数会显著偏低**（首轮 13,730 文件、次轮 97,381 文件均作废），必须以「git 进程退出」为界。② `git grep` 在超大库上偶发返回空结果（同一 pattern 重跑即有），**空结果必须重试确认**，不可直接当「不存在」。
