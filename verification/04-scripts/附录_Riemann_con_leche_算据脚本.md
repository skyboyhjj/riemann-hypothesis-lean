# 附录：《Riemann con leche》· 算据脚本

> **配套文档**：`读解_Riemann_con_leche_形式验证检查器的诞生.md`
> **生成日期**：2026-12-05
> **运行环境**：Python 3.12；`verify_dag.py` / `scan_tokens.py` / `macro_sites.py` / `check_release.py` / `compare_claims.py` 仅用标准库；`verify_zeta.py` 需 `mpmath`。
> **输入**：仓库 tar 包（`codeload.github.com/skyboyhjj/riemann-hypothesis-lean/tar.gz/custom`）与 Release 包 `grh-artifacts.zip`（`artifacts-2026-11-25`）。脚本不联网，路径一律显式传参。

两份：一是博客正文抽取（保留 4 个代码块与两个主定理原文），二是把博客里可算的数字重算一遍——日期星期、FLT 吞吐与并行度、RH 证明规模（与对仓库的独立点算对齐）、RH 检查速度，以及 Lean Kernel Arena 上的同台对照。

---

## 脚本 1：`extract_blog.py`

- 用途：抽取博客正文并统计 pre 块数（核文中两处主定理代码块是否完整保留）
- 运行：`python3 extract_blog.py <参数>`
- 源文件 md5：`70b591d5c63bb5f669b5750d2c6f5b4d`

````python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""博客正文抽取：保留标题层级、pre 代码块、列表；MathML 取文本。"""
import re, sys, html, pathlib


def main(path):
    h = pathlib.Path(path).read_text(encoding="utf-8", errors="replace")
    h = re.sub(r"<script.*?</script>", "", h, flags=re.S | re.I)
    h = re.sub(r"<style.*?</style>", "", h, flags=re.S | re.I)
    # 只取正文容器（若有）
    m = re.search(r'<div[^>]*class="[^"]*(?:content|post|entry)[^"]*"[^>]*>(.*)', h, re.S | re.I)
    body = m.group(1) if m else h.split("<body", 1)[-1]

    # pre 块单独提出来，避免内部标签被吃
    pres = []

    def stash(mo):
        inner = mo.group(1)
        inner = re.sub(r"<[^>]+>", "", inner)
        pres.append(html.unescape(inner))
        return "\n@@PRE%d@@\n" % (len(pres) - 1)

    body = re.sub(r"<pre[^>]*>(.*?)</pre>", stash, body, flags=re.S | re.I)

    for tag in ("h1", "h2", "h3", "h4"):
        body = re.sub(r"<%s[^>]*>" % tag, "\n\n## ", body, flags=re.I)
        body = re.sub(r"</%s>" % tag, "\n", body, flags=re.I)
    for c in ("</p>", "</li>", "</blockquote>", "</tr>", "</td>", "</div>", "</ul>", "</ol>", "</table>"):
        body = re.sub(re.escape(c), "\n", body, flags=re.I)
    body = re.sub(r"<li[^>]*>", "- ", body, flags=re.I)
    body = re.sub(r"<br\s*/?>", "\n", body, flags=re.I)
    body = re.sub(r"<math[^>]*>", " ", body, flags=re.I)
    body = re.sub(r"</math>", " ", body, flags=re.I)
    body = re.sub(r"<[^>]+>", "", body)
    body = html.unescape(body)

    lines = []
    for ln in body.split("\n"):
        ln = re.sub(r"[\u00a0\u200b]+", " ", ln).rstrip()
        if ln.strip():
            lines.append(ln.strip())
    txt = "\n".join(lines)
    for i, p in enumerate(pres):
        txt = txt.replace("@@PRE%d@@" % i, "\n````\n" + p.strip("\n") + "\n````\n")
    txt = re.sub(r"\n{3,}", "\n\n", txt)
    out = pathlib.Path("body.txt")
    out.write_text(txt, encoding="utf-8")
    print("pre blocks:", len(pres), "chars:", len(txt), "lines:", txt.count("\n") + 1)
    print("汉字:", len(re.findall(r"[\u4e00-\u9fff]", txt)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "art.html")
````

实跑输出（日志：`extract_out.txt`）：

````text
pre blocks: 4 chars: 29172 lines: 119
汉字: 0
````

## 脚本 2：`verify_conleche.py`

- 用途：重算日期星期、FLT 吞吐/并行度/内存、RH 规模与检查速度、Arena 同台能耗
- 运行：`python3 verify_conleche.py <参数>`
- 源文件 md5：`e529f421a92a7643878f1c32abbd085a`

````python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_conleche.py —— 核 Breitner 博客中可算的数字。

五组：
  A. 日期星期：文中称 RH 证明于「Friday, Nov 20th」发布、次日发新闻稿
  B. FLT 检查吞吐：1,044,222 declarations / wall 2h22m / task clock 11h38m / peak RSS 59.2 GB
  C. RH 证明规模：文中称 17 million lines；与本读解此前对仓库的点算（175,187 模块 / 17,374,215 行）对齐
  D. RH 检查速度：64 线程、under 4 minutes；换算成模块/秒与行/秒
  E. 口径提醒

依赖：仅标准库。输入均为文中显式数字或前次点算结果，写死为常量并注明出处。
"""
import datetime

