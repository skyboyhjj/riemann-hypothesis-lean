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
