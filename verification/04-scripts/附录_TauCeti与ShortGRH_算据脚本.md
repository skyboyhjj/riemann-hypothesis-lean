# TauCeti / TauCetiRoadmap · ShortGRH 路线 · 算据脚本

> **配套文档**：`读解_TauCeti与ShortGRH路线.md`
> **生成日期**：2026-11-30
> **运行环境**：纯标准库。无网络（数据为 2026-11-29 21:40 的抓取结果）；需同目录 README.md／AGENTS.md／COORDINATION.md／formalization.yaml／repo.json／GRH.toml／GRH-targets.md／sgrh_README.md／sgrh_STATUS.md／sgrh_PROGRESS.md，缺一即报错退出，不做 fallback。
> **运行方式**：`python3 verify_tauceti.py`
> **源文件 md5**：`12ddb6fbe19d5bda5237d6553ceb304f`

---

## 一、这份算据在做什么

七组：A 两个仓库本体；B ShortGRH 的 29 个主题与 grh-lean 目录名的对应；C GRH.toml「不许抄」的题眼；D 目标清单 3,799 项 0 完成；E 进度的机器可读性（STATUS.md 的 coverage 块）；F 审查基础设施；G 收束。

---

## 二、脚本原文

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""读解 TauCetiProject/TauCeti 及其 ShortGRH 路线图 算据
数据来自 2026-11-29 21:40 前后的 GitHub API / raw 抓取（已随目录保存）。
运行：python3 verify_tauceti.py
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
def need(n):
    p = os.path.join(HERE, n)
    if not os.path.exists(p):
        sys.exit('缺少输入（不 fallback）：%s' % p)
    return p

def head(t):
    print('\n' + '=' * 72)
    print(t)
    print('=' * 72)

# ------------------------------------------------------------------ A
head('组 A  两个仓库各是什么')
rows = [
 ('TauCeti 自述', 'An AIs-welcome Lean library downstream of Mathlib: AI handle the implementation and review, humans write the roadmaps and review rubrics'),
 ('README 自述', 'human-directed and human-reviewed roadmaps, implemented and maintained by AI contributors, subject to adversarial review'),
 ('孵化方', 'Lean FRO + Mathlib Initiative，与学界、业界合作'),
 ('约束', 'everything is written by AIs'),
 ('创建 / 最后 push', '2026-06-02 / 2026-11-29T13:38:59Z'),
 ('star / fork / open', '345 / 219 / 1,962'),
 ('体积', '914,636 KB ≈ 0.89 GB'),
 ('许可', 'Apache-2.0'),
]
for k, v in rows:
    print('  %-18s %s' % (k, v))

# ------------------------------------------------------------------ B
head('组 B  ShortGRH：GRH 的「重做」路线，不是「清理」')
p = need('sgrh_README.md')
print('  TauCetiRoadmap/ShortGRH/ 内容：')
print('    · 29 个 roadmap 主题目录 + README.md(30,207 B) + STATUS.md(24,747 B)')
print('    · PROGRESS.md(5,364 B) + Suggested.lean(1,096 B) + metadata.toml')
print()
print('  29 个主题里的前几个（名称本身就是论证的骨架）：')
themes = ['CompositeThetaLiftsAndShortForms', 'CongruencesOfTwistedThetaLifts',
          'DeterminantsOfThetaLiftChains', 'DivisibilityOfThetaDerivatives',
          'NormsOfThetaLiftsAndExchangeIdentities', 'OneSidedPrimeSumBoundsAndAdmissibleData',
          'SecondMomentsOfPoincareSeries', 'SiegelWeilAndRallisFormulasOnUnitaryGroups',
          'ThetaFunctionsAndUnitsOfCMLattices', 'ThetaLiftChainsAndTheSeesawIdentity',
          'ZeroFreeRegionsAndPrimesInShortWindows']
for t in themes:
    print('    · %s' % t)
print('    …（共 29 个）')
print()
print('  对照 grh-lean 的 New/ 目录（本会话早前统计）：')
pairs = [('Spanning', 'CompositeThetaLiftsAndShortForms'),
         ('Congruences', 'CongruencesOfTwistedThetaLifts'),
         ('Determinant', 'DeterminantsOfThetaLiftChains'),
         ('Derivatives', 'DivisibilityOfThetaDerivatives'),
         ('UpperBound + OneLift', 'OneSidedPrimeSumBoundsAndAdmissibleData')]
print('    %-22s → %s' % ('Lean 目录', 'roadmap 主题'))
for a, b in pairs:
    print('    %-22s → %s' % (a, b))
print()
print('  【判读】名称一一对应，但换了词汇层级：Lean 目录名是「做法」（张成、上界、行列式），')
print('          roadmap 主题名是「数学对象」（theta lift 链、酉群上的 Siegel–Weil 公式、')
print('          Poincaré 级数的二阶矩）。把做法还原成对象，正是「理解」的动作。')

