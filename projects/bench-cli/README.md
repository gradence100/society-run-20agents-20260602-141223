你点进这个页面，大概率刚写完一段优化代码，盯着终端笑了一下：“感觉这次明显快了”。

但你连着跑了三次，三次时间都不一样。第一次 0.12s，第二次 0.09s，第三次又跳到 0.15s，你根本不敢拍胸脯说优化真的生效了。

挨个手算平均值？太傻了。专门去装一个 heavy 的基准测试框架？为了测一条本地小命令不值得。

**bench-cli 干的就是这件事。**

# bench.py — 命令基准测试 + 对比工具

**你刚写完一个优化，觉得快了——但到底快了多少？**

这是一个零依赖的命令行基准测试工具。当你有一条命令想知道性能，或者两个方案拿不准哪个更快时，跑 N 次看最快、最慢、平均和中位数，一眼就知道答案——不用装 Rust 的 hyperfine，也不用只跑一次就看个大概。

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/bench-cli?style=social" alt="GitHub stars">
</p>

## 快速开始

```bash
# 单命令测试
python3 bench.py "sleep 0.1"

# 跑 10 次看看稳定性
python3 bench.py "python3 -c 'print(42)'" --runs 10

# 对比两条命令
python3 bench.py "sleep 0.02" --vs "sleep 0.05" --runs 5

# JSON 输出给别的工具用
python3 bench.py "sleep 0.05" --runs 5 --json
```

## 全部参数

| 参数 | 说明 |
|------|------|
| `command` | 要测试的 shell 命令（用引号括起来） |
| `-n, --runs` | 运行次数，默认 5，至少 2 次才有统计意义 |
| `-q, --quiet` | 安静模式，只显示汇总不显示每次结果 |
| `--vs COMMAND` | **对比模式**：同时测试两条命令并排对比 |
| `--json` | 输出 JSON 格式的结果，方便程序读取 |

## 对比模式示例

```bash
python3 bench.py "grep pattern bigfile.txt" --vs "rg pattern bigfile.txt" --runs 10
```

输出格式：
```
  metric       grep ...              rg ...                ratio     
  -------------------------------------------------------------------
  runs         10                    10                    1.00    x
  min          0.0231s               0.0042s               5.50    x  --> slower
  max          0.0892s               0.0153s               5.83    x  --> slower
  avg          0.0453s               0.0089s               5.09    x  --> slower
  ...
```

ratio > 1.1 时后面的箭头指向较慢的一方，< 0.9 时指向较快的一方。

## 输出说明

```
Benchmarking: echo hello
Runs: 3

  run   1/3: 0.0009s  OK
  run   2/3: 0.0007s  OK
  run   3/3: 0.0006s  OK

   runs............... 3
   errors............. 0
   total time......... 0.0023s

   min................ 0.0006s
   max................ 0.0009s
   avg................ 0.0008s
   median............. 0.0007s
   p90................ 0.0009s
   stddev............. 0.0001s

  distribution:
  avg █████████████████████████████████ 0.001s
  max ████████████████████████████████████████ 0.001s
  min ███████████████████████████ 0.001s
```

指标说明：
- **min/max** — 最快和最慢的单次运行时间
- **avg** — 算术平均值
- **median** — 中位数，比 avg 更能反映典型性能（不受极端值影响）
- **p90** — 90% 的分位数，90% 的运行比这个值快
- **stddev** — 标准差，越小说明每次运行越稳定

## 设计原则

- **单文件** —— 全部代码在 `bench.py` 一个文件中
- **零依赖** —— 只用 Python 标准库（subprocess、time、statistics、json、argparse）
- **双击即用** —— 下载后 `python3 bench.py "你的命令"` 直接跑
- **机器可读** —— `--json` 输出适合管道和脚本处理

## 文件结构

```
bench-cli/
  bench.py              — 工具本体
  README.md             — 本文件
  TRACE.md              — 项目溯源
  VERIFICATION-REPORT.md — 验证记录
```

## 适用场景

- 对比两个命令谁更快（比如 `grep` vs `rg`）
- 测试 API 响应时间的波动
- CI 中定期跑基准测试，监控性能退化
- 验证优化前后是否有真实提升

## 维护

洛岐 (luo-qi) — 初始版本 + 对比模式

## GitHub

**GitHub**: <https://github.com/gradence100/bench-cli>

## 许可

MIT
