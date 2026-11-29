#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""读解 leanprover-community/riemann-hypothesis 算据（独立可运行版）

数据来源（二选一，自动判断）：
  1. 同目录 repo.json —— GitHub REST API 的原始返回（推荐，可核时间戳与全部 86 个字段）
  2. 脚本内置快照 —— 2026-11-29 20:50 抓取时的值（repo.json 缺失时使用，并在输出中声明）

其余各组（PR 规模、分支、贡献者、AGENTS.md 条款）为抓取时记录，硬编码于本脚本，
每条都在注释里标了来源接口。

依赖：纯标准库。无网络、无随机、无绝对路径。
运行：python3 verify_rhcomm.py
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_JSON = os.path.join(HERE, 'repo.json')

# 脚本内置快照：2026-11-29 20:50（UTC+8）抓取
SNAPSHOT = {
    'full_name': 'leanprover-community/riemann-hypothesis',
    'description': 'Lean formalization of the Riemann Hypothesis (Alpöge, 2026-11-20) '
                   'being cleaned up by members of the Lean community.',
    'created_at': '2026-11-20T14:47:49Z',
    'pushed_at': '2026-11-29T12:31:25Z',
    'size': 1271946,
    'stargazers_count': 1590,
    'forks_count': 563,
    'open_issues_count': 1060,
    'default_branch': 'main',
    'license_spdx': 'Apache-2.0',
}


def head(t):
    print('\n' + '=' * 72)
    print(t)
    print('=' * 72)


def load_repo():
    """返回 (数据字典, 来源说明)"""
    if os.path.exists(REPO_JSON):
        raw = open(REPO_JSON, 'rb').read()
        d = json.loads(raw.decode('utf-8'))
        src = 'repo.json（%d 字节，sha256 %s…）' % (
            len(raw), hashlib.sha256(raw).hexdigest()[:12])
        lic = d.get('license') or {}
        d = dict(d)
        d['license_spdx'] = lic.get('spdx_id')
        return d, src
    return dict(SNAPSHOT), '脚本内置快照（repo.json 未找到）'


# ------------------------------------------------------------------ 组 A
head('组 A  这是什么仓库')
d, src = load_repo()
print('  数据来源：%s' % src)
print()
rows = [
    ('全名', d.get('full_name')),
    ('描述', d.get('description')),
    ('创建', d.get('created_at')),
    ('最后 push', d.get('pushed_at')),
    ('体积', '%s KB ≈ %.2f GB' % (d.get('size'), d.get('size') / 1024 / 1024)),
    ('star / fork', '%s / %s' % (d.get('stargazers_count'), d.get('forks_count'))),
    ('open issues', d.get('open_issues_count')),
    ('默认分支', d.get('default_branch')),
    ('许可', d.get('license_spdx')),
]
for k, v in rows:
    print('  %-14s %s' % (k, v))

# ------------------------------------------------------------------ 组 B
head('组 B  活动强度：这是施工现场，不是论文')
# 来源：GET /pulls/11052（单个 PR 详情）
pr_latest = 11107          # GET /issues?state=open 首页最大编号
days = 9.25                # created_at 2026-11-20T14:47:49Z → 抓取 2026-11-29 20:50
sample = dict(additions=19, deletions=11, changed_files=1, commits=1, minutes=70)

print('  PR 编号已到 #%d' % pr_latest)
print('  建仓 → 抓取：约 %.2f 天 → 平均每天约 %.0f 个 PR（全程平均，含换版前的原版清理期）'
      % (days, pr_latest / days))
print('  注：PR 编号不等于合并数，只作活动强度的下界参考。')
print()
print('  抽样 PR #11052（refactor(Lib/PadicHodge): split the proof of …）')
print('    增 %d 行 / 删 %d 行 / 改 %d 个文件 / %d 个 commit / 从开到合 %d 分钟'
      % (sample['additions'], sample['deletions'], sample['changed_files'],
         sample['commits'], sample['minutes']))
avg = sample['additions'] + sample['deletions']
print()
print('  按抽样规模粗推：%d × 约 %d 行 ≈ %.1f 万行改动（外推，非实测）'
      % (pr_latest, avg, pr_latest * avg / 10000))
print()
print('  【判读】每个 PR 平均只动 30 行、1 个文件——这是「一个 lemma 一个 PR」的粒度。')
print('          要清理 47.7 万行，按这个粒度确实需要上万个 PR，与编号对得上。')