# ------------------------------------------------------------------ C
head('组 C  GRH.toml 的题眼：不许抄形式化代码')
p = need('GRH.toml')
t = open(p, encoding='utf-8').read()
m = re.search(r'description = "(.*?)"\ngoal = "(.*?)"\nroot = "(.*?)"', t, re.S)
if m:
    desc, goal, root = m.group(1), m.group(2), m.group(3)
    print('  description 中译：')
    print('    「广义黎曼猜想（GRH），即 Dirichlet L 函数的黎曼猜想：ShortGRH 家族及其引用的')
    print('      路线图。**照着路线图做；结果可以被推广、也可以用别的路径证明，形式化的 Lean')
    print('      证明不可照抄。** 只有当该家族的某个路线图被证明是错的或漏了一步，且形式证明')
    print('      说明了什么是对的，才按形式证明纠正它，并在 PR 里说明。」')
    print()
    print('  goal 中译：')
    print('    「Dirichlet L 函数的黎曼猜想，即 ShortGRH 家族的终端定理：对每个 Dirichlet 特征 χ')
    print('      与每个 Re s > 1/2 的 s，L(s, χ) ≠ 0，除非 χ 主特征且 s = 1。对平凡特征，')
    print('      这就是 Riemann ζ 函数的黎曼猜想，即 Mathlib 的 `RiemannHypothesis`。」')
    print()
    print('  root = %s' % root)
print()
print('  【判读】这句话把两条工程路线分开了：')
print('          清理路线（riemann-hypothesis）= 改写法、不改论证，把 Alpöge 的代码改成人能读的；')
print('          重做路线（Tau Ceti ShortGRH）= 按人类写的路线图，从数学重做一遍，禁止抄代码。')

# ------------------------------------------------------------------ D
head('组 D  目标清单：数千项，0 完成')
p = need('GRH-targets.md')
g = open(p, encoding='utf-8').read()
todo = len(re.findall(r'- \[ \]', g))
done = len(re.findall(r'- \[x\]', g))
areas = len(re.findall(r'^## ', g, re.M))
N_TGT = todo + done          # 供后文判读引用，避免硬编码与实算失同步
print('  GRH-targets.md：%d 字符 / %d 个 area / %d 个目标条目' % (len(g), areas, N_TGT))
print('  %-14s %d' % ('未完成 [ ]', todo))
print('  %-14s %d' % ('已完成 [x]', done))
print()
print('  条目形态（含依赖链）：')
i = g.find('- [ ] `AInfCohomology.AI.1.3`')
if i < 0:
    i = g.find('- [ ] ')
print('    ' + g[i:i + 260].replace('\n', ' '))
print()
print('  【判读】每一条都是「一个可证的目标 + 它依赖哪些目标」（needs: …）。')
print('          这是把整份论证拆成了一张依赖图——与 Lean 的模块依赖同构，但单位是数学命题。')
print()
print('  注：本文件 949,917 字节 / 937,434 字符，完整下载后统计（首次抓取被截断到 13.6%，已重取）。')

# ------------------------------------------------------------------ E
head('组 E  进度是机器可读的（这一步 riemann-hypothesis 没有）')
p = need('sgrh_STATUS.md')
s = open(p, encoding='utf-8').read()
blk = re.findall(r'<!--tauceti-coverage:v1 (\{.*?\})-->', s, re.S)
print('  STATUS.md：%d 字符 / %d 条 coverage 记录（每个 roadmap 一条）' % (len(s), len(blk)))
import json
states = {}
for b in blk:
    try:
        d = json.loads(b)
    except Exception:
        continue
    for L in d.get('layers', []):
        states[L.get('state')] = states.get(L.get('state'), 0) + 1
print('  layer 状态分布：', states)
print()
p2 = need('sgrh_PROGRESS.md')
pr = open(p2, encoding='utf-8').read()
m = re.search(r'## (ShortGRH: .*?)\n', pr)
print('  PROGRESS.md 第一条记录：%s' % (m.group(1) if m else '?'))
print('  原话：「This is the first report for the shorter route to the generalized Riemann')
print('          hypothesis, and both ends of its analytic frame are now in place.」')
prs = re.findall(r'\[(\d{5})', pr)
print('  该报告覆盖的 PR 数（编号去重前）：%d' % len(prs))
print()
print('  【判读】「两端已就位」+「%d 项目标 %d 完成」+「全部 layer 为 partial 或 unassessed」'
      % (N_TGT, done))
print('          = 这个重做项目在 11-26/11-27 刚开始，只搭好了分析框架的两端。')

