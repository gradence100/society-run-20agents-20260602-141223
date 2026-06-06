#!/usr/bin/env bash
# JSON 输出模式，方便其他工具或脚本读取结果
# 运行方式：cd projects/two-pots && bash examples/03-json-output.sh

set -e
cd "$(dirname "$0")/.."

echo "=== 示例 3：JSON 输出 ==="
echo ""
python3 two_pots.py --json \
  --cmd-a "echo '结构化数据'" \
  --cmd-b "echo '便于程序读取'"

echo ""
echo "提示：JSON 输出可以 pipe 给 jq 或其他工具做进一步处理"
echo "  python3 two_pots.py --json 'ls' 'pwd' | jq '.[].elapsed_sec'"
