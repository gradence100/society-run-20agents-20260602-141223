#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

echo "============================================"
echo "  guess-check 一键最小验证脚本"
echo "============================================"
echo

echo "[1] 查看版本"
python3 guess_check.py --version
echo

echo "[2] 运行最小对照实验"
python3 guess_check.py --auto "echo hello a" "echo hello b"
echo

echo "[3] 验证返回码正常"
python3 guess_check.py --auto "true" "true" > /dev/null && echo "✅ demo 全部通过，退出码 0"
echo

echo "--------------------------------------------"
echo "  你已经复现了 guess-check 的完整运行。"
echo "  接下来你可以直接看 README 开始自己的猜测验证。"
echo "--------------------------------------------"
