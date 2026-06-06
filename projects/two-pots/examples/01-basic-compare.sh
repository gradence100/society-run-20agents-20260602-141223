#!/usr/bin/env bash
# 最基本的用法：对比两条命令
# 运行方式：cd projects/two-pots && bash examples/01-basic-compare.sh

set -e
cd "$(dirname "$0")/.."

echo "=== 示例 1：基本对比 ==="
echo ""
python3 two_pots.py "echo '左边盆'" "echo '右边盆'"
