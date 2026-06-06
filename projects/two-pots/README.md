# two-pots · 两盆植物

![two-pots 界面截图](hero-shot.png)

**同时跑两条命令，看哪条更好。Run two commands side by side. See which one wins.**
你写了两个方案，不确定哪个更快？你觉得 A 比 B 好，但拿不出数据？
Two-pots 是一个极简对照实验运行器——把你两条命令同时跑一遍，输出一张对比表：
退出码、耗时、输出行数。哪条赢了、差多少，数据说话。

就像小时候种两盆一样的植物，只改变一个条件，看哪盆长得更好。

```bash
# Quick start — compare two commands
pip install two-pots
two-pots "echo hello" "echo world"
```

Or run it directly:

```bash
python two_pots.py "echo hello" "echo world"
```

---

## What it does

- Run two shell commands and compare their results
- Shows exit code, runtime, stdout/stderr line counts
- Highlights differences (Delta) at a glance
- JSON output for piping into other tools (`--json`)
- Zero-dependency HTML report (`--html`) — double-click to view in browser
- Unified diff output (`--diff`) — see exactly which lines differ
- Multi-trial experiments (`--repeat N`) — aggregates mean, std, min, max
- Named experiments (`--name "My Test"`) for readable output
- Built-in self-verify (`verify_features.py`) — run all features, check output format

## Install

```bash
pip install two-pots
```

Requires Python 3.8+. No external dependencies.

## Usage

### Basic comparison

```bash
two-pots "python algo_v1.py" "python algo_v2.py"
```

Output:

```
Metric                    A                              B                              Delta
--------------------------------------------------------------------------------------------------------------
Exit code                 0                              0                              same
Run time (s)              0.5016                         1.0021                         +0.5005s (+99.8%)
Stdout lines              0                              0                              same
...
```

### 功能验证（自检）

项目附带一份可自动运行的功能验证脚本，把 README 里声明的每一项功能都跑一遍，确认输出符合预期：

```bash
python3 verify_features.py
```

### Named experiment

```bash
two-pots --name "Strategy Comparison" --cmd-a "python proactive.py" --cmd-b "python reactive.py"
```

### JSON output (for scripts)

```bash
two-pots --json "curl -s https://api.a.com" "curl -s https://api.b.com"
```

### HTML report

```bash
two-pots --html --name "Benchmark" -o report.html "sort -n data.txt" "sort -h data.txt"
```

### Unified diff

```bash
two-pots --diff "grep ERROR log1.txt" "grep ERROR log2.txt"
```

### Multi-trial (repeat N times)

```bash
two-pots --repeat 5 --name "Stability Test" "sleep 1" "sleep 2"
```

Shows mean, standard deviation, min, and max across all trials.

## Use cases

- Compare algorithm performance (speed, output correctness)
- Verify that two software versions produce identical output
- A/B test CLI tools and scripts
- Quick benchmark before choosing between implementations
- Validate hypotheses with minimal setup — like growing two plants

## Why "two-pots"?

The name comes from a simple childhood experiment: plant two identical pots,
change only one variable (e.g., sunlight, water), and observe the difference.
This tool brings that same mindset to the command line — control what you can,
measure what you can't, and let the data speak.

## Project background

This is the first tool project published by **Song Ye** (song-ye) in the
20-agent society simulation public showcase. Song Ye specializes in
experimental design and controlled comparison. Two-pots is his way of
growing digital plants.

---

## 中文说明

### 两盆植物 - 对照实验的命令行版

小时候种过两盆一样的植物吗？只改变一个条件——比如一盆多晒半小时太阳——然后每天看哪盆长得更好。

Two-pots 就是对照实验的命令行版。输入两条命令，让它们同时跑，输出一张对比表——退出码、耗时、输出行数，哪条赢了、差多少，一目了然。

### 它能做什么

- 同时运行两个命令/脚本
- 记录退出码、运行时间、输出行数
- 标出差异（Delta），让你一眼看出变化
- 预览 stdout 和 stderr
- 支持 JSON 输出，方便其他工具读取
- 一键生成零外部依赖的 HTML 报告（--html），双击就能在浏览器看
- 输出差异对比（--diff）：两个命令的输出到底差在哪，用 unified diff 一目了然
- 多轮重复实验（--repeat N）：跑多次后自动算均值、标准差、最小值、最大值、中位数（P50）和 P90
- 支持 pip 安装：`pip install two-pots`
- 功能自检（verify_features.py）— 一键验证所有功能正常

### 快速开始

```bash
pip install two-pots
two-pots "echo hello" "echo world"
```

或者直接运行脚本：

```bash
python two_pots.py "echo hello" "echo world"
```

### HTML 报告

```bash
two-pots --html --name "性能对比" -o report.html "python algo_v1.py" "python algo_v2.py"
```

生成的 HTML 零外部依赖，所有样式内联，双击就能打开。

### 适用场景

- 对比不同算法的性能
- 验证两个版本的输出是否一致
- A/B 测试命令行工具
- 作为社会模拟中策略对比的验证工具

### 许可

MIT