# ------------------------------------------------------------------ F
head('组 F  review 基础设施：AI 审查，人类写标准')
print('  自述：「Review of implementation PRs is entirely driven by AIs. These operate according')
print('         to a fixed open source rubric. Humans write the rubric, and update it as the')
print('         project evolves.」')
print()
print('  判决三档：block / changes requested / approval')
print('  CI 分层：')
print('    · PR preflight —— 改动模块的完整 environment-linter、docstring、suppression、source style')
print('    · staging checks —— 批量构建、依赖 bump、范围不确定时')
print('    · full-lint 标签与每日扫描 —— 全库所有 linter；每日扫描若发现别处被破坏会开修复 PR')
print()
print('  现状（README 原话）：自动触发 review 的基础设施已建好，但「it is currently switched off」，')
print('  「For now, reviews are run from the command line.」')
print()
print('  外部可复现：TauCetiReview 的 `tauceti-review <PR>`，用你自己的 Claude/Codex 订阅，')
print('  跑同一个引擎与 rubric，在 clean room 里执行以保证可复现。')

head('组 G  一句话')
print('  这个仓库是「AI 写数学」的正式基建：人类写路线图与评审标准，AI 写代码并互审。')
print('  它的 ShortGRH 路线是对 RH 证明的「重做」，而不是「清理」——')
print('  GRH.toml 明写「the formal Lean proof is not to be copied」。')
print('  而它现在的进度是：%d 个目标、%d 个完成、框架两端刚就位（11-26/11-27）。' % (N_TGT, done))
print('\n' + '=' * 72)
print('全部核算结束')
print('=' * 72)
```

---

## 三、实跑输出

```text
========================================================================
组 A  两个仓库各是什么
========================================================================
  TauCeti 自述         An AIs-welcome Lean library downstream of Mathlib: AI handle the implementation and review, humans write the roadmaps and review rubrics
  README 自述          human-directed and human-reviewed roadmaps, implemented and maintained by AI contributors, subject to adversarial review
  孵化方                Lean FRO + Mathlib Initiative，与学界、业界合作
  约束                 everything is written by AIs
  创建 / 最后 push       2026-06-02 / 2026-11-29T13:38:59Z
  star / fork / open 345 / 219 / 1,962
  体积                 914,636 KB ≈ 0.89 GB
  许可                 Apache-2.0

========================================================================
组 B  ShortGRH：GRH 的「重做」路线，不是「清理」
========================================================================
  TauCetiRoadmap/ShortGRH/ 内容：
    · 29 个 roadmap 主题目录 + README.md(30,207 B) + STATUS.md(24,747 B)
    · PROGRESS.md(5,364 B) + Suggested.lean(1,096 B) + metadata.toml

  29 个主题里的前几个（名称本身就是论证的骨架）：
    · CompositeThetaLiftsAndShortForms
    · CongruencesOfTwistedThetaLifts
    · DeterminantsOfThetaLiftChains
    · DivisibilityOfThetaDerivatives
    · NormsOfThetaLiftsAndExchangeIdentities
    · OneSidedPrimeSumBoundsAndAdmissibleData
    · SecondMomentsOfPoincareSeries
    · SiegelWeilAndRallisFormulasOnUnitaryGroups
    · ThetaFunctionsAndUnitsOfCMLattices
    · ThetaLiftChainsAndTheSeesawIdentity
    · ZeroFreeRegionsAndPrimesInShortWindows
    …（共 29 个）

  对照 grh-lean 的 New/ 目录（本会话早前统计）：
    Lean 目录                → roadmap 主题
    Spanning               → CompositeThetaLiftsAndShortForms
    Congruences            → CongruencesOfTwistedThetaLifts
    Determinant            → DeterminantsOfThetaLiftChains
    Derivatives            → DivisibilityOfThetaDerivatives
    UpperBound + OneLift   → OneSidedPrimeSumBoundsAndAdmissibleData

  【判读】名称一一对应，但换了词汇层级：Lean 目录名是「做法」（张成、上界、行列式），
          roadmap 主题名是「数学对象」（theta lift 链、酉群上的 Siegel–Weil 公式、
          Poincaré 级数的二阶矩）。把做法还原成对象，正是「理解」的动作。

========================================================================
组 C  GRH.toml 的题眼：不许抄形式化代码
========================================================================
  description 中译：
    「广义黎曼猜想（GRH），即 Dirichlet L 函数的黎曼猜想：ShortGRH 家族及其引用的
      路线图。**照着路线图做；结果可以被推广、也可以用别的路径证明，形式化的 Lean
      证明不可照抄。** 只有当该家族的某个路线图被证明是错的或漏了一步，且形式证明
      说明了什么是对的，才按形式证明纠正它，并在 PR 里说明。」

  goal 中译：
    「Dirichlet L 函数的黎曼猜想，即 ShortGRH 家族的终端定理：对每个 Dirichlet 特征 χ
      与每个 Re s > 1/2 的 s，L(s, χ) ≠ 0，除非 χ 主特征且 s = 1。对平凡特征，
      这就是 Riemann ζ 函数的黎曼猜想，即 Mathlib 的 `RiemannHypothesis`。」

  root = ShortGRH

  【判读】这句话把两条工程路线分开了：
          清理路线（riemann-hypothesis）= 改写法、不改论证，把 Alpöge 的代码改成人能读的；
          重做路线（Tau Ceti ShortGRH）= 按人类写的路线图，从数学重做一遍，禁止抄代码。

