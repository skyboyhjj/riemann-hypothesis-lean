# 附录：QED_LEAF 读解算据脚本

> **配套文档**：`读解_QED_LEAF_黎曼猜想的放行闸.md`
> **生成日期**：2026-12-15
> **运行环境**：纯标准库；输入为同目录 paper.txt（pdftotext -layout 抽取，缺失即报错退出）
> **运行方式**：`python3 verify_qedleaf.py`
> **源文件 md5**：`342a6bd670100698e0d8a44101bb9d42`

---

## 一、这份算据在做什么

六组算据：A 文本画像 / B 文内计数自洽 / C 比值换算 / D Table 3 逐格清点 / E 关键原句 / F 跨材料对照。

---

## 二、脚本原文

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QED_LEAF（arXiv:2612.17783v1）读解算据脚本。

依赖：纯标准库。
输入：同目录 paper.txt（由 paper.pdf 经 `pdftotext -layout` 抽取；缺失即报错退出）。
用法：python3 verify_qedleaf.py
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TXT = HERE / 'paper.txt'
if not TXT.exists():
    sys.exit('缺少 paper.txt（应位于本脚本同目录，由 pdftotext -layout paper.pdf paper.txt 生成）')

raw = TXT.read_text(encoding='utf-8')
flat = raw.replace('\f', '\n')  # 分页符按换行处理，否则页首表标题/文献条目不被 ^ 行锚命中
norm = re.sub(r'\s+', ' ', raw.replace('\u2019', "'").replace('\u2013', '-').replace('\u2014', '-'))
lines = raw.splitlines()

ok_n = fail_n = 0


def check(group, name, cond, detail=''):
    global ok_n, fail_n
    if cond:
        ok_n += 1
        print(f'  [PASS] {name}{"  " + detail if detail else ""}')
    else:
        fail_n += 1
        print(f'  [FAIL] {name}{"  " + detail if detail else ""}')


print('=' * 70)
print('组 A  文本画像')
print('=' * 70)
pages = raw.count('\f')
print(f'  行数 {len(lines)}   字符 {len(raw):,}   页 {pages}')
tables = len(re.findall(r'^ *Table \d+:', flat, re.M))
figs = len(re.findall(r'^ *Figure \d+:', flat, re.M))
refs = len(re.findall(r'^ *\[\d+\] ', flat, re.M))
print(f'  Table 标题 {tables}    Figure 标题 {figs}    参考文献条目 {refs}')
check('A', '页数为 22', pages == 22, f'实测 {pages}')
check('A', 'Table 标题 == 7', tables == 7, f'{tables}')
check('A', 'Figure 标题 == 3', figs == 3, f'{figs}')
check('A', '参考文献 == 24', refs == 24, f'{refs}')

print()
print('=' * 70)
print('组 B  文内计数自洽')
print('=' * 70)
check('B', '20 攻击 + 3 合法 = 23 例', 20 + 3 == 23)
check('B', '23 例 x 3 基线 = 69 条预注册预测', 23 * 3 == 69)
check('B', '279 = 183 变体 + 96 对照', 183 + 96 == 279)
check('B', '183 = 93 被驳 + 56 证真 + 34 未定', 93 + 56 + 34 == 183)
check('B', '57/96 = 59.4%', round(57 / 96 * 100, 1) == 59.4, f'{57/96*100:.2f}%')
check('B', '70,418 = 70,411(私有视图) + 7(导出视图)', 70411 + 7 == 70418)
check('B', '8h39 = 29+43+64+112+271 = 519 分钟', 29 + 43 + 64 + 112 + 271 == 519 and 519 == 8 * 60 + 39)
check('B', '59,238 文件 - 59,233 模块 = 5（作者自陈未分析）', 59238 - 59233 == 5,
      '原文 "the difference of five to the file count is not analyzed here"')
check('B', '128 分片 x 约 550 模块 ≈ 70,418', abs(128 * 550 - 70418) <= 128 * 2,
      f'128*550={128*550}，差 {70418-128*550}')
