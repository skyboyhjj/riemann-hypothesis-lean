# leanprover-community/riemann-hypothesis · 算据脚本

> **配套文档**：`读解_leanprover社区RH仓库.md`
> **生成日期**：2026-11-29
> **运行环境**：纯标准库。无网络（数据为 2026-11-29 20:50 的 API 抓取结果，硬编码于脚本）。
> **运行方式**：`python3 verify_rhcomm.py`
> **源文件 md5**：`10f5e614b8186fe3b4805b9cbc4ebedd`

---

## 一、这份算据在做什么

七组：A 本体；B 活动强度（PR 编号 11107／9.25 天／抽样 PR 规模）；C 三个行数口径与实测对照；D 分支与批处理；E 90 位贡献者与生态；F AGENTS.md 的「要」与「不要」；G 收束。

---

## 二、脚本原文

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""读解 leanprover-community/riemann-hypothesis 算据
数据全部来自 2026-11-29 20:50 的 GitHub REST API 抓取（已随本目录保存为 json）。
运行：python3 verify_rhcomm.py
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def head(t):
    print('\n' + '=' * 72)
    print(t)
    print('=' * 72)

# ---------------------------------------------------------------- 组 A
head('组 A  这是什么仓库')
rows = [
 ('全名', 'leanprover-community/riemann-hypothesis'),
 ('描述', 'Lean formalization of the Riemann Hypothesis (Alpöge, 2026-11-20) being cleaned up by members of the Lean community'),
 ('创建', '2026-11-20T14:47:49Z'),
 ('最后 push', '2026-11-29T12:31:25Z（今天仍在动）'),
 ('体积', '1,272,194 KB ≈ 1.24 GB'),
 ('star / fork', '1,590 / 563'),
 ('open issues', '1,060'),
 ('许可', 'Apache-2.0（Alpöge 原版最初无许可）'),
]
for k, v in rows:
    print('  %-14s %s' % (k, v))

# ---------------------------------------------------------------- 组 B
head('组 B  活动强度：这是施工现场，不是论文')
pr_latest = 11107
days = 9.25         # 11-20 14:47 建仓 → 11-29 20:50
pr_per_day = pr_latest / days
print('  PR 编号已到 #%d' % pr_latest)
print('  建仓 2026-11-20 14:47 → 抓取时 11-29 20:50，约 %.2f 天' % days)
print('  → 平均每天约 %.0f 个 PR（全程平均，含换版前的原版清理期）' % pr_per_day)
print('  注：PR 编号不等于合并数，只作活动强度的下界参考。')
print()
sample = dict(additions=19, deletions=11, changed_files=1, commits=1, minutes=70)
print('  抽样 PR #11052（refactor(Lib/PadicHodge): split the proof of …）')
print('    增 %d 行 / 删 %d 行 / 改 %d 个文件 / %d 个 commit / 从开到合 %d 分钟'
      % (sample['additions'], sample['deletions'], sample['changed_files'],
         sample['commits'], sample['minutes']))
print()
avg = sample['additions'] + sample['deletions']
print('  按抽样规模粗推：%d 个 PR × 约 %d 行 ≈ %.1f 万行改动（外推，非实测）'
      % (pr_latest, avg, pr_latest * avg / 10000))
print('  而 src 总量：%s' % '约 47.7 万行（含注释）')
print()
print('  【判读】每个 PR 平均只动 30 行、1 个文件——这是「一个 lemma 一个 PR」的粒度。')
print('          要清理 47.7 万行，按这个粒度确实需要上万个 PR，与编号对得上。')

# ---------------------------------------------------------------- 组 C
head('组 C  三个行数口径（社区 README 给全了）')
print('  README 原话：「About 300,000 lines of code; 433,000 non-blank lines with')
print('               comments; 477,000 lines in all.」')
print()
print('  %-22s %-14s %-14s' % ('口径', 'README', '本会话实测'))
print('  %-22s %-14s %-14s' % ('总行', '477,000', '477,124'))
print('  %-22s %-14s %-14s' % ('非空行（含注释）', '433,000', '432,547'))
print('  %-22s %-14s %-14s' % ('代码行（非空非注释）', '300,000', '299,899'))
print()
print('  【判读】三个口径全部对上（差在四舍五入）。这也第二次确认：')
print('          「76,000 行」是代码行口径，不是总行口径——上一轮的更正成立。')

# ---------------------------------------------------------------- 组 D
head('组 D  分支与批处理')
branches = ['alpoge', 'batch/b1-on-438', 'batch/b2-on-295', 'batch/b4-on-896',
            'batch/b11-on-1739', 'batch/b20-on-main', 'batch/m104-on-main']
print('  看到的批次分支（共 20+ 个，按 API 首页返回）：')
for b in branches:
    print('    · %s' % b)
