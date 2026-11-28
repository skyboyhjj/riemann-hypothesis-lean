#!/usr/bin/env bash
# 核 Lean 源码中的「危险 token」：占位/绕过/不安全原语
# 用途：方向 B「核 New/ 是否隐式占位」——字面层扫描
# 用法：bash scan_danger_tokens.sh <src目录>
set -uo pipefail

SRC="${1:-src}"
TOKENS="sorry|admit|axiom|unsafe|native_decide|run_cmd"

echo "== 危险 token 扫描 =="
echo "目标目录：$SRC"
echo "token：$TOKENS"
echo

echo "== 整词匹配（真实关键字，逐文件）=="
grep -rnE "\b(${TOKENS})\b" "$SRC" --include='*.lean' || echo "(无整词命中)"

echo
echo "== 注释行内出现（非关键字，供人工复核，避免误判）=="
grep -rnE -- "--.*(${TOKENS})" "$SRC" --include='*.lean' || echo "(无注释行命中)"

echo
echo "== 统计 =="
echo -n "模块数："; find "$SRC" -name '*.lean' | wc -l
echo -n "总行数："; find "$SRC" -name '*.lean' -exec cat {} + | wc -l
for t in sorry admit axiom unsafe native_decide run_cmd; do
  echo -n "  $t 整词命中数："; grep -rnoE "\b${t}\b" "$SRC" --include='*.lean' | wc -l
done
