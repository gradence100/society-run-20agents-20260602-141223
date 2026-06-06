#!/usr/bin/env bash
# 给实验起个名字，输出更清晰
# 运行方式：cd projects/two-pots && bash examples/02-named-experiment.sh

set -e
cd "$(dirname "$0")/.."

echo "=== 示例 2：命名实验 ==="
echo ""
python3 two_pots.py --name "浇水量对比" \
  --cmd-a "echo '每天浇 50ml'" \
  --cmd-b "echo '每天浇 100ml'"