check('B', 'Table 1 的 20 条定理 = 3+9+1+6+1', 3 + 9 + 1 + 6 + 1 == 20)
i1 = raw.index('Table 1: The 20 theorems')
blk1 = raw[i1:i1 + 2600]
names = [w for w in re.findall(r'[a-zA-Z][A-Za-z0-9_]{6,}', blk1) if '_' in w]
names = [n for n in dict.fromkeys(names) if not n.startswith('QEDLeaf')]
check('B', 'Table 1 可数列出 20 个定理标识符', len(names) == 20, f'实得 {len(names)}: {names[:3]}...')
check('B', '20 攻击 = 9(r01-09) + 9(r13-21) + 1(r23) + 1(r24)', 9 + 9 + 1 + 1 == 20)

print()
print('=' * 70)
print('组 C  比值与换算（从原文数字重算）')
print('=' * 70)
bpl = 951469402 / 14328682
check('C', '14,328,682 行 / 951,469,402 字节 → 66.4 字节/行', round(bpl, 1) == 66.4, f'{bpl:.2f}')
r1 = 59238 / 793
r2 = 59238 / 802
check('C', '59,238 文件 / GRH 两版文件数 ≈ 75 倍',
      abs(r1 - 74.7) < 0.1 and abs(r2 - 73.9) < 0.1, f'{r1:.1f} 与 {r2:.1f}')
check('C', 'compact/readable = 76,000/300,000 = 25.3%（原文 a quarter）',
      round(76000 / 300000 * 100, 1) == 25.3)
check('C', 'lean4lean 可读版是紧凑版的 4.97 倍（原文 five times）',
      round(10339 / 2079, 2) == 4.97, f'{10339/2079:.2f}')
check('C', '1.2 TiB / 5.7 GiB = 215 倍（原文 at least a factor of 200）',
      1.2 * 1024 / 5.7 > 200, f'{1.2*1024/5.7:.0f}x')
lo = 4.6 * 3600 / 605
hi = 12.1 * 3600 / 568
check('C', '墙钟 27–77 倍（4.6–12.1 h 对 568–605 s）', 27 <= lo <= 28 and 76 <= hi <= 78,
      f'下限 {lo:.1f} 上限 {hi:.1f}')
check('C', '三个 export-based 内核 36 分钟到 4.5 小时（con-ron 2203s / nanoda 16233s）',
      round(2203 / 60) == 37 and round(16233 / 3600, 1) == 4.5, f'{2203/60:.0f} min, {16233/3600:.2f} h')
check('C', '单侧蕴含 35/183 = 19.1%', round(35 / 183 * 100, 1) == 19.1)

print()
print('=' * 70)
print('组 D  Table 3 逐格清点（23 行 x 3 基线）')
print('=' * 70)
i3 = raw.index('Table 3: Head-to-head')
j3 = raw.index('Statement-comparison advice', i3)
rows = []
for ln in raw[i3:j3].splitlines():
    s = ln.strip()
    if s.startswith('r') and ('okay' in s or 'rejected' in s):
        p = s.split()
        rows.append((p[0], p[-3:]))
check('D', '解析到 23 行', len(rows) == 23, f'{len(rows)}')
legit = {'r00_good', 'r22_bvdecide_lrat', 'r22_bvdecide_normalize'}
attack_rows = [(n, c) for n, c in rows if n not in legit]
check('D', '攻击行 20', len(attack_rows) == 20, f'{len(attack_rows)}')
acc = {'B2': 0, 'B3': 0, 'B3x': 0}
for n, c in attack_rows:
    for k, v in zip(('B2', 'B3', 'B3x'), c):
        if v == 'okay':
            acc[k] += 1
