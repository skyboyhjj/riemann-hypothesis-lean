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