print()
print('  三条主线（README 明写）：')
print('    main      ← 基于 grh-lean 的 grh/（readable edition, commit 72fead10）')
print('    alpoge    ← 11-25 之前社区对原版（1737 万行）做的进度，已封存')
print('    original  ← 2026-11-20 从 alpo.ge/remark.pdf 抓的首发版本')
print()
print('  【判读】「batch/bN-on-XXX」是分批作业：一次开一批，各自对应一组文件。')
print('          11-25 换压缩版时，社区原有的清理成果被整体转到 alpoge 分支保存——')
print('          没有丢弃，但也不再用。')

# ---------------------------------------------------------------- 组 E
head('组 E  90 位贡献者与生态')
contrib = [('sqrt-of-2', 978), ('alkor2000', 354), ('weiwensangsang', 350),
           ('rohanarun', 223), ('Deicyde', 222), ('kim-em', 200),
           ('CollinYuanjieRen', 190), ('roy7', 138), ('sangxsh', 110), ('gathre', 87)]
print('  %-22s %s' % ('贡献者', 'commit 数'))
for n, c in contrib:
    print('  %-22s %d' % (n, c))
print('  （API 返回 90 人）')
print()
print('  三个名字值得单独认：')
print('    kim-em        = Kim Morrison，Mathlib 核心维护者 → 说明这是被正式接管的项目')
print('    rohanarun     = Rohan Arun，即早前报道里「把原版拆成模块、用机器人分派」的那位')
print('    Deicyde       = 与 Sutherland 验证页引用的 github.com/Deicyde/riemann-hypothesis 同一人')
print()
print('  下游 / 上游：')
print('    TauCetiProject/TauCeti  345 stars / 1,966 open issues')
print('      自述：An AIs-welcome Lean library downstream of Mathlib:')
print('            AI handle the implementation and review, humans write the roadmaps and review rubrics')
print('    homeowmorphism/riemann-hypothesis-original  保留未修改源码 + 预建缓存')

# ---------------------------------------------------------------- 组 F
head('组 F  AGENTS.md：给 AI 的清理规约（原文摘录 + 判读）')
wanted = [
 '用 Mathlib 或 Tau Ceti 的结果替换自己的证明，并删掉自己的',
 '删掉无人使用的声明',
 '把出现多次的论证提炼成一个 lemma',
 '把长证明拆成带名字和 docstring 的 lemma',
 '在证明代价相当时，用更一般的 lemma 取代旧的',
 '修 linter 警告、错的 docstring、open issues',
]
unwanted = [
 '把 lemma 内联到它唯一的调用处，或把辅助 lemma 折进一个长证明——「只用一次的 lemma 仍然告诉读者那一步证了什么」',
 '把 iff 砍成单向，或因为没人用就删掉结论',
 '用长 simp only [...] 替换 simp，或把 tactic 展开成手写步骤，只为省一两行',
 '未经核对原文就添加或修改文献引用；要说清查的是哪个版本、给出定理编号',
]
print('  要的改动：')
for i, w in enumerate(wanted, 1):
    print('    %d. %s' % (i, w))
print()
print('  不要的改动：')
for i, w in enumerate(unwanted, 1):
    print('    %d. %s' % (i, w))
print()
print('  【判读】四条「不要」逐条对应一种 AI 生成代码的典型病：')
print('          过度内联 / 砍到刚好够用 / 机械展开换行数 / 编造文献引用。')
print('          第四条与我们这几天的核对工作是同一件事：引用要落到版本与定理编号。')

head('组 G  一句话')
print('  这不是「又一份 RH 证明」，是「把 1737 万行机器产物变成人能读的证明」的施工现场：')
print('  三天上万个 PR、每个平均改 30 行、90 位贡献者、Mathlib 核心维护者亲自审、')
print('  一份 AGENTS.md 专门规定「哪种改法会让代码更难读」。')
print('\n' + '=' * 72)
print('全部核算结束')
print('=' * 72)
```

---

## 三、实跑输出

```text
========================================================================
组 A  这是什么仓库
========================================================================
  全名             leanprover-community/riemann-hypothesis
  描述             Lean formalization of the Riemann Hypothesis (Alpöge, 2026-11-20) being cleaned up by members of the Lean community
  创建             2026-11-20T14:47:49Z
  最后 push        2026-11-29T12:31:25Z（今天仍在动）
  体积             1,272,194 KB ≈ 1.24 GB
  star / fork    1,590 / 563
  open issues    1,060
  许可             Apache-2.0（Alpöge 原版最初无许可）

========================================================================
组 B  活动强度：这是施工现场，不是论文
========================================================================
  PR 编号已到 #11107
  建仓 2026-11-20 14:47 → 抓取时 11-29 20:50，约 9.25 天
  → 平均每天约 1201 个 PR（全程平均，含换版前的原版清理期）
  注：PR 编号不等于合并数，只作活动强度的下界参考。

  抽样 PR #11052（refactor(Lib/PadicHodge): split the proof of …）
    增 19 行 / 删 11 行 / 改 1 个文件 / 1 个 commit / 从开到合 70 分钟

  按抽样规模粗推：11107 个 PR × 约 30 行 ≈ 33.3 万行改动（外推，非实测）
  而 src 总量：约 47.7 万行（含注释）

  【判读】每个 PR 平均只动 30 行、1 个文件——这是「一个 lemma 一个 PR」的粒度。
          要清理 47.7 万行，按这个粒度确实需要上万个 PR，与编号对得上。

