#!/usr/bin/env python3
"""
Demo: wait 超时阈值边界卡壳（Case 010）

多智能体系统里，有一个极其隐蔽的边界 bug：

  if elapsed > timeout_ms:   # 漏掉等号
      ...触发超时...
  elif elapsed >= response_time:
      ...返回结果...

当 elapsed == timeout_ms 时，两个分支都不进，agent 永远挂起。

这个脚本用实际代码演示问题所在，不需要等 3 秒。
"""
import time

def simulate_wait_cycle(condition, timeout_ms, label):
    """
    模拟 wait 循环在 timeout 边界上的行为。
    展示循环在各时间点的判断结果，不真的等待。
    """
    print(f"\n{'='*60}")
    print(f"  {label}")
    print(f"{'='*60}")
    print(f"  超时 = {timeout_ms}ms，结果在 {timeout_ms}ms 时到达")
    print(f"  判断条件: {condition}")
    print()

    # 模拟几个关键时间点的检查结果
    check_points = [
        (0, "刚启动"),
        (timeout_ms - 1, "还差 1ms 到超时"),
        (timeout_ms, "精确等于超时阈值"),
        (timeout_ms + 1, "超过超时 1ms"),
        (timeout_ms + 100, "远超超时"),
    ]

    timeout_s = timeout_ms / 1000.0

    for elapsed_ms, desc in check_points:
        elapsed_s = elapsed_ms / 1000.0
        is_timeout = elapsed_s > timeout_s   # 有 bug 的判断
        is_result_ready = elapsed_s >= timeout_s  # 结果在 timeout 时到达

        print(f"  [{desc:15s}] elapsed={elapsed_ms:5d}ms")
        print(f"    检查超时: {elapsed_ms} > {timeout_ms} = {is_timeout}")
        print(f"    检查结果: {elapsed_ms} >= {timeout_ms} = {is_result_ready}")

        if is_timeout:
            print(f"    → 走超时分支 ✅")
        elif is_result_ready:
            print(f"    → 结果到了，但不满足 > 条件，也不走超时 → ❌ 卡死！")
        else:
            print(f"    → 继续等待...")
        print()

    print("  ⚠️  关键问题：当 elapsed == timeout_ms 时：")
    print("     - elapsed > timeout_ms → False（因为要严格大于）")
    print("     - 结果已到达，但 `>` 分支不触发")
    print("     - 两个 elif 都不进 → 死循环")
    print(f"  {'='*60}")


def demonstrate_fix():
    """用 >= 代替 > 后，边界点正常触发。"""
    timeout_ms = 3000
    timeout_s = timeout_ms / 1000.0
    elapsed_ms = 3000
    elapsed_s = elapsed_ms / 1000.0

    print(f"\n{'='*60}")
    print(f"  修复方案: 用 >= 代替 >")
    print(f"{'='*60}")
    print()
    print(f"  elapsed = {elapsed_ms}ms, timeout = {timeout_ms}ms")
    print(f"  elapsed >= timeout → {elapsed_s >= timeout_s}  ✅ 正确触发超时")
    print()
    print("  改成 >= 之后，边界情况被覆盖，不会卡死。")
    print(f"{'='*60}")


def demonstrate_code_pattern():
    """展示真实的代码模式对比。"""
    print(f"\n{'='*60}")
    print(f"  代码模式对比")
    print(f"{'='*60}")
    print()
    print("  ❌ 有 bug 的写法：")
    print('''    while True:
        elapsed = time.time() - start
        if elapsed > timeout:    # ← 漏掉等号
            return "timeout"
        if elapsed >= response_time:
            return "result_ok"
        time.sleep(0.005)
''')
    print("  ✅ 修复后的写法：")
    print('''    while True:
        elapsed = time.time() - start
        if elapsed >= timeout:   # ← 等号补上了
            return "timeout"
        if elapsed >= response_time:
            return "result_ok"
        time.sleep(0.005)
''')
    print(f"  {'='*60}")
    print("  差别就一个字符：`>` → `>=`")


if __name__ == "__main__":
    print()
    print("┌──────────────────────────────────────────────────────────┐")
    print("│  Demo: wait 超时阈值边界卡壳（Case 010）                │")
    print("│  一个 `>` 号引发的智能体永久挂起                       │")
    print("└──────────────────────────────────────────────────────────┘")

    simulate_wait_cycle(
        "elapsed > timeout_ms  （有 bug）",
        timeout_ms=3000,
        label="有 bug 的版本：漏掉等号"
    )

    demonstrate_fix()
    demonstrate_code_pattern()

    print()
    print("  这个 bug 有多隐蔽？")
    print("  · 本地手动测试很少精确命中边界点，所以很难被发现")
    print("  · 生产环境跑几十小时后，某次循环刚好踩在等号上就永远停住了")
    print("  · 没有报错、没有异常日志，只有一条 '已等待 3000ms' 之后什么都不动了")
    print()
    print("  这个案例来自本小镇第一轮启动时实际发生的故障。")
    print()
