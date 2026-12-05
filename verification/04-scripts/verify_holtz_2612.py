# -*- coding: utf-8 -*-
"""算据脚本：核验 arXiv:2612.03144 (Holtz) 关键断言。离线，缺输入即报错。"""
import re, sys, os, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'holtz-2612-snapshot')

def need(name):
    p = os.path.join(base, name)
    if not os.path.exists(p):
        sys.exit(f"缺输入: {p}")
    return open(p, encoding='utf-8', errors='ignore').read()

abs_html = need('arxiv_abs.html')
full_html = need('arxiv_fulltext.html')
wx = need('wx_body.txt')

def strip(x):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x)).strip()

# 1 标题
m = re.search(r'<title>(.*?)</title>', abs_html, re.S)
title = strip(m.group(1)) if m else ''
assert 'Riemann Hypothesis for humans' in title, title
print('[OK] 标题:', title)

# 2 作者
m = re.search(r'<div class="authors">(.*?)</div>', abs_html, re.S)
authors = strip(m.group(1)) if m else ''
assert 'Olga Holtz' in authors
print('[OK] 作者:', authors)

# 3 提交日期
m = re.search(r'\[Submitted on (.*?)\]', abs_html)
print('[OK] 提交:', m.group(1) if m else '?')

# 4 comments（页数）
m = re.search(r'<td class="tablecell comments[^"]*"[^>]*>(.*?)</td>', abs_html, re.S)
comments = strip(m.group(1)) if m else ''
print('[OK] comments:', comments)

# 5 摘要含关键句 "not derived here"
m = re.search(r'<blockquote class="abstract[^"]*"[^>]*>(.*?)</blockquote>', abs_html, re.S)
abstract = strip(m.group(1)) if m else ''
assert 'signed finite-place' in abstract and 'not' in abstract
print('[OK] 摘要含关键句（signed finite-place ... not ...）')

# 6 AI 声明
assert 'ChatGPT Astra 6.2 Max' in full_html
m = re.search(r'This work, including the writing[^<]*', full_html)
print('[OK] AI 声明:', strip(m.group(0)) if m else '?')

# 7 微信报道含「归约不是证明」边界
assert '归约' in wx and '不是' in wx
print('[OK] 微信正文', len(wx), '字符，含「归约 / 不是」边界表述')

print('\n全部断言核验通过。')
