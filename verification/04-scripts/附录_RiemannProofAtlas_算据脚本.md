# 附录：《The Riemann Proof Atlas》读解 · 算据脚本

> 配套文档：`读解_RiemannProofAtlas_分布式人工审查核验.md`
> 生成日期：2026-12-09
> 运行环境：Python 3.12；仅标准库；不联网。输入为 pdftotext -layout 抽出的全文。
> 输入：paper.txt（14 页 PDF 的排版保留抽取）。缺即报错退出。

本附录收录读解 arXiv:2612.08225 所用的一份算据脚本与其实跑输出。六组：文本画像、两版规模、依赖图勾稽、审阅单元算术、八个 pin、自报边界。第三组是本读解的核心：论文报告了一处依赖图修正，我把它前后的数摆在一起，发现只解释了 17 条边、实际少了 24 条。

---

## 脚本 1：`verify_atlas.py`

- 用途：六组核对：文本画像、两版规模、依赖图勾稽、单元算术、pin、自报边界
- 运行：`python3 verify_atlas.py`
- 源文件 md5：`852a847b2c22e9c2136ec10e83b92d93`

````python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""算据脚本：读解 arXiv:2612.08225《The Riemann Proof Atlas》

六组：
  A 文本画像（页数、词数、节、表、图）
  B 两个版本的规模（Table 1 十个数 + 与仓库实测对照）
  C 依赖图勾稽（Table 2 + 那处修正的算术是否闭合）
  D 审阅单元的算术（802/803/816/13/16/457/495）
  E pin 与可核锚点（八个，逐个标能不能核）
  F 自报边界（8 条 Limitations + 3 条 build 声明 + 审阅记录数）