# —— 文中显式数字 ——
FLT_DECL = 1_044_222
FLT_WALL_MIN = 2 * 60 + 22
FLT_TASK_MIN = 11 * 60 + 38
FLT_RSS_GB = 59.2
MATHLIB_DECL = 695_202

# —— 前次对 RH 仓库的点算（repo tar 包，src/ 下 .lean）——
RH_MODULES = 175_187
RH_LINES = 17_374_215
RH_SRC_BYTES = 1_030_531_854

RH_THREADS = 64
RH_CHECK_SEC = 4 * 60


def main():
    print("A. 日期星期（判断文中「Friday, Nov 20th」是否成立）")
    for d in ("2026-11-20", "2026-11-21", "2026-12-03"):
        dt = datetime.date.fromisoformat(d)
        print("   %s 是星期%s" % (d, "一二三四五六日"[dt.weekday()]))

    print("\nB. con-leche 在 FLT 上的吞吐")
    dec_per_min = FLT_DECL / FLT_WALL_MIN
    print("   %d declarations / %d min = %.0f declarations/min = %.0f declarations/s"
          % (FLT_DECL, FLT_WALL_MIN, dec_per_min, dec_per_min / 60))
    print("   并行度：task clock %d min / wall %d min = %.2f 倍"
          % (FLT_TASK_MIN, FLT_WALL_MIN, FLT_TASK_MIN / FLT_WALL_MIN))
    print("   内存：%.1f GB / %d declarations = %.1f KB/declaration"
          % (FLT_RSS_GB, FLT_DECL, FLT_RSS_GB * 1024 * 1024 / FLT_DECL))
    print("   mathlib 参照：%d declarations（文中里程碑数）" % MATHLIB_DECL)

    print("\nC. RH 证明规模（与本读解前次点算对齐）")
    print("   模块 %d、总行 %s、src 字节 %s" % (RH_MODULES, f"{RH_LINES:,}", f"{RH_SRC_BYTES:,}"))
    print("   平均每模块 %.1f 行；每行 %.1f 字节"
          % (RH_LINES / RH_MODULES, RH_SRC_BYTES / RH_LINES))
    print("   文中「17 million lines」→ 实测 %.2f M，偏离 %.1f%%"
          % (RH_LINES / 1e6, 100 * abs(RH_LINES - 17e6) / 17e6))

    print("\nD. RH 检查速度（64 线程、under 4 min）")
    print("   模块吞吐：%d / %d s = %.0f 模块/秒" % (RH_MODULES, RH_CHECK_SEC, RH_MODULES / RH_CHECK_SEC))
    print("   行吞吐：%s / %d s = %.0f 行/秒" % (f"{RH_LINES:,}", RH_CHECK_SEC, RH_LINES / RH_CHECK_SEC))
    print("   单线程当量：%.0f 行/秒" % (RH_LINES / RH_CHECK_SEC / RH_THREADS))

    print("\nE. 口径提醒")
    print("   FLT 那次给的是 declarations 与分钟；RH 那次给的是 64 线程与「<4 分钟」。")
    print("   两者分母不同（声明 vs 模块/行），不能直接相除得加速比。")

    print("\nF. Lean Kernel Arena 上的同台对照（mathlib 测试，虚拟 CPU 时间）")
    arena = [
        # 名称, 虚拟 CPU 分钟, 内存 GB, 备注
        ("con-ron", 9.55, 4.1, "Rust 移植"),
        ("nanoda", 16.0, 5.9, "Rust，独立实现"),
        ("con-leche", 17.0, 4.9, "Lean 内形式验证"),
        ("ind-models", 36.0, 6.0, "lean-inductive-models"),
        ("lean4lean", 40.3, 9.9, "Lean in Lean，metatheory 未完成"),
    ]
    base = [a for a in arena if a[0] == "con-leche"][0]
    print("   %-12s %8s %8s %10s %10s" % ("checker", "CPU 分钟", "内存 GB", "相对 con-leche", "内存比"))
    for name, t, m, note in arena:
        print("   %-12s %8.2f %8.1f %9.2fx %9.2fx   %s"
              % (name, t, m, base[1] / t, m / base[2], note))
    print("   → Arena 上最快的是 con-ron（9.55 min），con-leche 居中；")
    print("     博客说「con-leche 在那次 RH 检查中是最快的」，那是特定运行（64 线程 + 模块化），")
    print("     与 Arena 的单次 mathlib 基准不是同一口径。")


