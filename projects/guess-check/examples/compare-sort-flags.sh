#!/usr/bin/env bash
# guess-check 示例：对比 sort -n 和 sort -h
#
# 场景：你有一个混合了数值和单位的文件（比如 du 的输出），
# 想知道 sort -n（按数值排序）和 sort -h（按人类可读数值排序）哪个更快。
set -e
cd "$(dirname "$0")/.."

# 生成测试数据：混合了 KB/MB/GB 单位的文件大小列表
echo "生成测试数据..."
tmpfile=$(mktemp /tmp/guess-check-sort-data.XXXXXX)
for i in {1..1000}; do
  # 随机生成类似 du -h 的输出
  case $((RANDOM % 3)) in
    0) echo "$((RANDOM % 999 + 1))K  file_${i}.log" ;;
    1) echo "$((RANDOM % 999 + 1))M  file_${i}.log" ;;
    2) echo "$((RANDOM % 99 + 1))G  file_${i}.log" ;;
  esac
done > "$tmpfile"

echo ""
echo "对比 sort -n（按数值） vs sort -h（按人类可读数值）："
echo "测试文件: $(wc -l < "$tmpfile") 行"
echo ""
python3 guess_check.py --auto "sort -n '$tmpfile' > /dev/null" "sort -h '$tmpfile' > /dev/null"

rm -f "$tmpfile"
