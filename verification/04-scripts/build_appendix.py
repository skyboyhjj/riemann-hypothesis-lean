#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_appendix.py —— 多脚本算据附录装配器（逐字节嵌入 + 内嵌实跑输出 + 抽回自校验）。

用法：
    python3 build_appendix.py --out 附录_xxx.md --doc 读解_xxx.md \
        --item verify_dag.py:dag_out.txt:用途一句话 \
        --item scan_tokens.py:scan_out.txt:用途一句话 ...

规则：
  - 代码块内容直接从源文件读取后写入，绝不手抄；
  - 每段输出旁边注明来源（实跑日志文件名）；
  - 写完后把围栏内的代码抽回来，与源文件逐字节比对，不一致即报错退出。
"""
import argparse, hashlib, re, sys, datetime, pathlib


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--doc", required=True)
    ap.add_argument("--title", default="附录：RH / VERIFY 验证站 · 算据脚本")
    ap.add_argument("--intro", default="本附录收录读解用到的六份算据脚本与其实跑输出。")
    ap.add_argument("--item", action="append", required=True,
                    help="src:log:用途")
    ap.add_argument("--pitfalls", default="")
    a = ap.parse_args()

    items = []
    for spec in a.item:
        parts = spec.split(":", 2)
        if len(parts) != 3:
            print("ERROR: --item 需要 src:log:用途 三段", file=sys.stderr)
            return 2
        src, log, use = parts
        if not pathlib.Path(src).exists():
            print("ERROR: 源文件缺失 %s" % src, file=sys.stderr)
            return 2
        if not pathlib.Path(log).exists():
            print("ERROR: 日志缺失 %s（先实跑一次并重定向保存）" % log, file=sys.stderr)
            return 2
        items.append((pathlib.Path(src), pathlib.Path(log), use))

    today = datetime.date.today().isoformat()
    out = [f"# {a.title}\n",
           f"> **配套文档**：`{a.doc}`",
           f"> **生成日期**：{today}",
           f"> **运行环境**：Python 3.12；`verify_dag.py` / `scan_tokens.py` / `macro_sites.py` / "
           f"`check_release.py` / `compare_claims.py` 仅用标准库；`verify_zeta.py` 需 `mpmath`。",
           f"> **输入**：仓库 tar 包（`codeload.github.com/skyboyhjj/riemann-hypothesis-lean/tar.gz/custom`）"
           f"与 Release 包 `grh-artifacts.zip`（`artifacts-2026-11-25`）。脚本不联网，路径一律显式传参。",
           "", a.intro, "", "---", ""]

    embeds = []
    for i, (src, log, use) in enumerate(items, 1):
        code = src.read_text(encoding="utf-8")
        md5 = hashlib.md5(src.read_bytes()).hexdigest()
        out.append(f"## 脚本 {i}：`{src.name}`\n")
        out.append(f"- 用途：{use}")
        out.append(f"- 运行：`python3 {src.name} <参数>`")
        out.append(f"- 源文件 md5：`{md5}`")
        out.append("")
        out.append("````python")
        out.append(code.rstrip("\n"))
        out.append("````")
        out.append("")
        out.append(f"实跑输出（日志：`{log.name}`）：")
        out.append("")
        out.append("````text")
        out.append(log.read_text(encoding="utf-8").rstrip("\n"))
        out.append("````")
        out.append("")
        embeds.append((src, code.rstrip("\n")))

    if a.pitfalls:
        out.append("---\n\n## 已知的坑\n")
        out.append(a.pitfalls)

    text = "\n".join(out) + "\n"
    pathlib.Path(a.out).write_text(text, encoding="utf-8")

    # 自校验：抽回四反引号围栏内的 python 代码块，与源文件逐字节比对
    blocks = re.findall(r"````python\n(.*?)\n````", text, flags=re.S)
    if len(blocks) != len(embeds):
        print("SELF-CHECK FAILED: 抽回 %d 块，期望 %d" % (len(blocks), len(embeds)), file=sys.stderr)
        return 3
    for (src, code), got in zip(embeds, blocks):
        if got != code:
            print("SELF-CHECK FAILED: %s 抽回内容与源文件不一致" % src.name, file=sys.stderr)
            return 3
    print("written %s (%d 字节, %d 脚本，自校验通过)" % (a.out, len(text.encode()), len(embeds)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
