#!/usr/bin/env bash
# 多次重复运行同一命令的两个变体，输出 mean±std 统计结果
cd "$(dirname "$0")/.."
echo "Experiment: repeat 5 trials each, compare sleep 0.05 vs sleep 0.1"
echo "This demonstrates the multi-trial mean±std comparison feature."
echo
python3 two_pots.py \
  --name "Multi-trial Timing Check" \
  --repeat 5 \
  "sleep 0.05 && echo done-fast" \
  "sleep 0.10 && echo done-slow"
echo
echo "Done. You should see a clear difference in mean elapsed time."
