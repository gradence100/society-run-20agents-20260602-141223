#!/usr/bin/env bash
# 生成一份零外部依赖的自包含 HTML 对照报告
cd "$(dirname "$0")/.."
OUT="examples/out-simple-report.html"
echo "Generating standalone HTML report -> $OUT"
python3 two_pots.py \
  --html \
  --name "HTML Demo: echo vs sleep" \
  -o "$OUT" \
  "echo immediate" \
  "sleep 0.2 && echo delayed"
echo
echo "Wrote: $OUT"
echo "Open it in your browser to view the full comparison report."
