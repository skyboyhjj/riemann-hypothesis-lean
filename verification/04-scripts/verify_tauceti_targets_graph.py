#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GRH-targets.md 依赖图测绘
解析 TauCetiRoadmap `umbrellas/GRH-targets.md` 的 3,799 个待证目标，提取
needs/serves 依赖边，产出依赖图拓扑统计：叶子/枢纽/根、度分布、area 规模、
跨 area 边、破环记录、悬空引用、最长依赖链。

输入：同目录 GRH-targets.md（949,917 字节 / 937,434 字符，不落盘；运行前从
https://raw.githubusercontent.com/TauCetiProject/TauCetiRoadmap/main/umbrellas/GRH-targets.md
抓取，跑完即删）。缺文件即报错退出，不做 fallback。

运行：python3 verify_tauceti_targets_graph.py
"""
import os, re, sys
from collections import Counter, defaultdict, deque

HERE = os.path.dirname(os.path.abspath(__file__))
def need(n):
    p = os.path.join(HERE, n)
    if not os.path.exists(p):
        sys.exit('缺少输入（不 fallback）：%s' % p)
    return p

def head(t):
    print('\n' + '=' * 74)
    print(t)
    print('=' * 74)

def fmt_slug_list(slugs, n=8):
    s = ', '.join(slugs[:n])
    if len(slugs) > n:
        s += ' …（共 %d 项）' % len(slugs)
    return s

# ------------------------------------------------------------------ 解析
p = need('GRH-targets.md')
g = open(p, encoding='utf-8').read()
lines = g.split('\n')

slugs = []          # 顺序保持
title_of = {}
needs_of = {}
serves_of = {}
done = 0
serves_truncated = 0

item_re = re.compile(r'^-\s*\[[ x]\]')

for line in lines:
    if not item_re.match(line):
        continue
    is_done = '[x]' in line.split(' — ')[0] and re.search(r'\[x\]', line)
    if re.search(r'^\s*-\s*\[x\]', line):
        is_done = True
    # 括号内容 = 最后一个 (...)
    bm = re.search(r'\((.*)\)\s*$', line)
    bracket = bm.group(1) if bm else ''
    prefix = line[:bm.start()] if bm else line
    sm = re.search(r'`([^`]+)`', prefix)
    if not sm:
        continue
    slug = sm.group(1)
    title = prefix.split(' — ', 1)[1] if ' — ' in prefix else ''
    # serves / needs
    m = re.match(r'^(?:serves:\s*([^;]+);\s*)?needs:\s*(.*)$', bracket)
    if not m:
        continue
    serves_raw = (m.group(1) or '').strip()
    needs_raw = (m.group(2) or '').strip()
    # serves 清洗：去 "and N more" 截断标记
    if re.search(r'\s+and\s+\d+\s+more', serves_raw):
        serves_truncated += 1
    serves_raw = re.sub(r'\s+and\s+\d+\s+more.*$', '', serves_raw)
    serves = [s.strip() for s in serves_raw.split(',') if s.strip()]
    # needs 解析
    if needs_raw == 'none' or needs_raw == '':
        needs = []
    else:
        needs = [s.strip() for s in needs_raw.split(',') if s.strip()]
    slugs.append(slug)
    title_of[slug] = title
    needs_of[slug] = needs
    serves_of[slug] = serves
    if is_done:
        done += 1

slug_set = set(slugs)
N = len(slugs)

# 破环记录
dropped = [ln.strip() for ln in lines if ln.strip().startswith('> Dropped')]

# area 分节
areas = [ln[3:].strip() for ln in lines if ln.startswith('## ')]

# ------------------------------------------------------------------ 一、规模
head('一、依赖图规模')
edges_total = sum(len(v) for v in needs_of.values())
leaves = [s for s in slugs if len(needs_of[s]) == 0]
# 根 = 不被任何 needs 引用
cited = Counter()
for v in needs_of.values():
    for t in v:
        cited[t] += 1
roots = [s for s in slugs if cited[s] == 0]
dangling = sorted({t for v in needs_of.values() for t in v if t not in slug_set})
print('  文件字节 / 字符      : %d / %d' % (len(g.encode('utf-8')), len(g)))
print('  目标条目             : %d（完成 [x] %d，待证 [ ] %d）' % (N, done, N - done))
print('  area（## 分节）      : %d' % len(areas))
print('  needs 依赖边（引用） : %d' % edges_total)
print('  叶子（needs: none）  : %d' % len(leaves))
print('  根（不被任何 needs 引用）: %d' % len(roots))
print('  破环边（> Dropped）  : %d' % len(dropped))
print('  悬空引用（needs 指向条目外）: %d' % len(dangling))
if dangling:
    print('    例：' + fmt_slug_list(dangling, 10))

# ------------------------------------------------------------------ 二、度分布
head('二、度分布（谁被依赖最多 / 谁依赖最多）')
top_cited = cited.most_common(20)
print('  枢纽 top 20（被 needs 引用次数最多）：')
for s, c in top_cited:
    print('    %5d  %s  %s' % (c, s, title_of.get(s, '')))
outdeg = Counter({s: len(v) for s, v in needs_of.items()})
top_out = outdeg.most_common(20)
print('  大目标 top 20（needs 引用最多）：')
for s, c in top_out:
    print('    %5d  %s  %s' % (c, s, title_of.get(s, '')))

# ------------------------------------------------------------------ 三、area 分布
head('三、area 规模分布（131 个分节，按目标数）')
area_count = Counter()
for s in slugs:
    area_count[s.split('.')[0]] += 1
print('  slug 前缀去重数      : %d（> %d 个 ## 分节，差为 PartII 等子前缀）'
      % (len(area_count), len(areas)))
print('  目标数 top 20 area：')
for a, c in area_count.most_common(20):
    print('    %5d  %s' % (c, a))
print('  目标数最少 10 area：')
for a, c in area_count.most_common()[-10:]:
    print('    %5d  %s' % (c, a))

# ------------------------------------------------------------------ 四、跨 area 依赖
head('四、跨 area 依赖')
cross = 0
for s, v in needs_of.items():
    a = s.split('.')[0]
    for t in v:
        if t.split('.')[0] != a:
            cross += 1
print('  跨 area 依赖边        : %d' % cross)
print('  总依赖边              : %d' % edges_total)
print('  跨 area 占比          : %.1f%%' % (100.0 * cross / edges_total if edges_total else 0))

# ------------------------------------------------------------------ 五、serves（消费者，被截断）
head('五、serves（消费者，注意被截断）')
print('  含 serves 的条目      : %d' % sum(1 for v in serves_of.values() if v))
print('  serves 被 "and N more" 截断的条目: %d' % serves_truncated)
print('  serves 引用的去重 roadmap 名: %d' % len({x for v in serves_of.values() for x in v}))
print('  注：serves 是「谁在消费这个目标」的反向边，但生成器截断了长列表，')
print('      故精确入度以 needs 反向统计（见二、枢纽）为准，serves 仅作定性参考。')

# ------------------------------------------------------------------ 六、最长依赖链（拓扑）
head('六、最长依赖链（拓扑排序 + DP）')
# 边：前置 B -> 目标 A（A needs B）
edges = defaultdict(list)
indeg = Counter()
for s, v in needs_of.items():
    for t in v:
        if t in slug_set:          # 忽略悬空引用
            edges[t].append(s)
            indeg[s] += 1
queue = deque([s for s in slugs if indeg[s] == 0])
depth = Counter({s: 0 for s in slugs if indeg[s] == 0})
pred = {}
order = []
while queue:
    b = queue.popleft()
    order.append(b)
    for a in edges[b]:
        if depth[b] + 1 > depth[a]:
            depth[a] = depth[b] + 1
            pred[a] = b
        indeg[a] -= 1
        if indeg[a] == 0:
            queue.append(a)
reached = len(order)
max_depth = max(depth.values()) if depth else 0
deepest = max(depth, key=depth.get) if depth else None
print('  拓扑可达节点数        : %d / %d' % (reached, N))
print('  最长依赖链（边数）    : %d' % max_depth)
# 关键路径回溯
chain = []
cur = deepest
while cur is not None:
    chain.append(cur)
    cur = pred.get(cur)
chain = chain[::-1]
if chain:
    print('  关键路径（叶子 → 最深目标，%d 个节点）：' % len(chain))
    for s in chain:
        print('      %s  %s' % (s, title_of.get(s, '')))
unreached = N - reached
if unreached:
    print('  未进入拓扑的节点数    : %d（应为 0；若 >0 说明破环后仍存环）' % unreached)

# ------------------------------------------------------------------ 七、破环样例
head('七、破环记录样例（生成器为打破依赖环删除的边）')
for ln in dropped[:6]:
    print('  ' + ln)
if len(dropped) > 6:
    print('  …（共 %d 条）' % len(dropped))

head('测绘结束')
print('判读要点：%d 个目标、%d 条 needs 边、%d 叶子、%d 根、最长链 %d、'
      '跨 area 边 %d（%.1f%%）、破环 %d、悬空 %d。'
      % (N, edges_total, len(leaves), len(roots), max_depth,
         cross, 100.0 * cross / edges_total if edges_total else 0,
         len(dropped), len(dangling)))
print('=' * 74)