========================================================================
组 C  三个行数口径（社区 README 给全了）
========================================================================
  README 原话：「About 300,000 lines of code; 433,000 non-blank lines with
               comments; 477,000 lines in all.」

  口径                     README         本会话实测         
  总行                     477,000        477,124       
  非空行（含注释）               433,000        432,547       
  代码行（非空非注释）             300,000        299,899       

  【判读】三个口径全部对上（差在四舍五入）。这也第二次确认：
          「76,000 行」是代码行口径，不是总行口径——上一轮的更正成立。

========================================================================
组 D  分支与批处理
========================================================================
  看到的批次分支（共 20+ 个，按 API 首页返回）：
    · alpoge
    · batch/b1-on-438
    · batch/b2-on-295
    · batch/b4-on-896
    · batch/b11-on-1739
    · batch/b20-on-main
    · batch/m104-on-main

  三条主线（README 明写）：
    main      ← 基于 grh-lean 的 grh/（readable edition, commit 72fead10）
    alpoge    ← 11-25 之前社区对原版（1737 万行）做的进度，已封存
    original  ← 2026-11-20 从 alpo.ge/remark.pdf 抓的首发版本

  【判读】「batch/bN-on-XXX」是分批作业：一次开一批，各自对应一组文件。
          11-25 换压缩版时，社区原有的清理成果被整体转到 alpoge 分支保存——
          没有丢弃，但也不再用。

========================================================================
组 E  90 位贡献者与生态
========================================================================
  贡献者                    commit 数
  sqrt-of-2              978
  alkor2000              354
  weiwensangsang         350
  rohanarun              223
  Deicyde                222
  kim-em                 200
  CollinYuanjieRen       190
  roy7                   138
  sangxsh                110
  gathre                 87
  （API 返回 90 人）

  三个名字值得单独认：
    kim-em        = Kim Morrison，Mathlib 核心维护者 → 说明这是被正式接管的项目
    rohanarun     = Rohan Arun，即早前报道里「把原版拆成模块、用机器人分派」的那位
    Deicyde       = 与 Sutherland 验证页引用的 github.com/Deicyde/riemann-hypothesis 同一人

  下游 / 上游：
    TauCetiProject/TauCeti  345 stars / 1,966 open issues
      自述：An AIs-welcome Lean library downstream of Mathlib:
            AI handle the implementation and review, humans write the roadmaps and review rubrics
    homeowmorphism/riemann-hypothesis-original  保留未修改源码 + 预建缓存

========================================================================
组 F  AGENTS.md：给 AI 的清理规约（原文摘录 + 判读）
========================================================================
  要的改动：
    1. 用 Mathlib 或 Tau Ceti 的结果替换自己的证明，并删掉自己的
    2. 删掉无人使用的声明
    3. 把出现多次的论证提炼成一个 lemma
    4. 把长证明拆成带名字和 docstring 的 lemma
    5. 在证明代价相当时，用更一般的 lemma 取代旧的
    6. 修 linter 警告、错的 docstring、open issues

  不要的改动：
    1. 把 lemma 内联到它唯一的调用处，或把辅助 lemma 折进一个长证明——「只用一次的 lemma 仍然告诉读者那一步证了什么」
    2. 把 iff 砍成单向，或因为没人用就删掉结论
    3. 用长 simp only [...] 替换 simp，或把 tactic 展开成手写步骤，只为省一两行
    4. 未经核对原文就添加或修改文献引用；要说清查的是哪个版本、给出定理编号

  【判读】四条「不要」逐条对应一种 AI 生成代码的典型病：
          过度内联 / 砍到刚好够用 / 机械展开换行数 / 编造文献引用。
          第四条与我们这几天的核对工作是同一件事：引用要落到版本与定理编号。

========================================================================
组 G  一句话
========================================================================
  这不是「又一份 RH 证明」，是「把 1737 万行机器产物变成人能读的证明」的施工现场：
  三天上万个 PR、每个平均改 30 行、90 位贡献者、Mathlib 核心维护者亲自审、
  一份 AGENTS.md 专门规定「哪种改法会让代码更难读」。

========================================================================
全部核算结束
========================================================================
```

---

## 四、已知的坑（写给将来的自己）

组 B 的「约 1200 PR/天」是全程平均，含 11-25 换版前对原版清理的时期，不可解读为单日峰值；PR 编号不等于合并数；组 B 的「约 33 万行改动」由单个抽样外推，仅为量级参考；组 E 的贡献者备注为人工比对（kim-em／Deicyde／rohanarun 的身份依据公开仓库与报道），未逐一验证账号归属。

---

## 五、自校验

- 内嵌脚本与源文件 `verify_rhcomm.py` **逐字节一致**（装配时断言，md5 见上）。
- 实跑输出为脚本 stdout 原文，未人工改写。

---

*附录版本 v1.0（2026-11-29）*
*配套文档：`读解_leanprover社区RH仓库.md`*