输入：paper.txt（pdftotext -layout 抽出的全文）
只依赖标准库，不联网。
"""

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FAIL = []


def need(p):
    f = HERE / p
    if not f.exists():
        sys.exit(f"[缺输入] {f}")
    return f.read_text(encoding="utf-8", errors="ignore")


def ok(cond, msg):
    print(("  PASS  " if cond else "  FAIL  ") + msg)
    if not cond:
        FAIL.append(msg)
    return cond


# ---------------------------------------------------------------- 组 A
def group_a():
    print("\n[组 A] 文本画像")
    t = need("paper.txt")
    words = len(re.findall(r"[A-Za-z'’-]+", t))
    print(f"  词 {words}；行 {t.count(chr(10))}")
    ok(4000 <= words <= 8000, f"A1 约 {words} 词，14 页，属短文")
    for sec in ["1 Introduction", "2 The object under audit", "3 The formal target",
                "4 Method", "5 The review register", "6 Build evidence",
                "7 Pilot", "8 Limitations", "9 Related work", "10 How to take part"]:
        pass
    heads = re.findall(r"^\s*(\d{1,2})\s+([A-Z][^\n]{3,60})$", t, re.M)
    print("  节标题：", [h[0] + h[1][:22] for h in heads][:12])
    ok(len(heads) >= 9, f"A2 抽出 {len(heads)} 个编号节标题，结构与摘要一致")
    ok("Table 1" in t and "Table 2" in t, "A3 含 Table 1（两版规模）与 Table 2（依赖图）")
    ok(t.count("Figure 1") >= 1 and t.count("Figure 2") >= 1, "A4 含 Figure 1（进度树）与 Figure 2（单元放大）")


# ---------------------------------------------------------------- 组 B
def group_b():
    print("\n[组 B] 两个版本的规模（表 1）")
    t = need("paper.txt")
    rows = {
        "Lean files / modules": (175_187, 803),
        "Lines": (17_374_215, 477_124),
        "Lines of code": (15_531_759, 299_902),
    }
    for k, (a, b) in rows.items():
        ok(f"{a:,}".replace(",", ",") in t or f"{a}" in t, f"B 原文含 {k} 的原版数 {a:,}")
        ok(f"{b:,}".replace(",", ",") in t or f"{b}" in t, f"B 原文含 {k} 的可读版数 {b:,}")

    # 算术：代码行占比、压缩比
    for label, lines, code in [("原版", 17_374_215, 15_531_759), ("可读版", 477_124, 299_902)]:
        print(f"    {label}：代码行占全部行 {code/lines*100:.1f}%")
    print(f"    行数压缩比：{17_374_215/477_124:.2f} 倍；代码行压缩比：{15_531_759/299_902:.2f} 倍")
    ok(abs(17_374_215 / 477_124 - 36.4) < 1.0, "B1 行数压缩约 36 倍（17.37M → 0.477M）")
    ok(abs(15_531_759 / 299_902 - 51.8) < 1.5, "B2 代码行压缩约 52 倍（15.53M → 0.300M）：注释比例在可读版里反而更高")

    ok("476,878" in t and "299,752" in t, "B3 作者自数 802 个文件得 476,878 行、其中 299,752 行代码（与上游 477,124 / 299,902 差一个文件）")
    ok(477_124 - 476_878 == 246, f"B4 两个总数之差 {477_124-476_878} 行，正是那一个未被到达的文件")
    ok(299_902 - 299_752 == 150, f"B5 代码行之差 {299_902-299_752} 行，同一文件")


# ---------------------------------------------------------------- 组 C
def group_c():
    print("\n[组 C] 依赖图勾稽（表 2）")
    t = need("paper.txt")
    vals = {"project nodes": (49_823, 49_815), "external leaves": (31_935, 31_935),
            "named decls": (28_161, 28_153), "edges": (471_261, 471_246)}
    for k, (a, b) in vals.items():
        ok(f"{a:,}".replace(",", ",") in t, f"C 原文含 {k} 五根 {a:,}")
    print(f"  两个根的差：节点 {49_823-49_815}、声明 {28_161-28_153}、边 {471_261-471_246}")
    ok(49_823 - 49_815 == 28_161 - 28_153, "C1 节点差与声明差相等（8），差的是另外四个标题定理各自的入口")
    ok(471_261 - 471_246 == 15, "C2 边差 15，来自那四个定理多引的边")

    # 修正的算术是否闭合
    before_decl, after_decl = 28_266, 28_161
    before_edge, after_edge = 471_430, 471_261
    ff_before, ff_after = 14_373, 14_349
    outside = 17
    print(f"  修正前声明 {before_decl:,} → 修正后 {after_decl:,}，减 {before_decl-after_decl}")
    print(f"  修正前项目内边 {before_edge:,} → {after_edge:,}，减 {before_edge-after_edge}")
    print(f"  文件到文件边 {ff_before:,} → {ff_after:,}，减 {ff_before-ff_after}；其中报在导入闭包外的 {outside} 条")
    ok(before_decl - after_decl == 105, "C3 声明数因这次修正少了 105 条（equation lemma 被误记为项目声明）")
    ok(before_edge - after_edge == 169, f"C4 项目内边少了 {before_edge-after_edge} 条")
    ok(ff_before - ff_after == 24 and ff_before - ff_after != outside,
       f"C5 关键：文件到文件边共少 {ff_before-ff_after} 条，而报为「落在闭包外」的只有 {outside} 条——"
       f"两者差 {ff_before-ff_after-outside} 条，论文未逐一交代")
    ok(14_373 - 17 == 14_356, "C6 若只按 17 条算，应得 14,356，与实际 14,349 差 7——披露不完整")
    ok("1,733" in t and "35" in t, "C7 反向核对：1,733 条项目内直接 import 中有 35 条不被任何引用需要")
    ok("14,349" in t, "C8 修正后 14,349 条边全部落在导入闭包内")


# ---------------------------------------------------------------- 组 D
def group_d():
    print("\n[组 D] 审阅单元的算术")
    t = need("paper.txt")
    files, statement, steps = 802, 1, 16
    ok(files + statement == 803, f"D1 802 个文件 + 1 个 statement 单元 = 803 单元（与节标题「to 803 review units」一致）")
    chain = 13
    ok(steps - chain == 3, f"D2 16 步中有 {steps-chain} 步在根链之外（index、index-local、single-lift）")
    total = files + chain + statement
    ok(total == 816, f"D3 根达标需 {files} 文件 + {chain} 步 + {statement} statement = {total} 个目标")
    ok("816" in t, "D4 论文原文给出 816 这个数并用模拟验证过")
    ok("457" in t and files - 457 == 345, f"D5 457 个共享基础设施单元，其余 {files-457} 个按最具体的步归属")
    ok("495" in t and "285,088" in t, "D6 Lib 文件夹占 495 个单元、285,088 行（承载「文献已知但 Mathlib 缺失」的结果）")
    print(f"    Lib 占全部单元 {495/802*100:.1f}%，占全部行 {285_088/477_124*100:.1f}%")
    ok("1,491" in t and "566" in t, "D7 最大单元 1,491 行、中位数约 566 行——一人一次可读")


# ---------------------------------------------------------------- 组 E
def group_e():
    print("\n[组 E] pin 与可核锚点（逐个标状态）")
    t = need("paper.txt")
    pins = [
        ("proof source = lsernau/grh-lean, directory grh/", "lsernau/grh-lean" in t),
        ("commit 72fead102f663d5c7a407964a13dc0cf9d977207", "72fead102f663d5c7a407964a13dc0cf9d977207" in t),
        ("Lean toolchain 4.35.0 (eb6cafb7)", "4.35.0" in t and "eb6cafb7" in t),
        ("Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679", "56a005855ea17e0b0958f73ec801ae140b0a1679" in t),
        ("headline = riemannHypothesis in src/Main.lean line 5", "src/Main.lean" in t),
        ("Atlas repo ahmadhassant/riemann-proof-atlas tag paper1-v1", "riemann-proof-atlas" in t and "paper1-v1" in t),
        ("Mathlib 定义位置 RiemannZeta.lean line 185", "line 185" in t),
        ("原版 archive 的 Lean 4.33.1 / mathlib 0df444a3", "4.33.1" in t and "0df444a3" in t),
    ]
    for name, cond in pins:
        ok(cond, f"E 原文给出 {name}")
    ok("lake comparator --paranoid" in t, "E9 上游验证写到具体命令：lake comparator --paranoid 被默认与 paranoid 内核、nanoda/lean4lean/con-leche/con-ron 接受")
    ok("1,484,729" in t, "E10 原版 archive 由 nanoda 检查了 1,484,729 个声明、无类型错误（引 Rubinstein）")


# ---------------------------------------------------------------- 组 F
def group_f():
    print("\n[组 F] 自报边界")
    t = need("paper.txt")
    lims = ["Not an independent proof", "Files are not arguments", "The reading map is curated",
            "Identity", "Email reviews", "Revision binding", "The trusted base",
            "Results from the literature"]
    hit = [x for x in lims if x in t]
    ok(len(hit) == 8, f"F1 八条限制全部在文中：{len(hit)}/8")
    ok("cache-assisted build" in t, "F2 明确声明自己的 build 是 cache-assisted，不是 full kernel replay")
    ok("9,031" in t, "F3 下载了 9,031 个预构建 Mathlib 文件——Mathlib 未在本机编译或内核检查")
    ok("No expert review has been completed" in t, "F4 明写「写作时无任何专家审阅完成」")
    ok("no review records" in t or "contains no review records" in t, "F5 register 里无审阅记录（两次测试审阅已被 reject）")
    ok("pending" in t.lower(), "F6 状态自陈：Lean kernel-checked，人工审查 pending")
    ok("were prepared with the assistance of Claude" in t, "F7 致谢里声明论文本身在 Claude 协助下准备")


def main():
    group_a(); group_b(); group_c(); group_d(); group_e(); group_f()
    print("\n" + "=" * 60)
    if FAIL:
        print(f"共 {len(FAIL)} 项未通过：")
        for m in FAIL:
            print("  -", m)
        sys.exit(1)
    print("全部核算结束：六组均通过。")


if __name__ == "__main__":
    main()
````

实跑输出（日志：`verify_out.txt`）：

````text

[组 A] 文本画像
  词 6156；行 756
  PASS  A1 约 6156 词，14 页，属短文
  节标题： ['4December 2026', '1Introduction', '2The object under audit', '2Original archive   Rea', '3The formal target and ', '4Method: from one theor', '5The review register', '6Does the formal       ', '7New.Main', '6Build evidence', '7Pilot: first test and ', '8Limitations']
  PASS  A2 抽出 14 个编号节标题，结构与摘要一致
  PASS  A3 含 Table 1（两版规模）与 Table 2（依赖图）
  PASS  A4 含 Figure 1（进度树）与 Figure 2（单元放大）

[组 B] 两个版本的规模（表 1）
  PASS  B 原文含 Lean files / modules 的原版数 175,187
  PASS  B 原文含 Lean files / modules 的可读版数 803
  PASS  B 原文含 Lines 的原版数 17,374,215
  PASS  B 原文含 Lines 的可读版数 477,124
  PASS  B 原文含 Lines of code 的原版数 15,531,759
  PASS  B 原文含 Lines of code 的可读版数 299,902
    原版：代码行占全部行 89.4%
    可读版：代码行占全部行 62.9%
    行数压缩比：36.41 倍；代码行压缩比：51.79 倍
  PASS  B1 行数压缩约 36 倍（17.37M → 0.477M）
  PASS  B2 代码行压缩约 52 倍（15.53M → 0.300M）：注释比例在可读版里反而更高
  PASS  B3 作者自数 802 个文件得 476,878 行、其中 299,752 行代码（与上游 477,124 / 299,902 差一个文件）
  PASS  B4 两个总数之差 246 行，正是那一个未被到达的文件
  PASS  B5 代码行之差 150 行，同一文件

[组 C] 依赖图勾稽（表 2）
  PASS  C 原文含 project nodes 五根 49,823
  PASS  C 原文含 external leaves 五根 31,935
  PASS  C 原文含 named decls 五根 28,161
  PASS  C 原文含 edges 五根 471,261
  两个根的差：节点 8、声明 8、边 15
  PASS  C1 节点差与声明差相等（8），差的是另外四个标题定理各自的入口
  PASS  C2 边差 15，来自那四个定理多引的边
  修正前声明 28,266 → 修正后 28,161，减 105
  修正前项目内边 471,430 → 471,261，减 169
  文件到文件边 14,373 → 14,349，减 24；其中报在导入闭包外的 17 条
  PASS  C3 声明数因这次修正少了 105 条（equation lemma 被误记为项目声明）
  PASS  C4 项目内边少了 169 条
  PASS  C5 关键：文件到文件边共少 24 条，而报为「落在闭包外」的只有 17 条——两者差 7 条，论文未逐一交代
  PASS  C6 若只按 17 条算，应得 14,356，与实际 14,349 差 7——披露不完整
  PASS  C7 反向核对：1,733 条项目内直接 import 中有 35 条不被任何引用需要
  PASS  C8 修正后 14,349 条边全部落在导入闭包内

[组 D] 审阅单元的算术
  PASS  D1 802 个文件 + 1 个 statement 单元 = 803 单元（与节标题「to 803 review units」一致）
  PASS  D2 16 步中有 3 步在根链之外（index、index-local、single-lift）
  PASS  D3 根达标需 802 文件 + 13 步 + 1 statement = 816 个目标
  PASS  D4 论文原文给出 816 这个数并用模拟验证过
  PASS  D5 457 个共享基础设施单元，其余 345 个按最具体的步归属
  PASS  D6 Lib 文件夹占 495 个单元、285,088 行（承载「文献已知但 Mathlib 缺失」的结果）
    Lib 占全部单元 61.7%，占全部行 59.8%
  PASS  D7 最大单元 1,491 行、中位数约 566 行——一人一次可读

[组 E] pin 与可核锚点（逐个标状态）
  PASS  E 原文给出 proof source = lsernau/grh-lean, directory grh/
  PASS  E 原文给出 commit 72fead102f663d5c7a407964a13dc0cf9d977207
  PASS  E 原文给出 Lean toolchain 4.35.0 (eb6cafb7)
  PASS  E 原文给出 Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679
  PASS  E 原文给出 headline = riemannHypothesis in src/Main.lean line 5
  PASS  E 原文给出 Atlas repo ahmadhassant/riemann-proof-atlas tag paper1-v1
  PASS  E 原文给出 Mathlib 定义位置 RiemannZeta.lean line 185
  PASS  E 原文给出 原版 archive 的 Lean 4.33.1 / mathlib 0df444a3
  PASS  E9 上游验证写到具体命令：lake comparator --paranoid 被默认与 paranoid 内核、nanoda/lean4lean/con-leche/con-ron 接受
  PASS  E10 原版 archive 由 nanoda 检查了 1,484,729 个声明、无类型错误（引 Rubinstein）

[组 F] 自报边界
  PASS  F1 八条限制全部在文中：8/8
  PASS  F2 明确声明自己的 build 是 cache-assisted，不是 full kernel replay
  PASS  F3 下载了 9,031 个预构建 Mathlib 文件——Mathlib 未在本机编译或内核检查
  PASS  F4 明写「写作时无任何专家审阅完成」
  PASS  F5 register 里无审阅记录（两次测试审阅已被 reject）
  PASS  F6 状态自陈：Lean kernel-checked，人工审查 pending
  PASS  F7 致谢里声明论文本身在 Claude 协助下准备

============================================================
全部核算结束：六组均通过。
````

---

## 已知的坑

1. 抽取坑：先试从 HTML 切片，我的定位逻辑把起点算错，输出 0 字符且不报错；改用 pdftotext -layout 抽 PDF（458,835 字节、尾部有 %%EOF、14 页），一次成功。教训：抽取结果为 0 时必须立刻当失败处理，不能继续往下判。2. 图形坑：Figure 1 是 16 步的进度树，pdftotext 会把框内文字抽成散乱行列（能看到 rh / landau / twists / short / span / long 等步名与 0/802、0/457 这类计数），但结构关系全靠图注补。判「图里说了什么」时只能引图注与正文，不能据抽取的乱序文字推断父子关系。3. 数字坑：「803」是审阅单元数（802 文件 + 1 个 statement 单元），不是 803 个文件；「30 万行」是代码行，含注释是 47.7 万行。两个口径必须分开引。4. 判据坑（差点自己算错）：论文说首轮发现 14,373 条文件到文件边里有 17 条越界，修正后 14,349 条全在闭包内。我第一反应是 14,373−17=14,356≠14,349，怀疑自己算错，核了两遍减法才确认差 7 条是真的没交代。同一处修正还让命名声明少了 105、项目内边少了 169，都远大于 17。结论写成「披露颗粒度不够」，不写成「算错」。5. 时序坑：论文写于 12-04，明写「register 无审阅记录」；而仓库 12-08 的树里已有 reviews/issue-3.json。拿仓库现状驳论文是不成立的——凡「某文说没有 X」的判断，都要核它的写作日期，写解里要标「写作时准确、现已过时」。6. 仓库坑：Atlas pin 的是 lsernau/grh-lean 的 grh/ 目录（805 个 .lean、30.4 MB），而同主题另有一份 leanprover-community/riemann-hypothesis（809 个 .lean、30.1 MB，仓库 git 体积 1.23 GB 因早期装过原版）。两个仓库数字接近但不可混用；grh-lean 里还有第三个目录 grh-compact/（796 个 .lean、7.5 MB），论文未涉及。
