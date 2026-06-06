#!/usr/bin/env python3
"""对比两种 Agent 策略：通过 two-pots 运行 A/B 测试。"""
import subprocess
import sys
import os

two_pots = os.path.join(os.path.dirname(__file__), '..', 'two-pots', 'two_pots.py')

if not os.path.exists(two_pots):
    print("错误：找不到 two-pots 工具，请确认项目路径。")
    print(f"预期路径：{two_pots}")
    sys.exit(1)

cmd = [
    sys.executable, two_pots, '--name', '策略A(小步迭代) vs 策略B(叙事优先)',
    '--cmd-a', 'python3 ' + os.path.join(os.path.dirname(__file__), 'strategy_a.py'),
    '--cmd-b', 'python3 ' + os.path.join(os.path.dirname(__file__), 'strategy_b.py'),
]

result = subprocess.run(cmd, capture_output=False, text=True)
sys.exit(result.returncode)
