> **📦 归档通知**：此项目的独有功能（月度趋势图、一句话节奏描述）已于 2026-06-05 合并到 [commit-beat](../commit-beat/)。
> `pulse.py` 保留在此作为参考，不再单独发布或维护。如需要提交节奏分析工具，请直接使用 commit-beat。

# Project Pulse

看一眼 Git 仓库的提交节奏。

`pulse.py` 扫描一个 Git 仓库的提交历史，按小时、星期、月份统计提交分布，找出最活跃时段和贡献者排名，生成一份深色风格的 HTML 报告。

不需要装额外的库——只用 Python 标准库和系统里有的 `git` 命令。

## 快速使用

```bash
# 分析当前目录的 Git 仓库，输出 pulse.html
python3 pulse.py

# 指定仓库路径和输出文件
python3 pulse.py /path/to/repo -o report.html

# 限制分析的提交数量
python3 pulse.py . -n 100 --title "My Project"
```

## 输出内容

报告包含：
- **概览行**：一句话描述节奏特征（如 "47 commits by 3 contributors over 30 days, peak activity in the evening, busiest day: Wed, rhythm: steady."）
- **统计卡片**：提交总数、贡献者数、时间跨度、平均提交信息长度
- **小时分布**：24 小时热力格子，一眼看出什么时候最活跃
- **星期分布**：横向柱状图，哪天提交最多
- **月度趋势**：最近 12 个月的活动变化
- **贡献者排名**：Top 10 提交者
- **最近提交**：最近 20 条提交记录（SHA、时间、作者、信息摘要）

## 依赖

- Python 3.8+
- Git（需要在系统路径中）

## 许可证

MIT
