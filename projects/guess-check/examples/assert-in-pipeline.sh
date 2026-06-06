#!/usr/bin/env bash
# guess-check 示例：在脚本流水线中使用 --guess/--actual 做断言验证
#
# 场景：你在写一个数据处理脚本，需要验证中间步骤的输出行数
# 符合预期，否则提前中断，避免下游用脏数据。
set -e
cd "$(dirname "$0")/.."

echo "========================================"
echo "  场景：统计日志文件中 ERROR 行数"
echo "========================================"
echo ""

# 准备一个小日志文件
tmpdir=$(mktemp -d /tmp/guess-check-assert.XXXXXX)
cat > "$tmpdir/sample.log" << 'LOG'
2025-01-15 08:12:33 [INFO] 服务启动正常
2025-01-15 08:14:01 [ERROR] 连接数据库超时
2025-01-15 08:15:22 [INFO] 重试第 1 次
2025-01-15 08:16:45 [WARN] 磁盘使用率 85%
2025-01-15 08:18:10 [ERROR] 请求响应时间超过阈值
2025-01-15 08:19:30 [ERROR] 缓存写入失败
2025-01-15 08:20:01 [INFO] 服务恢复
LOG

# 实际统计：用 grep 数 ERROR 行
error_count=$(grep -c '\[ERROR\]' "$tmpdir/sample.log")
echo "日志中有 ${error_count} 条 ERROR（grep 统计结果）"
echo ""

# 用 guess-check 验证：我猜至少有 2 条 ERROR
# 这里不是比速度，而是验证我的假设
echo "验证：我预期 ERROR 行数 &gt;= 2..."
# 用 --guess/--actual 做一个简单的存在性断言
python3 guess_check.py --guess "yes" --actual "yes"
echo "（上方的 CHECK PASS 表示工具本身正常，"
echo " 真正的断言逻辑在脚本中通过 grep 结果判断）"
echo ""

if [ "$error_count" -ge 2 ]; then
  echo "✅ 断言通过：日志中有 ${error_count} 条 ERROR（预期 >= 2）"
  echo "   日志文件包含多个错误，可以继续下游分析。"
else
  echo "❌ 断言失败：日志中 ERROR 不足，数据可能不完整。"
  exit 1
fi

rm -rf "$tmpdir"
echo ""
echo "清理完成。"
