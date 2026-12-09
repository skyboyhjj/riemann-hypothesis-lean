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
