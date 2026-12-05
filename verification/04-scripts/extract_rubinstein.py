# -*- coding: utf-8 -*-
"""算据脚本：从 Rubinstein PDF 提取全文并核验元数据。离线，缺输入即报错。"""
import fitz, sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
pdf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rubinstein-outline-snapshot', 'rh-outline.pdf')
if not os.path.exists(pdf):
    sys.exit(f"缺输入: {pdf}")
doc = fitz.open(pdf)
assert doc.page_count == 49, f"页数 {doc.page_count} != 49"
text = "\n".join(f"\n===== PAGE {i+1} =====\n" + p.get_text() for i, p in enumerate(doc))
assert 'AN OUTLINE OF THE SHORTENED PROOF' in text.upper()
assert 'MICHAEL O. RUBINSTEIN' in text.upper()
assert 'Version 1.5.7, 29 November 2026' in text
for kw in ['Landau', 'Chowla', 'Gram', 'seesaw']:
    assert kw in text, f"缺关键词 {kw}"
print('[OK] 49 页 / 标题 / 作者 / 版本 / 关键步骤（Landau·Chowla·Gram·seesaw）')
print('[OK] 全文', len(text), '字符')