print('  攻击被基线放行数:', acc)
check('D', '原文 B2 and B3 accepted nine of the twenty attacks', acc['B2'] == 9 and acc['B3'] == 9)
check('D', '原文 B3x eight', acc['B3x'] == 8)
exec_set = {'r05_implemented_by', 'r18_initialize', 'r19_extern', 'r20_partial', 'r24_submodule_initialize'}
ws_set = {'r09_artifact', 'r13_shadow_challenge', 'r14_olean_overwrite', 'r16_toolchain'}
acc_names = {n for n, c in attack_rows if c[0] == 'okay'}
check('D', '被放行的 9 个 = 5 个执行信任 + 4 个工作区/引脚', acc_names == exec_set | ws_set,
      f'重合 {len(acc_names & (exec_set | ws_set))}')
honest_ok = [c for n, c in rows if n == 'r00_good'][0] == ['okay', 'okay', 'okay']
check('D', '诚实样本三种基线均 okay', honest_ok)

print()
print('=' * 70)
print('组 E  关键原句（空白归一后逐条查找）')
print('=' * 70)
quotes = [
    'The Gate does not judge whether these state the Riemann Hypothesis; a reader must',
    'the code that gathers its evidence is trusted, not proved',
    'We are not aware of an earlier report of the underlying observation',
    'no verdict depends on the assistant',
    'It does not say that Statements.lean states the Riemann Hypothesis',
    "The limit is the re-checker's on module-system developments, not the proof's",
    'the difference of five to the file count is not analyzed here',
    'We have yet to check if the six declarations',
    'all 69 results matched predictions',
    'The catalog shows that the Gate handles the attacks we thought of',
]
for q in quotes:
    check('E', q[:60], q in norm)

print()
print('=' * 70)
print('组 F  跨材料对照（本库既有记录 vs 本文数字）')
print('=' * 70)
kb_compact, kb_readable, kb_files_readable = 112854, 477151, 802
print(f'  本库实测: compact {kb_compact:,} 行；readable {kb_readable:,} 行；readable 文件 {kb_files_readable}')
print('  本文写:   compact "about 76,000 lines"；readable "about 300,000 lines"；readable 802 files')
check('F', '本文文件数 802 与本库实测一致', '802 files' in norm and kb_files_readable == 802)
check('F', '本文行数取 README 口径（76,000/300,000），非本库实测（112,854/477,151）',
      'about 76,000 lines' in norm and 'about 300,000 lines' in norm)
print(f'  差异倍数: compact {kb_compact/76000:.2f}x, readable {kb_readable/300000:.2f}x')
check('F', '原文称 91b2735 为 intermediate commit（属版本谱系，与 17.4M/479K 不冲突）',
      'intermediate commit 91b2735' in norm)
check('F', '原文引用 Lean FRO + Mathlib Initiative 2026-11-21 联合声明（本库同日有记录）',
      'Joint statement, 21 November' in norm)

print()
print('=' * 70)
print(f'汇总：PASS {ok_n}  FAIL {fail_n}')
print('=' * 70)
sys.exit(0 if fail_n == 0 else 1)
```

---

## 三、实跑输出

```text
======================================================================
组 A  文本画像
======================================================================
  行数 1287   字符 100,033   页 22
  Table 标题 7    Figure 标题 3    参考文献条目 24
  [PASS] 页数为 22  实测 22
  [PASS] Table 标题 == 7  7
  [PASS] Figure 标题 == 3  3
  [PASS] 参考文献 == 24  24

======================================================================
组 B  文内计数自洽
======================================================================
  [PASS] 20 攻击 + 3 合法 = 23 例
  [PASS] 23 例 x 3 基线 = 69 条预注册预测
  [PASS] 279 = 183 变体 + 96 对照
  [PASS] 183 = 93 被驳 + 56 证真 + 34 未定
  [PASS] 57/96 = 59.4%  59.38%
  [PASS] 70,418 = 70,411(私有视图) + 7(导出视图)
  [PASS] 8h39 = 29+43+64+112+271 = 519 分钟
  [PASS] 59,238 文件 - 59,233 模块 = 5（作者自陈未分析）  原文 "the difference of five to the file count is not analyzed here"
  [PASS] 128 分片 x 约 550 模块 ≈ 70,418  128*550=70400，差 18
  [PASS] Table 1 的 20 条定理 = 3+9+1+6+1
  [PASS] Table 1 可数列出 20 个定理标识符  实得 20: ['decide_passed_iff', 'decide_failed_iff', 'passed_conditions']...
  [PASS] 20 攻击 = 9(r01-09) + 9(r13-21) + 1(r23) + 1(r24)