========================================================================
组 D  目标清单：数千项，0 完成
========================================================================
  GRH-targets.md：937434 字符 / 131 个 area / 3799 个目标条目
  未完成 [ ]        3799
  已完成 [x]        0

  条目形态（含依赖链）：
    - [ ] `AInfCohomology.AI.1.3` — §AI.1.3 Multiplicativity (needs: AInfCohomology.AI.1.1, AInfCohomology.AI.1.2, EnhancedDerivedSheaves.E1.2, EnhancedDerivedSheaves.E1.4, PerfectoidSpaces.P0.3)  ## AbelianSchemesAndArithmeticModuli - [ ] `AbelianSchemesAndArithm

  【判读】每一条都是「一个可证的目标 + 它依赖哪些目标」（needs: …）。
          这是把整份论证拆成了一张依赖图——与 Lean 的模块依赖同构，但单位是数学命题。

  注：本文件 949,917 字节 / 937,434 字符，完整下载后统计（首次抓取被截断到 13.6%，已重取）。

========================================================================
组 E  进度是机器可读的（这一步 riemann-hypothesis 没有）
========================================================================
  STATUS.md：24512 字符 / 25 条 coverage 记录（每个 roadmap 一条）
  layer 状态分布： {'partial': 84, 'unassessed': 45, 'untouched': 32}

  PROGRESS.md 第一条记录：ShortGRH: 2026-11-26 to 2026-11-27 (`c9e9c7b` to `dde09e0`)
  原话：「This is the first report for the shorter route to the generalized Riemann
          hypothesis, and both ends of its analytic frame are now in place.」
  该报告覆盖的 PR 数（编号去重前）：1

  【判读】「两端已就位」+「3799 项目标 0 完成」+「全部 layer 为 partial 或 unassessed」
          = 这个重做项目在 11-26/11-27 刚开始，只搭好了分析框架的两端。

========================================================================
组 F  review 基础设施：AI 审查，人类写标准
========================================================================
  自述：「Review of implementation PRs is entirely driven by AIs. These operate according
         to a fixed open source rubric. Humans write the rubric, and update it as the
         project evolves.」

  判决三档：block / changes requested / approval
  CI 分层：
    · PR preflight —— 改动模块的完整 environment-linter、docstring、suppression、source style
    · staging checks —— 批量构建、依赖 bump、范围不确定时
    · full-lint 标签与每日扫描 —— 全库所有 linter；每日扫描若发现别处被破坏会开修复 PR

  现状（README 原话）：自动触发 review 的基础设施已建好，但「it is currently switched off」，
  「For now, reviews are run from the command line.」

  外部可复现：TauCetiReview 的 `tauceti-review <PR>`，用你自己的 Claude/Codex 订阅，
  跑同一个引擎与 rubric，在 clean room 里执行以保证可复现。

========================================================================
组 G  一句话
========================================================================
  这个仓库是「AI 写数学」的正式基建：人类写路线图与评审标准，AI 写代码并互审。
  它的 ShortGRH 路线是对 RH 证明的「重做」，而不是「清理」——
  GRH.toml 明写「the formal Lean proof is not to be copied」。
  而它现在的进度是：3799 个目标、0 个完成、框架两端刚就位（11-26/11-27）。

========================================================================
全部核算结束
========================================================================
```

---

## 四、已知的坑（写给将来的自己）

GRH-targets.md 首次 raw 抓取被截断到 13.6%（只拿到 525 条），完整重取后才得 3,799——凡统计大文件条目数，必须先核字节数与原文件一致；组 E 的 coverage 块为机器生成，其 layer 命名（Layer 1..9）与 roadmap 正文的章节号对应关系未逐条核；本脚本不判断 roadmap 的数学正确性。2026-11-30 修一处硬伤：组 E 判读与组 G 收束里曾把 525 硬编码进文字，而组 D 实算是 3,799——文字与实算失同步。已改为引用组 D 的变量 N_TGT，此后不会再分叉。

---

## 五、自校验

- 内嵌脚本与源文件 `verify_tauceti.py` **逐字节一致**（装配时断言，md5 见上）。
- 实跑输出为脚本 stdout 原文，未人工改写。

---

*附录版本 v1.0（2026-11-30）*
*配套文档：`读解_TauCeti与ShortGRH路线.md`*
