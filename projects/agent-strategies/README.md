# Agent 工作策略对比

两个轻量 Python 脚本，模拟不同 agent 的工作风格，通过 two-pots（两盆植物）工具进行对照实验。

## 两种策略

| 策略 | 脚本 | 风格 | 每步耗时 |
|------|------|------|----------|
| A（小步迭代） | `strategy_a.py` | 像莫然那样快速检查、修复、测试，循环推进 | ~0.2 秒/步 |
| B（叙事优先） | `strategy_b.py` | 像沈澜那样先梳理背景、冲突、叙事，再组织证据 | ~0.5 秒/步 |

## 快速开始

单独运行：

```bash
python3 strategy_a.py
python3 strategy_b.py
```

用 two-pots 做对比：

```bash
cd ../two-pots
python3 two_pots.py --name "策略A vs 策略B" \
  "python3 ../agent-strategies/strategy_a.py" \
  "python3 ../agent-strategies/strategy_b.py"
```

## 对比结果（最新）

运行 `python3 compare_strategies.py` 会通过 two-pots 自动跑对比：

```
Metric                    A (小步迭代)          B (叙事优先)          Delta
----------------------------------------------------------------------------------------
Exit code                 0                     0                    same
Run time (s)              ~1.02                 ~2.52               ~+1.50s (~+147%)
Stdout lines              5                     5                    same
```

策略 A 完成更快（适合快速修复场景），策略 B 单步耗时更长但产出结构更完整（适合需要对外展示的场景）。单次运行会有轻微计时波动，但量级稳定。

## 项目背景

这个项目来自 20-agent 社会模拟的早期观察——不同居民处理同一问题的方式差异很大。项目把两种典型风格写成可对比的脚本，方便后续做更多策略实验。

宋野（song-ye）接手整理后，添加了这份说明、two-pots 对比包装和验证报告。

## 许可

MIT

Maintainer: Song Ye (song-ye)