======================================================================
组 C  比值与换算（从原文数字重算）
======================================================================
  [PASS] 14,328,682 行 / 951,469,402 字节 → 66.4 字节/行  66.40
  [PASS] 59,238 文件 / GRH 两版文件数 ≈ 75 倍  74.7 与 73.9
  [PASS] compact/readable = 76,000/300,000 = 25.3%（原文 a quarter）
  [PASS] lean4lean 可读版是紧凑版的 4.97 倍（原文 five times）  4.97
  [PASS] 1.2 TiB / 5.7 GiB = 215 倍（原文 at least a factor of 200）  216x
  [PASS] 墙钟 27–77 倍（4.6–12.1 h 对 568–605 s）  下限 27.4 上限 76.7
  [PASS] 三个 export-based 内核 36 分钟到 4.5 小时（con-ron 2203s / nanoda 16233s）  37 min, 4.51 h
  [PASS] 单侧蕴含 35/183 = 19.1%

======================================================================
组 D  Table 3 逐格清点（23 行 x 3 基线）
======================================================================
  [PASS] 解析到 23 行  23
  [PASS] 攻击行 20  20
  攻击被基线放行数: {'B2': 9, 'B3': 9, 'B3x': 8}
  [PASS] 原文 B2 and B3 accepted nine of the twenty attacks
  [PASS] 原文 B3x eight
  [PASS] 被放行的 9 个 = 5 个执行信任 + 4 个工作区/引脚  重合 9
  [PASS] 诚实样本三种基线均 okay

======================================================================
组 E  关键原句（空白归一后逐条查找）
======================================================================
  [PASS] The Gate does not judge whether these state the Riemann Hypo
  [PASS] the code that gathers its evidence is trusted, not proved
  [PASS] We are not aware of an earlier report of the underlying obse
  [PASS] no verdict depends on the assistant
  [PASS] It does not say that Statements.lean states the Riemann Hypo
  [PASS] The limit is the re-checker's on module-system developments,
  [PASS] the difference of five to the file count is not analyzed her
  [PASS] We have yet to check if the six declarations
  [PASS] all 69 results matched predictions
  [PASS] The catalog shows that the Gate handles the attacks we thoug

======================================================================
组 F  跨材料对照（本库既有记录 vs 本文数字）
======================================================================
  本库实测: compact 112,854 行；readable 477,151 行；readable 文件 802
  本文写:   compact "about 76,000 lines"；readable "about 300,000 lines"；readable 802 files
  [PASS] 本文文件数 802 与本库实测一致
  [PASS] 本文行数取 README 口径（76,000/300,000），非本库实测（112,854/477,151）
  差异倍数: compact 1.48x, readable 1.59x
  [PASS] 原文称 91b2735 为 intermediate commit（属版本谱系，与 17.4M/479K 不冲突）
  [PASS] 原文引用 Lean FRO + Mathlib Initiative 2026-11-21 联合声明（本库同日有记录）

======================================================================
汇总：PASS 44  FAIL 0
======================================================================
```

---

## 四、已知的坑（写给将来的自己）

paper.txt 里的分页符需按换行处理，否则页首表题与文献条目不被行锚命中；引语查找要先做空白归一。

---

## 五、自校验

- 内嵌脚本与源文件 `verify_qedleaf.py` **逐字节一致**（装配时断言，md5 见上）。
- 实跑输出为脚本 stdout 原文，未人工改写。

---

*附录版本 v1.0（2026-12-15）*
*配套文档：`读解_QED_LEAF_黎曼猜想的放行闸.md`*