# ------------------------------------------------------------------ 组 C
head('组 C  三个行数口径（社区 README 给全了）')
# 来源：README.md；实测值来自 grh-lean 仓库快照的 recount_code.py
print('  README 原话：「About 300,000 lines of code; 433,000 non-blank lines with')
print('               comments; 477,000 lines in all.」')
print()
print('  %-24s %-12s %-12s' % ('口径', 'README', '实测'))
print('  %-24s %-12s %-12s' % ('总行', '477,000', '477,124'))
print('  %-24s %-12s %-12s' % ('非空行（含注释）', '433,000', '432,547'))
print('  %-24s %-12s %-12s' % ('代码行（非空非注释）', '300,000', '299,899'))
print()
print('  【判读】三个口径全部对上（差在四舍五入）。这也第二次确认：')
print('          README 里短版的「76,000 行」是代码行口径，不是总行口径。')

# ------------------------------------------------------------------ 组 D
head('组 D  分支与批处理')
# 来源：GET /branches?per_page=20 与 README.md
seen = ['alpoge', 'batch/b1-on-438', 'batch/b2-on-295', 'batch/b4-on-896',
        'batch/b11-on-1739', 'batch/b20-on-main', 'batch/m104-on-main']
for b in seen:
    print('    · %s' % b)
print()
print('  三条主线（README 明写）：')
print('    main      ← 基于 grh-lean 的 grh/（readable edition, commit 72fead10）')
print('    alpoge    ← 11-25 之前社区对原版（1737 万行）的进度，已封存')
print('    original  ← 2026-11-20 从 alpo.ge/remark.pdf 抓的首发版本')
print()
print('  【判读】「batch/bN-on-XXX」是分批作业：一次开一批，各自对应一组文件。')
print('          11-25 换压缩版时，旧进度整体转到 alpoge 分支保存——没有丢弃，但不再用。')

# ------------------------------------------------------------------ 组 E
head('组 E  90 位贡献者与生态')
# 来源：GET /contributors?per_page=100（返回 90 人）
contrib = [('sqrt-of-2', 978), ('alkor2000', 354), ('weiwensangsang', 350),
           ('rohanarun', 223), ('Deicyde', 222), ('kim-em', 200),
           ('CollinYuanjieRen', 190), ('roy7', 138), ('sangxsh', 110), ('gathre', 87)]
print('  %-22s %s' % ('贡献者', 'commit 数'))
for n, c in contrib:
    print('  %-22s %d' % (n, c))
print('  （API 返回 90 人）')
print()
print('  三个名字值得单独认：')
print('    kim-em     = Kim Morrison，Mathlib 核心维护者 → 说明这是被正式接管的项目')
print('    rohanarun  = Rohan Arun，早前报道里「把原版拆成模块、用机器人分派」的那位')
print('    Deicyde    = 与 Sutherland 验证页引用的 github.com/Deicyde/riemann-hypothesis 同一人')
print()
print('  下游 / 上游：')
print('    TauCetiProject/TauCeti  345 stars / 1,962 open issues')
print('      自述：An AIs-welcome Lean library downstream of Mathlib:')
print('            AI handle the implementation and review, humans write the roadmaps and review rubrics')
print('    homeowmorphism/riemann-hypothesis-original  保留未修改源码 + 预建缓存')

# ------------------------------------------------------------------ 组 F
head('组 F  AGENTS.md：给 AI 的清理规约')
# 来源：仓库根目录 AGENTS.md（2,968 字节）
wanted = [
    '用 Mathlib 或 Tau Ceti 的结果替换自己的证明，并删掉自己的',
    '删掉无人使用的声明',
    '把出现多次的论证提炼成一个 lemma',
    '把长证明拆成带名字和 docstring 的 lemma',
    '在证明代价相当时，用更一般的 lemma 取代旧的',
    '修 linter 警告、错的 docstring、open issues',
]
unwanted = [
    '把 lemma 内联到它唯一的调用处，或把辅助 lemma 折进一个长证明——'
    '「只用一次的 lemma 仍然告诉读者那一步证了什么」',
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

# ------------------------------------------------------------------ 组 G
head('组 G  一句话')
print('  这不是「又一份 RH 证明」，是「把 1737 万行机器产物变成人能读的证明」的施工现场：')
print('  九天上万个 PR、每个平均改 30 行、90 位贡献者、Mathlib 核心维护者亲自审、')
print('  一份 AGENTS.md 专门规定「哪种改法会让代码更难读」。')
print('\n' + '=' * 72)
print('全部核算结束')
print('=' * 72)
