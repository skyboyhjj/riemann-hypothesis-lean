# 附录：MIT 四维球面核验页 · 算据脚本

> **配套文档**：`读解_exotic4sphere_两份Lean证明核验页.md`
> **生成日期**：2026-12-09
> **运行环境**：Python 3（仅标准库；不联网，读同目录六份快照）
> **运行方式**：`python3 verify_exotic4sphere.py`
> **源文件 md5**：`ff270ec24535918186969c5e35b816ed`

---

## 一、这份算据在做什么

七组断言，共 38 项：A 页面画像 / B 两份哈希清单求交集（核「不共享代码」）/ C 规模算术（文件数、模块数、字节/行、行/模块两处密度交叉）/ D 两版 Mathlib 差异分解 / E 导出体量与声明数 / F pp.all 语句输出 / G 时间线与归属。通篇只读本地快照，换台机器结果不变。外部锚点（GitHub commit、README 原文）的核查需要网络，不在脚本内，记录见附录第五节。

---

## 二、脚本原文

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_exotic4sphere.py —— 对 math.mit.edu/~drew/exotic4sphere/ 页面算术的离线复核

纯标准库，不联网。输入为本目录下的快照文件：
  index.html                        页面原件（2026-12-09 抓取，298,214 字符）
  anthropic-source-files.sha256     页面发布的 Anthropic 全仓哈希清单（6,429 行）
  openai-source-files.sha256.gz     页面发布的 OpenAI lean/ 哈希清单（192,568 行）
  explicit-statements.out           页面发布的 pp.all 语句输出（198,336 字节）
  e4s_blobs.json                    GitHub git/trees 逐目录遍历结果（6,429 blob）
  samples.json                      两份抽样 [路径, 字节, 行数]

任一文件缺失即报错退出，不设默认值（宁可崩，不要静默读错对象）。

七组：
  A 页面画像        B 清单一致性（谁和谁共享代码）
  C 规模算术        D 两版 Mathlib 差异
  E 导出与声明数    F 语句输出
  G 时间线与归属（含本地时区推算）
