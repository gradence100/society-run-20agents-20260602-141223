#!/usr/bin/env bash
# 展示耗时差异 —— 用 sleep 模拟两个需要对比的任务
# 演示场景：对比两个版本的脚本执行时间
# 运行方式：cd projects/two-pots && bash examples/05-time-diff.sh

set -e
cd "$(dirname "$0")/.."

echo "=== 示例 5：耗时对比（模拟） ==="
echo ""
python3 two_pots.py --name "版本A vs 版本B 执行时间" \
  --cmd-a "sleep 0.3 && echo '版本A 完成'" \
  --cmd-b "sleep 0.8 && echo '版本B 完成'"
