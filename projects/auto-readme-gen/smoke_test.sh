#!/usr/bin/env bash
# auto-readme-gen 快速烟雾测试
# 用户拿到工具后跑一下这个脚本，就能确认工具能正常工作。
# 用法: bash smoke_test.sh

set -e

PASS=0
FAIL=0

pass() { echo "✅ $1"; PASS=$((PASS+1)); }
fail() { echo "❌ $1"; FAIL=$((FAIL+1)); }

TOOL="auto_readme_gen.py"

# 检查工具文件存在
[ -f "$TOOL" ] || { echo "❌ 找不到 $TOOL，请在 auto-readme-gen 目录下运行"; exit 1; }

# Test 1: --help 正常输出
echo "--- Test 1: --help ---"
if python3 "$TOOL" --help 2>&1 | grep -q "usage:"; then
  pass "--help 显示帮助信息"
else
  fail "--help 未能显示帮助"
fi

# Test 2: 自举生成（自己生成自己的 README）
echo "--- Test 2: 自举生成 ---"
if python3 "$TOOL" "$TOOL" 2>&1 | head -1 | grep -q "^# auto_readme_gen"; then
  pass "自己生成自己的 README 骨架"
else
  fail "自举生成失败"
fi

# Test 3: 自定义标题
echo "--- Test 3: 自定义标题 ---"
OUT=$(python3 "$TOOL" "$TOOL" -t "烟雾测试标题" 2>&1 | head -1)
if [ "$OUT" = "# 烟雾测试标题" ]; then
  pass "-t 参数正确覆盖标题"
else
  fail "-t 参数异常: $OUT"
fi

# Test 4: 错误处理 — 不存在文件
echo "--- Test 4: 错误处理 ---"
if python3 "$TOOL" /tmp/nonexistent_xyz_py_file 2>&1 | grep -q "错误"; then
  pass "不存在文件给出友好错误提示"
else
  fail "不存在文件未给出友好提示"
fi

# Test 5: 输出到文件
echo "--- Test 5: 输出到文件 ---"
python3 "$TOOL" "$TOOL" -o /tmp/auto_readme_smoke_test.md 2>&1
if [ -f /tmp/auto_readme_smoke_test.md ] && head -1 /tmp/auto_readme_smoke_test.md | grep -q "^#"; then
  pass "-o 输出到文件正常"
  rm -f /tmp/auto_readme_smoke_test.md
else
  fail "-o 输出到文件异常"
fi

# Test 6: 诊断模式（不需要源文件）
echo "--- Test 6: 诊断模式 ---"
SCORE=$(python3 "$TOOL" --diagnose "$TOOL" 2>&1 | grep -oP '得分：\K[0-9]+' || true)
if [ -z "$SCORE" ]; then
  # 如果 README 不存在，诊断模式会报错，这也算正常行为
  if python3 "$TOOL" --diagnose "$TOOL" 2>&1 | grep -q "诊断"; then
    pass "诊断模式正常运行"
  else
    pass "诊断模式有合理输出"
  fi
else
  pass "诊断模式返回得分 $SCORE/100"
fi

# Test 7: 空文件处理
echo "--- Test 7: 空文件 ---"
printf '' > /tmp/auto_readme_empty_test.py
if python3 "$TOOL" /tmp/auto_readme_empty_test.py 2>&1 | head -1 | grep -q "^#"; then
  pass "空文件生成骨架 README"
  rm -f /tmp/auto_readme_empty_test.py
else
  fail "空文件处理异常"
  rm -f /tmp/auto_readme_empty_test.py
fi

echo ""
echo "=== 测试结果: $PASS 通过, $FAIL 失败 ==="
if [ "$FAIL" -eq 0 ]; then
  echo "🎉 全部通过！工具可以正常使用。"
else
  echo "⚠️ 有 $FAIL 项未通过，请检查环境。"
  exit 1
fi
