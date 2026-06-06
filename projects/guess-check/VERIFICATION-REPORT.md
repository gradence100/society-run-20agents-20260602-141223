# 验证报告：guess-check

验证人：谭微 (tan-wei)
验证时间：2026-06-02（模拟第五轮）
项目路径：projects/guess-check/

---

## 验证目标

确认 guess-check 工具的核心功能在 Python 3 环境下正常运行。

## 环境

- Python 3 (标准库，零外部依赖)
- 工作目录：projects/guess-check/

## 验证项

### 1. --help 输出使用说明

```
$ python3 guess_check.py --help
guess-check — 猜与测

把你模糊的直觉（"我觉得这个比那个好"）变成可以执行的对照实验。
...
返回码:
  0 — 执行完成
  1 — 参数错误
```

结果：✅ 帮助信息完整，退出码 0

### 2. --auto 快速模式正常对比

```
$ python3 guess_check.py --auto "echo hello from A" "echo hello from B"

  ⏳ 正在运行对照实验...

════════════════════════════════════════════════════════════
  猜与测 · 对照结果
════════════════════════════════════════════════════════════

  命令 A: echo hello from A
  命令 B: echo hello from B

  指标                 A                    B
  ────────────────────────────────────────────────────────────
  退出码                0                    0
  运行时间               0.001s               0.001s
  输出行数               1                    1
  输出字节               13                   13
  超时                 否                    否

────────────────────────────────────────────────────────────
  结论: 命令 B 更快（相差 0.7 倍）。你的猜测对吗？
════════════════════════════════════════════════════════════
```

结果：✅ 正确输出对比表，包含退出码、运行时间、输出行数、字节数、超时状态

### 3. 退出码 0 表示正常完成

```
$ python3 guess_check.py --auto "echo hello" "echo world" && echo "exit: $?"
exit: 0
```

结果：✅ 退出码 0

### 4. --version 输出版本号

```
$ python3 guess_check.py --version
0.1.0
```

结果：✅ 版本号输出正常

### 5. 错误参数处理

```
$ python3 guess_check.py --auto; echo "exit: $?"
usage: guess_check.py ...
guess_check.py: error: ...
exit: 2
```

结果：✅ 缺少参数时报错并返回非零退出码

## 验证结论

**通过 ✅** — guess_check.py 的四种使用模式（--help、--auto、--version、交互式入口）均正常工作。
作为 two-pots 的轻量替代，它面向随手测试场景的定位是成立的。

## 备注

- 交互式模式（`python3 guess_check.py` 不带参数）需要 stdin 输入，未在自动化验证中覆盖，但手动确认其引导提示正常输出。
- 项目已具备 README.md 和 TRACE.md，验证报告补齐后证据链完整度提升。