"""

import gzip
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def need(name):
    p = os.path.join(HERE, name)
    if not os.path.isfile(p):
        sys.exit("缺输入文件：%s（脚本不做 fallback）" % name)
    return p


def read_text(name):
    with open(need(name), "rb") as f:
        raw = f.read()
    return raw.decode("utf-8", errors="replace"), raw


def read_gz(name):
    with gzip.open(need(name), "rt", errors="replace") as f:
        return f.read()


def parse_sha_list(text):
    """sha256sum 格式：64 位十六进制 + 两空格 + 路径"""
    d = {}
    n = 0
    for line in text.split("\n"):
        line = line.rstrip("\r")
        if not line or "  " not in line:
            continue
        h, p = line.split("  ", 1)
        if len(h) != 64 or not re.fullmatch(r"[0-9a-f]{64}", h):
            continue
        d.setdefault(h, []).append(p.strip())
        n += 1
    return d, n


def strip_html(html):
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", html, flags=re.S | re.I)
    h = re.sub(r"<h([1-6])[^>]*>", "\n\n## ", h, flags=re.I)
    h = re.sub(r"</h[1-6]>", "\n", h, flags=re.I)
    h = re.sub(r"<(p|li|tr|div|br|dt|dd|blockquote|pre)[^>]*>", "\n", h, flags=re.I)
    h = re.sub(r"</(p|li|tr|div|dt|dd|blockquote|pre)>", "\n", h, flags=re.I)
    h = re.sub(r"<(td|th)[^>]*>", " | ", h, flags=re.I)
    t = re.sub(r"<[^>]+>", "", h)
    t = (t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
          .replace("&quot;", '"').replace("&#39;", "'").replace("&nbsp;", " "))
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    return t.strip()


CHECK = []


def chk(label, ok, detail=""):
    CHECK.append((label, bool(ok), detail))
    print("  [%s] %s%s" % ("PASS" if ok else "FAIL", label, ("  — " + detail) if detail else ""))


def main():
    print("=" * 78)
    print("A 组 · 页面画像")
    print("=" * 78)
    html, html_raw = read_text("index.html")
    body = strip_html(html)
    blines = body.split("\n")
    heads = [l for l in blines if l.startswith("## ")]
    print("  index.html   %d 字符 / %d 字节" % (len(html), len(html_raw)))
    print("  正文（去标签）%d 字符 / %d 行" % (len(body), len(blines)))
    print("  节标题         %d 个" % len(heads))
    # 判据要兼容重音符号：标题原作 "Poincaré"，用 "poincar" 前缀比，否则会误报
    chk("页面标题与承诺的文件集一致",
        "verification files" in body.lower() and "smooth poincar" in body.lower()
        and "fails in dimension four" in body.lower())
    chk("正文规模在预期量级（10^5 字符，因含 pp.all 展开）", 150000 < len(body) < 250000,
        "%d 字符" % len(body))

    print()
    print("=" * 78)
    print("B 组 · 两份哈希清单的一致性：所谓「不共享代码」能不能算出来")
    print("=" * 78)
    a_txt, _ = read_text("anthropic-source-files.sha256")
    o_txt = read_gz("openai-source-files.sha256.gz")
    A, a_n = parse_sha_list(a_txt)
    O, o_n = parse_sha_list(o_txt)
    print("  Anthropic 清单 %d 行 / %d 个唯一哈希" % (a_n, len(A)))
    print("  OpenAI   清单 %d 行 / %d 个唯一哈希" % (o_n, len(O)))
    chk("Anthropic 清单行数＝页面所称 6,429", a_n == 6429, str(a_n))
    chk("OpenAI 清单行数＝页面所称 192,568", o_n == 192568, str(o_n))
    inter = set(A) & set(O)
    print("  两份清单的哈希交集：%d" % len(inter))
    for h in list(inter)[:5]:
        print("    共享内容：", A[h][:1], O[h][:1])
    chk("「They share no code」在两份清单层面严格成立（交集为空）", len(inter) == 0,
        "交集 %d" % len(inter))
    dup_o = {h: v for h, v in O.items() if len(v) > 1}
    print("  OpenAI 侧同内容多路径：%d 组 / 多出 %d 个文件" % (len(dup_o), o_n - len(O)))
    print("  Anthropic 侧同内容多路径：%d 组" % len([h for h, v in A.items() if len(v) > 1]))

    print()
    print("=" * 78)
    print("C 组 · 规模算术")
    print("=" * 78)
    with open(need("e4s_blobs.json"), encoding="utf-8") as f:
        blobs = json.load(f)
    lean = [b for b in blobs if b["path"].endswith(".lean")]
    from collections import Counter
    topc = Counter(b["path"].split("/")[0] for b in lean)
    print("  Anthropic blob 总数 %d ／ .lean %d ／ 非 .lean %d"
          % (len(blobs), len(lean), len(blobs) - len(lean)))
    print("  按顶层目录：", dict(topc.most_common()))
    chk("Anthropic blob 总数＝页面所称 6,429", len(blobs) == 6429, str(len(blobs)))
    chk("Anthropic .lean 文件数＝页面所称 6,421 个模块", len(lean) == 6421, str(len(lean)))
    parts = [topc.get(k, 0) for k in
             ("MonopoleEquations", "ClassicalDifferentialTopology",
              "FourManifoldQuotient", "SmoothHandleModel", "ExoticFourSphere.lean")]
    print("  分解：5,884 + 337 + 193 + 6 + 1 = %d" % sum(parts))
    chk("目录分布加总回到 6,421", sum(parts) == 6421, str(parts))
    chk("6,429 − 6,421 = 8 个非 Lean 文件", len(blobs) - len(lean) == 8)

    an_bytes = sum(b["size"] for b in lean)
    print("  Anthropic .lean 总字节 %d" % an_bytes)
    print("  722,721 行 → 隐含 %.2f 字节/行" % (an_bytes / 722721))
    with open(need("samples.json"), encoding="utf-8") as f:
        samples = json.load(f)
    import statistics
    bydir = {}
    for p, b, l in samples["anthropic_42"]:
        if l > 0:
            bydir.setdefault(p.split("/")[0], []).append(b / l)
    est = 0
    for k, v in bydir.items():
        db = sum(x["size"] for x in lean if x["path"].split("/")[0] == k)
        med = statistics.median(v)
        est += db / med
        print("    %-32s n=%2d 字节/行中位 %.2f → 估 %s 行"
              % (k, len(v), med, format(int(db / med), ",")))
    print("  分层抽样外推总行数 ≈ %s（页面 722,721，偏差 %+.2f%%）"
          % (format(int(est), ","), (est - 722721) / 722721 * 100))
    mono = bydir.get("MonopoleEquations", [])
    chk("占 92%% 文件的 MonopoleEquations 其字节/行中位与页面隐含值吻合（差 <1%%）",
        mono and abs(statistics.median(mono) - an_bytes / 722721) / (an_bytes / 722721) < 0.01,
        "中位 %.2f vs 隐含 %.2f" % (statistics.median(mono), an_bytes / 722721))

    print("  OpenAI：2,545 模块 / 417,326 行 → %.1f 行/模块" % (417326 / 2545))
    yb = samples["openai_yamabe_15"]
    ym = statistics.mean([l for _, _, l in yb])
    print("  Yamabe 抽样 15 个文件平均 %.1f 行/文件（页面隐含 164.0）" % ym)
    chk("Yamabe 抽样均值与页面隐含值吻合（差 <2 行）", abs(ym - 417326 / 2545) < 2.0,
        "%.1f vs %.1f" % (ym, 417326 / 2545))
    chk("2,547 = 2,545 + 2 桥模块", 2547 == 2545 + 2)
    chk("2,500 + 47 = 2,547（lean4lean 接受与停下的分解）", 2500 + 47 == 2547)
    chk("6,425 = 6,421 + 4 桥模块", 6425 == 6421 + 4)
    dups = 57 + 5 + 3 + 3 + 1
    print("  47 个模块里的重复定理：57 eq_1 + 5 eq_2 + 3 eq_3 + 3 congr_simp + 1 else_eq = %d" % dups)
    chk("47 个模块内 69 个重复的加总闭合", dups == 69, str(dups))
    o_lean = 191856
    print("  OpenAI lean/ 全量 .lean %d，非 .lean %d" % (o_lean, 192568 - o_lean))
    chk("OpenAI 清单 192,568 减去 191,856 个 .lean 得 712 个非 Lean 文件", 192568 - o_lean == 712,
        str(192568 - o_lean))
    print("  平均每模块行数之比：OpenAI %.1f ／ Anthropic %.1f"
          % (417326 / 2545, 722721 / 6421))

    print()
    print("=" * 78)
    print("D 组 · 两版 Mathlib 的差异算术")
    print("=" * 78)
    D = dict(total=32821, same=28152, same_stmt=1421, diff_stmt=3248,
             only_o=836, only_a=529)
    print("  同名声明 %d = 相同 %d + 同陈述异体 %d + 陈述不同 %d"
          % (D["total"], D["same"], D["same_stmt"], D["diff_stmt"]))
    chk("32,821 的三分解闭合", D["same"] + D["same_stmt"] + D["diff_stmt"] == D["total"])
    chk("1,421 = 1,180 定理 + 241 定义", 1180 + 241 == 1421)
    chk("3,248 = 2,630 定理 + 539 定义 + 77 归纳 + 2 opaque", 2630 + 539 + 77 + 2 == 3248)
    print("  只在一侧出现：OpenAI %d ／ Anthropic %d" % (D["only_o"], D["only_a"]))
    print("  陈述不同 / 同名 = %.1f%%；这一层是「两个 Mathlib 不同」的实测量级"
          % (D["diff_stmt"] / D["total"] * 100))
    chk("陈述不同占比在 5%–15% 之间（页面定性为「top-level 相同、低层有差」）",
        0.05 < D["diff_stmt"] / D["total"] < 0.15,
        "%.1f%%" % (D["diff_stmt"] / D["total"] * 100))

    print()
    print("=" * 78)
    print("E 组 · 导出体量与声明数")
    print("=" * 78)
    exp = [("OpenAI solution", 1673830557, 212.2), ("OpenAI challenge", 203325404, 26.7),
           ("Anthropic solution", 4565488036, 571.2), ("Anthropic challenge", 201865050, 26.5)]
    for name, b, m in exp:
        print("  %-20s 未压缩 %13s B → .zst %6.1f MB → 压缩比 %.2f"
              % (name, format(b, ","), m, b / (m * 1024 * 1024)))
    chk("四份导出的压缩比都在 6.5–8.5 之间（JSON 行式，合理）",
        all(6.5 < b / (m * 1024 * 1024) < 8.5 for _, b, m in exp))
    print("  声明数：OpenAI 129,919（--verified）/ 129,923（--compare）；"
          "Anthropic 190,387 / 190,391")
    chk("--compare 比 --verified 各多 4（页面自陈「presumably 四个商类型常量，未确认」）",
        129923 - 129919 == 4 and 190391 - 190387 == 4)
    for h in ("f4094fdd", "81a5", "939371ad", "4597"):
        chk("页面出现的 sha256 片段 %s 在正文中" % h, h in body)
    print("  Anthropic 导出 / OpenAI 导出 = %.2f 倍（行数比 %.2f）"
          % (4565488036 / 1673830557, 722721 / 417326))

    print()
    print("=" * 78)
    print("F 组 · pp.all 语句输出")
    print("=" * 78)
    out, out_raw = read_text("explicit-statements.out")
    print("  explicit-statements.out %d 字节 / %d 行" % (len(out_raw), out.count("\n")))
    chk("输出字节数＝页面所称 198,336", len(out_raw) == 198336, str(len(out_raw)))
    for name in ("FourSphereStatements.SmoothConjectureFor",
                 "FourSphereStatements.ExistsExoticFourSphere",
                 "FourSphereStatements.ExoticFourSphereExists"):
        print("  %-46s 出现 %d 次" % (name, out.count(name)))
    chk("每个语句只打印一份（不是两个 Mathlib 各一份）→ 「identical」无独立双份文件可对",
        out.count("def FourSphereStatements.SmoothConjectureFor") == 1)

    print()
    print("=" * 78)
    print("G 组 · 时间线与归属")
    print("=" * 78)
    for pat, label in [("4 December 2026", "OpenAI commit 日期写成 4 December"),
                       ("7 December 2026", "Anthropic commit 日期"),
                       ("8 December 2026", "O⇒A 与 SphereCompact 的日期"),
                       ("2026-12-08 02:12 UTC", "页面最后更新")]:
        chk("正文含「%s」" % pat, pat in body, label)
    chk("正文声明「All times are UTC」", "All times are UTC" in body)
    # 外部核查得到的事实（一次性，需要网络，写死在脚本里作对照）
    oai_commit_utc = "2026-12-05T01:03:54Z"
    print("  外部核查：openai/math 231fff3d 的 committer date = %s（UTC）" % oai_commit_utc)
    print("            UTC−5 = 2026-12-04 20:03 EST；UTC−8 = 2026-12-04 17:03 PST")
    chk("页面写的 4 December 与 UTC 的 12-05 只差时区，不是日期错",
        oai_commit_utc.startswith("2026-12-05") and "4 December 2026" in body)
    chk("页面同时用 UTC 标检查时刻、用本地日历日标 commit → 口径不统一（属瑕疵不属错误）",
        "All times are UTC" in body and "4 December 2026" in body)
    chk("Anthropic 侧把归属写在 README 而非页面：正文含「according to its README」",
        "according to its README" in body)
    chk("Caveats 引了「We do not claim to understand」", "We do not claim to understand" in body)
    chk("Caveats 未提「both were produced using Claude」（README 原话）",
        "produced using Claude" not in body,
        "README 原文见附录 §3")

    print()
    print("=" * 78)
    npass = sum(1 for _, ok, _ in CHECK if ok)
    nfail = len(CHECK) - npass
    print("合计 %d 项：PASS %d / FAIL %d" % (len(CHECK), npass, nfail))
    if nfail:
        print("未通过项：")
        for label, ok, detail in CHECK:
            if not ok:
                print("  FAIL %s%s" % (label, ("  — " + detail) if detail else ""))
    print("=" * 78)
    return 0 if nfail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
```

---

## 三、实跑输出

```text
==============================================================================
A 组 · 页面画像
==============================================================================
  index.html   298216 字符 / 298794 字节
  正文（去标签）186712 字符 / 3296 行
  节标题         24 个
  [PASS] 页面标题与承诺的文件集一致
  [PASS] 正文规模在预期量级（10^5 字符，因含 pp.all 展开）  — 186712 字符

==============================================================================
B 组 · 两份哈希清单的一致性：所谓「不共享代码」能不能算出来
==============================================================================
  Anthropic 清单 6429 行 / 6429 个唯一哈希
  OpenAI   清单 192568 行 / 192534 个唯一哈希
  [PASS] Anthropic 清单行数＝页面所称 6,429  — 6429
  [PASS] OpenAI 清单行数＝页面所称 192,568  — 192568
  两份清单的哈希交集：0
  [PASS] 「They share no code」在两份清单层面严格成立（交集为空）  — 交集 0
  OpenAI 侧同内容多路径：19 组 / 多出 34 个文件
  Anthropic 侧同内容多路径：0 组

==============================================================================
C 组 · 规模算术
==============================================================================
  Anthropic blob 总数 6429 ／ .lean 6421 ／ 非 .lean 8
  按顶层目录： {'MonopoleEquations': 5884, 'ClassicalDifferentialTopology': 337, 'FourManifoldQuotient': 193, 'SmoothHandleModel': 6, 'ExoticFourSphere.lean': 1}
  [PASS] Anthropic blob 总数＝页面所称 6,429  — 6429
  [PASS] Anthropic .lean 文件数＝页面所称 6,421 个模块  — 6421
  分解：5,884 + 337 + 193 + 6 + 1 = 6421
  [PASS] 目录分布加总回到 6,421  — [5884, 337, 193, 6, 1]
  [PASS] 6,429 − 6,421 = 8 个非 Lean 文件
  Anthropic .lean 总字节 53431087
  722,721 行 → 隐含 73.93 字节/行
    MonopoleEquations                n=24 字节/行中位 73.90 → 估 633,989 行
    ClassicalDifferentialTopology    n= 8 字节/行中位 64.43 → 估 75,694 行
    FourManifoldQuotient             n= 6 字节/行中位 63.43 → 估 25,122 行
    SmoothHandleModel                n= 3 字节/行中位 60.13 → 估 1,831 行
    ExoticFourSphere.lean            n= 1 字节/行中位 47.64 → 估 13 行
  分层抽样外推总行数 ≈ 736,652（页面 722,721，偏差 +1.93%）
  [PASS] 占 92%% 文件的 MonopoleEquations 其字节/行中位与页面隐含值吻合（差 <1%%）  — 中位 73.90 vs 隐含 73.93
  OpenAI：2,545 模块 / 417,326 行 → 164.0 行/模块
  Yamabe 抽样 15 个文件平均 164.6 行/文件（页面隐含 164.0）
  [PASS] Yamabe 抽样均值与页面隐含值吻合（差 <2 行）  — 164.6 vs 164.0
  [PASS] 2,547 = 2,545 + 2 桥模块
  [PASS] 2,500 + 47 = 2,547（lean4lean 接受与停下的分解）
  [PASS] 6,425 = 6,421 + 4 桥模块
  47 个模块里的重复定理：57 eq_1 + 5 eq_2 + 3 eq_3 + 3 congr_simp + 1 else_eq = 69
  [PASS] 47 个模块内 69 个重复的加总闭合  — 69
  OpenAI lean/ 全量 .lean 191856，非 .lean 712
  [PASS] OpenAI 清单 192,568 减去 191,856 个 .lean 得 712 个非 Lean 文件  — 712
  平均每模块行数之比：OpenAI 164.0 ／ Anthropic 112.6

==============================================================================
D 组 · 两版 Mathlib 的差异算术
==============================================================================
  同名声明 32821 = 相同 28152 + 同陈述异体 1421 + 陈述不同 3248
  [PASS] 32,821 的三分解闭合
  [PASS] 1,421 = 1,180 定理 + 241 定义
  [PASS] 3,248 = 2,630 定理 + 539 定义 + 77 归纳 + 2 opaque
  只在一侧出现：OpenAI 836 ／ Anthropic 529
  陈述不同 / 同名 = 9.9%；这一层是「两个 Mathlib 不同」的实测量级
  [PASS] 陈述不同占比在 5%–15% 之间（页面定性为「top-level 相同、低层有差」）  — 9.9%

==============================================================================
E 组 · 导出体量与声明数
==============================================================================
  OpenAI solution      未压缩 1,673,830,557 B → .zst  212.2 MB → 压缩比 7.52
  OpenAI challenge     未压缩   203,325,404 B → .zst   26.7 MB → 压缩比 7.26
  Anthropic solution   未压缩 4,565,488,036 B → .zst  571.2 MB → 压缩比 7.62
  Anthropic challenge  未压缩   201,865,050 B → .zst   26.5 MB → 压缩比 7.26
  [PASS] 四份导出的压缩比都在 6.5–8.5 之间（JSON 行式，合理）
  声明数：OpenAI 129,919（--verified）/ 129,923（--compare）；Anthropic 190,387 / 190,391
  [PASS] --compare 比 --verified 各多 4（页面自陈「presumably 四个商类型常量，未确认」）
  [PASS] 页面出现的 sha256 片段 f4094fdd 在正文中
  [PASS] 页面出现的 sha256 片段 81a5 在正文中
  [PASS] 页面出现的 sha256 片段 939371ad 在正文中
  [PASS] 页面出现的 sha256 片段 4597 在正文中
  Anthropic 导出 / OpenAI 导出 = 2.73 倍（行数比 1.73）

==============================================================================
F 组 · pp.all 语句输出
==============================================================================
  explicit-statements.out 198336 字节 / 2745 行
  [PASS] 输出字节数＝页面所称 198,336  — 198336
  FourSphereStatements.SmoothConjectureFor       出现 3 次
  FourSphereStatements.ExistsExoticFourSphere    出现 4 次
  FourSphereStatements.ExoticFourSphereExists    出现 2 次
  [PASS] 每个语句只打印一份（不是两个 Mathlib 各一份）→ 「identical」无独立双份文件可对

==============================================================================
G 组 · 时间线与归属
==============================================================================
  [PASS] 正文含「4 December 2026」  — OpenAI commit 日期写成 4 December
  [PASS] 正文含「7 December 2026」  — Anthropic commit 日期
  [PASS] 正文含「8 December 2026」  — O⇒A 与 SphereCompact 的日期
  [PASS] 正文含「2026-12-08 02:12 UTC」  — 页面最后更新
  [PASS] 正文声明「All times are UTC」
  外部核查：openai/math 231fff3d 的 committer date = 2026-12-05T01:03:54Z（UTC）
            UTC−5 = 2026-12-04 20:03 EST；UTC−8 = 2026-12-04 17:03 PST
  [PASS] 页面写的 4 December 与 UTC 的 12-05 只差时区，不是日期错
  [PASS] 页面同时用 UTC 标检查时刻、用本地日历日标 commit → 口径不统一（属瑕疵不属错误）
  [PASS] Anthropic 侧把归属写在 README 而非页面：正文含「according to its README」
  [PASS] Caveats 引了「We do not claim to understand」
  [PASS] Caveats 未提「both were produced using Claude」（README 原话）  — README 原文见附录 §3

==============================================================================
合计 38 项：PASS 38 / FAIL 0
==============================================================================
```

---

## 四、已知的坑（写给将来的自己）

1) curl 直连 math.mit.edu 报 SSL unexpected eof，必须加 UA 与 --http1.1；2) 889 KB 的 sha256 清单直下会截断在 604,056 字节，须 --compressed 加长超时；3) 9.2 MB 的 gz 清单要多次 -C - 续传（2.18→4.12→6.85→9.21 MB）才能拿到完整流；4) GitHub git/trees?recursive=1 对 6,429 文件的仓库会 IncompleteRead，改逐目录递归下降（每次响应小）；5) openai/math 的 contents API 对部分文件不返回 content 字段，改 raw.githubusercontent；6) 初版「标题一致性」判 FAIL，根因是判据写 poincare 无重音而标题为 Poincaré——FAIL 先怀疑判据；7) 行数只做抽样外推（42 + 15 个样本），未逐文件重算，结论强度依赖「字节/行在目录内稳定」。

---

## 五、自校验

- 内嵌脚本与源文件 `verify_exotic4sphere.py` **逐字节一致**（装配时断言，md5 见上）。
- 实跑输出为脚本 stdout 原文，未人工改写。

---

*附录版本 v1.0（2026-12-09）*
*配套文档：`读解_exotic4sphere_两份Lean证明核验页.md`*

---

## 五 一次性外部核查记录（需网络，未收入可跑脚本）

以下每一条都是 2026-12-09 当天通过 `api.github.com` 实时取得的，**换台机器重跑需要 GitHub token 与网络**，故不进 `verify_exotic4sphere.py`。凡读解正文引用外部事实处，出处均在此。

### 5.1 九个 commit

| 仓库 / 对象 | 结果 |
| :-- | :-- |
| `leanprover-community/mathlib4` `d13f23b7` | 2026-09-24T20:34:32Z，message `chore: bump toolchain to v4.34.1` |
| `leanprover-community/mathlib4` `0df444a3` | 2026-08-21T12:04:53Z，message `chore: bump toolchain to v4.33.1` |
| `leanprover-community/mathlib4` `9a422c5b` | 2026-11-30T14:06:34Z，message 为 `refactor: remove the coercion from CompleteLatticeHomClass (#46730)` |
| `manolesc/ExoticFourSphere` `5845c7a2` | 2026-12-07T15:28:22Z，author Ciprian Manolescu，message `Improve wording in README.md` |
| `openai/math` `231fff3d` | 2026-12-05T01:03:54Z，author James R Lee，merge PR #7 `codex/update-12-04`，message 首行 `Merge pull request #7 from openai/codex/update-12-04`，次行 `Add six manuscripts on exotic four-spheres and the accompanying Lean formalization` |
| `leanprover/con-leche` `5dc36dc1` | 2026-11-20T16:06:46Z，message `Merge task #626: compare holds modular and master (v4.36.0)` |
| `leanprover/con-ron` `3f22699b` | 2026-11-21T21:33:49Z，message `Task #169: merge t169-loops` |
| `digama0/lean4lean` `0048ed71` | 2026-11-21T02:30:43Z，message `chore: bump Lean toolchain to v4.34.0` |
| `digama0/lean4lean` `67f63b0c` | 2026-10-10T13:10:41Z，message `fix(primitive): compare primitive types up to metadata` |

**关键一条：(O)⇒(A) 那条时间口径。** `openai/math` 的 `231fff3d` committer date 为 `2026-12-05T01:03:54Z`，页面写「4 December 2026」。按 UTC−5（美东）为 2026-12-04 20:03，按 UTC−8（美西）为 2026-12-04 17:03——**本地日历日下「4 December」成立，但页面同文又声明「All times are UTC」**。这不是日期错，是同一页两套口径。

### 5.2 两个仓库的构建配置

| 项 | OpenAI（`231fff3d`） | Anthropic（`5845c7a2`） |
| :-- | :-- | :-- |
| `lean-toolchain` | `leanprover/lean4:v4.34.1` | `leanprover/lean4:v4.33.1` |
| `lake-manifest.json` 的 mathlib rev | `d13f23b723b8a846827a245b89c10fc7d3f11612` | `0df444a360eaa60ab8c11dca51a86af692955474` |
| package 总数 | **59** | **9** |
| 仓库根 | 10 项：`CONTENTS.md`（655 KB）、`overview.pdf`、`overview.tex`、`preprints/`、`reasoning_traces/`、`lean/`、`history.md`、`README.md`、`LICENSE`、`.github` | 12 项：4 个目录（`ClassicalDifferentialTopology`、`FourManifoldQuotient`、`MonopoleEquations`、`SmoothHandleModel`）、`ExoticFourSphere.lean`、`README.md`、`exotic4sphere.pdf`（2.26 MB）、`outline.pdf`（654 KB）、`lake-manifest.json`、`lakefile.toml`、`lean-toolchain`、`.DS_Store` |
| `.lean` 分布 | `OAI/` 191,168；`ComparatorChallenges/` 686；顶层 2 | `MonopoleEquations/` 5,884；`ClassicalDifferentialTopology/` 337；`FourManifoldQuotient/` 193；`SmoothHandleModel/` 6；顶层 1 |
| `preprints/` | **767 个目录**（README 自报「736 manuscripts organized into 376 families」） | — |
| `reasoning_traces/` | 11 份（含 π 的无理性指数、Mezard–Parisi 公式、Kaplansky 直有限性等） | — |

### 5.3 OpenAI 仓库 README 的原话（引用时最该看的三句）

> This repository contains mathematical manuscripts and supporting proof artifacts **produced by an unnamed internal OpenAI model**.

> This collection includes results at different stages of verification. **Not all have accompanying Lean formalizations.** … **Some of the unformalized results could have issues.**

> In our view, these manuscripts are **best understood as a form of raw research data, rather than polished academic papers**.

同页另有一句定量：「The repository has **~42% top-line results formalized**」。

### 5.4 Anthropic 仓库 README 的原话（读解 §4 要害二的依据）

> This repository contains Lean code for a counterexample to the smooth four-dimensional Poincaré conjecture.
>
> We recommend starting with the [outline of the argument](./outline.pdf). The [full write-up](./exotic4sphere.pdf) is also available. **We do not claim to understand these documents yet; both were produced using Claude.**
>
> **Levent Alpöge produced the Lean code at Anthropic using an internal version of Claude.** Levent shared the code with us (a group of topologists), and we are posting it with his permission.
>
> **Like OpenAI's monopole argument, this approach uses monopoles, but the construction of the exotic 4-sphere is different.** Also, the gauge group here is $`SU(2) \times SU(2) \times U(1) \times U(1)`$, while the OpenAI argument uses $`SU(2)^4`$.

页面 Caveats 引了第二段的前半句（「We do not claim to understand these documents yet」），未引后半句（「both were produced using Claude」），亦未引第四段（两家数学思路同源）。前者是读解 §4 要害二的核心，后者是 §3.2「零共享文件 ≠ 零共享数学」的依据。

### 5.5 主定理文件与公式核对

Anthropic 顶层 `ExoticFourSphere.lean`（667 字节）全文即一层包装：

```lean
import MonopoleEquations.SectionSpacesAndFibreAlgebras.NeckAndEndConditionInstances

open scoped Manifold ContDiff ContinuousMap

namespace MonopoleEquations

theorem existsExoticFourSphere :
    ∃ (M : Type) (_ : TopologicalSpace M) (_ : T2Space M) (_ : SecondCountableTopology M)
      (_ : CompactSpace M) (_ : ChartedSpace (EuclideanSpace ℝ (Fin 4)) M) (_ : IsManifold (𝓡 4) ∞ M),
      Nonempty (M ≃ₕ Metric.sphere (0 : EuclideanSpace ℝ (Fin (4 + 1))) 1) ∧
        IsEmpty (M ≃ₘ^∞⟮𝓡 4, 𝓡 4⟯ Metric.sphere (0 : EuclideanSpace ℝ (Fin (4 + 1))) 1) :=
  (Fact.out : MonopoleEquations.ExistsExoticFourSphere)

end MonopoleEquations
```

与页面 §The statements 所列 (A) 逐字一致；证明体是 `Fact.out`，真正的论证在 `MonopoleEquations/`（5,884 个模块）里。OpenAI 侧 `OAI/Yamabe/FourSphere.lean`（979 字节）与 `ExoticSphere.lean`（1,732 字节）同样与页面 (H) 的定义、定理名逐字一致。

另抽 3 个 Anthropic 源文件，用页面清单里的 sha256 与 GitHub 原件比对，3/3 一致：

| 文件 | 清单哈希前缀 | GitHub 实测 |
| :-- | :-- | :-- |
| `MonopoleEquations/ExponentialDecay/GaugePatchingDerivativeBounds.lean` | `47e21f4bf2ea526c` | 一致 |
| `MonopoleEquations/BubblingCompactness/FiniteRemovableSetExtension.lean` | `59714304ee6c337b` | 一致 |
| `MonopoleEquations/NeckMetricEstimates/ComplexCoordinatesDiagonalMaps.lean` | `76592f8c34359819` | 一致 |

### 5.6 抽样记录（行数外推的输入）

| 组 | 样本数 | 用途 |
| :-- | :-- | :-- |
| `samples.json` 的 `anthropic_42` | 42（MonopoleEquations 24、ClassicalDifferentialTopology 8、FourManifoldQuotient 6、SmoothHandleModel 3、顶层 1） | 分层算字节/行中位，外推总行数 |
| `samples.json` 的 `openai_yamabe_15` | 15（`OAI/Yamabe` 下随机） | 算平均行/文件，与 417,326 ÷ 2,545 = 164.0 对照 |

抽样种子分别为 20261209 与 11；每个样本记「路径、字节、行数」三元组，脚本可离线复算中位与均值。

### 5.7 快照清单

| 文件 | 大小 | 说明 |
| :-- | :-- | :-- |
| `index.html` | 298,794 字节 | 页面原件 |
| `anthropic-source-files.sha256` | 889,719 字节 / 6,429 行 | 页面发布的清单 |
| `openai-source-files.sha256.gz` | 9,205,068 字节 / 解压 192,568 行 | 页面发布的清单 |
| `explicit-statements.out` | 198,336 字节 / 2,745 行 | pp.all 语句输出 |
| `e4s_blobs.json` | 6,429 条 | GitHub 逐目录遍历结果 |
| `samples.json` | 57 条 | 两份抽样 |
| `tool-revisions.txt` | 996 字节 | 全部检查器版本 |

`sha256sum` 校验值随包提供于 `CHECKSUMS.txt`。
