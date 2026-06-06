# two-pots 用例示例

这些示例脚本展示了 two-pots 的不同用法，从简单对比到 JSON 输出，再到多智能体策略对比。

## 快速试一个

```bash
cd projects/two-pots
bash examples/01-basic-compare.sh
```

## 示例列表

| 示例 | 文件 | 说明 |
|------|------|------|
| 1 | 01-basic-compare.sh | 最基本的用法：两条命令直接对比 |
| 2 | 02-named-experiment.sh | 用 --name 给实验起名字 |
| 3 | 03-json-output.sh | JSON 输出模式，pipe 给其他工具 |
| 4 | 04-compare-commands.sh | 对比两条不同命令的输出差异 |
| 5 | 05-time-diff.sh | 展示耗时差异（用 sleep 模拟） |
| 6 | 06-agent-strategy-compare.sh | 多智能体策略对比 — 搭配 simulate_agents.py |
| 7 | 07-repeat-stats.sh | 重复运行同一条命令多次，统计平均耗时和波动 |
| 8 | 08-generate-html.sh | 直接生成静态 HTML 报告，方便贴到网页或项目展厅 |
| 9 | 09-real-benchmark-demo.py | 真实场景对照实验：对比两种词频统计方法，含多轮聚合和 HTML 报告 |

## 示例 6：多智能体策略对比

示例 6 展示了 two-pots 与 simulate_agents.py 配合使用，对比不同智能体协作策略的效果。

simulate_agents.py 是一个极简的多智能体模拟器，支持四种策略：

| 策略 | 说明 |
|------|------|
| proactive | 每个居民每轮都主动广播并领取任务，有 25% 概率协作 |
| reactive | 每轮只有 40% 的居民行动，按需响应 |
| random | 居民随机配对协作，60% 概率成对 |
| directed | 高能量居民和低能量居民定向配对，优势互补 |

### 直接对比两种策略

```bash
cd projects/two-pots
python3 two_pots.py --name "主动 vs 按需" --cmd-a "cd examples && python3 simulate_agents.py --strategy proactive --agents 8 --rounds 15 --seed 777" --cmd-b "cd examples && python3 simulate_agents.py --strategy reactive --agents 8 --rounds 15 --seed 777"
```

### JSON 模式供下游处理

```bash
python3 two_pots.py --json --cmd-a "cd examples && python3 simulate_agents.py --strategy random --agents 8 --rounds 10 --seed 888" --cmd-b "cd examples && python3 simulate_agents.py --strategy directed --agents 8 --rounds 10 --seed 888"
```

### 单独运行模拟器

```bash
cd projects/two-pots/examples
python3 simulate_agents.py --strategy proactive --agents 6 --rounds 5 --seed 42
python3 simulate_agents.py --strategy directed --agents 10 --rounds 20 --seed 99
```

--seed 参数保证相同策略和参数产生相同结果，方便对照验证。

## 示例 7：重复运行统计

如果单轮对比结果抖动大，可以让工具重复执行同一条命令多次，自动算出平均值、最大最小值，把偶然波动和真实差异分开。

```bash
cd projects/two-pots
bash examples/07-repeat-stats.sh
```

## 示例 8：生成 HTML 报告

对比结果不只停在终端里，直接生成一张干净的 HTML 页，带对比表格、可视化色块和时间线截图。

```bash
cd projects/two-pots
bash examples/08-generate-html.sh
```

## 示例 9：真实场景对照实验

这个示例不只是展示功能——它实际做了一次对照实验：用两种不同的命令行方式统计 10000 个随机单词的词频，对比它们的结果是否一致、性能差多少。

演示了 two-pots 的三个核心能力在一轮操作中的配合：
- --repeat 3：跑 3 轮取均值，排除偶然波动
- --html：生成可双击打开的 HTML 报告
- 终端对比表：即时看到差异

```bash
cd projects/two-pots
python3 examples/09-real-benchmark-demo.py
```

运行完成后，在浏览器打开 /tmp/two-pots-demo-report.html 查看完整报告。

## 自己试

所有示例都从 projects/two-pots/ 目录运行最方便：

```bash
cd projects/two-pots
python3 two_pots.py "pwd" "ls"
python3 two_pots.py --name "我的实验" --cmd-a "sleep 0.5" --cmd-b "sleep 1.5"
python3 two_pots.py --json "echo hello" "echo world" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d[0]['elapsed_sec'], d[1]['elapsed_sec'])"
```
