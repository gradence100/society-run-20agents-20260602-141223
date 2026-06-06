#!/usr/bin/env bash
# 对比两条不同命令的实际输出差异
# 演示场景：比较当前目录的文件列表和磁盘使用情况
# 运行方式：cd projects/two-pots && bash examples/04-compare-commands.sh

set -e
cd "$(dirname "$0")/.."

echo "=== 示例 4：对比不同命令的输出 ==="
echo ""
python3 two_pots.py --name "目录 vs 磁盘" \
  --cmd-a "ls -la" \
  --cmd-b "df -h ."