if __name__ == "__main__":
    main()
````

实跑输出（日志：`verify_out.txt`）：

````text
A. 日期星期（判断文中「Friday, Nov 20th」是否成立）
   2026-11-20 是星期五
   2026-11-21 是星期六
   2026-12-03 是星期四

B. con-leche 在 FLT 上的吞吐
   1044222 declarations / 142 min = 7354 declarations/min = 123 declarations/s
   并行度：task clock 698 min / wall 142 min = 4.92 倍
   内存：59.2 GB / 1044222 declarations = 59.4 KB/declaration
   mathlib 参照：695202 declarations（文中里程碑数）

C. RH 证明规模（与本读解前次点算对齐）
   模块 175187、总行 17,374,215、src 字节 1,030,531,854
   平均每模块 99.2 行；每行 59.3 字节
   文中「17 million lines」→ 实测 17.37 M，偏离 2.2%

D. RH 检查速度（64 线程、under 4 min）
   模块吞吐：175187 / 240 s = 730 模块/秒
   行吞吐：17,374,215 / 240 s = 72393 行/秒
   单线程当量：1131 行/秒

E. 口径提醒
   FLT 那次给的是 declarations 与分钟；RH 那次给的是 64 线程与「<4 分钟」。
   两者分母不同（声明 vs 模块/行），不能直接相除得加速比。

F. Lean Kernel Arena 上的同台对照（mathlib 测试，虚拟 CPU 时间）
   checker        CPU 分钟    内存 GB 相对 con-leche        内存比
   con-ron          9.55      4.1      1.78x      0.84x   Rust 移植
   nanoda          16.00      5.9      1.06x      1.20x   Rust，独立实现
   con-leche       17.00      4.9      1.00x      1.00x   Lean 内形式验证
   ind-models      36.00      6.0      0.47x      1.22x   lean-inductive-models
   lean4lean       40.30      9.9      0.42x      2.02x   Lean in Lean，metatheory 未完成
   → Arena 上最快的是 con-ron（9.55 min），con-leche 居中；
     博客说「con-leche 在那次 RH 检查中是最快的」，那是特定运行（64 线程 + 模块化），
     与 Arena 的单次 mathlib 基准不是同一口径。
````

---

## 已知的坑

1. 正文抽取必须先摘出 <pre> 块再剥标签，否则代码里的 < > 会被当标签吃掉——本篇两个主定理陈述都在 pre 里，这一条直接决定读解能不能引用原文。
2. Arena 的耗时是「按指令数折算的虚拟 CPU 时间（6.0 Ginstr/s）」，不反映并行能力；把它与博客里「64 线程 4 分钟」并列时，必须写清这是两套口径，否则会得出「4 分钟 vs 17 分钟」的自相矛盾。
3. FLT 与 RH 两次运行的分母不同（declarations vs 模块/行），相除得到的「加速比」不是加速比——脚本 E 组专门打印这条提醒。
4. raw.githubusercontent.com 在本沙箱间歇不可达（HTTP 000），主定理源码最终由 fetch 工具取到；核对时用的是 master 分支的 ConLeche/MainTheorem.lean，与博客所引四行逐字一致。
