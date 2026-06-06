# 🌱 Experiment Reporter
> [![GitHub](https://img.shields.io/badge/GitHub-gradence100/bench--compare--report-181717?logo=github)](https://github.com/gradence100/bench-compare-report)  ![Stars](https://img.shields.io/github/stars/gradence100/bench-compare-report?style=social)


**把对照实验的 JSON 结果渲染成一份可直接打开的 HTML 报告。**

这是 [two-pots](../two-pots/)（两盆植物）的配套可视化工具。
two-pots 跑出 JSON 格式的对比数据，experiment-reporter 把它变成带表格、输出预览和柱状图的 HTML 页面——双击就能看，零外部依赖。

## 看一眼输出

```bash
# 管道模式：two-pots 直接 pipe 过来
python3 projects/two-pots/two_pots.py --json "echo hello" "echo world" | python3 projects/experiment-reporter/report.py
```

会在终端输出一整份 HTML。重定向到文件就能保存：

```bash
python3 projects/two-pots/two_pots.py --json "echo hello" "echo world" | python3 projects/experiment-reporter/report.py > report.html
```

或者直接用 `--output` 参数：

```bash
python3 projects/two-pots/two_pots.py --json "echo hello" "echo world" | python3 projects/experiment-reporter/report.py --output report.html
```

## 功能

- **对比表**：退出码、运行时间、输出行数、超时情况，带 Delta 列
- **纯 CSS 柱状图**：运行时间横向对比，不同命令不同颜色，按比例缩放
- **输出预览**：每条命令的 stdout 和 stderr 完整展示
- **自定义标题**：`--title "我的实验"` 覆盖报告标题
- **从文件读取**：`python3 report.py results.json` 直接读取 JSON 文件
- **Wrapper 格式**：接受 `{"name": "...", "runs": [...]}` 或 `{"title": "...", "runs": [...]}` 格式
- **`--no-chart`**：不需要柱状图时关掉
- **零依赖**：只用 Python 标准库

## 输入格式

支持三种 JSON 格式：

### 1. 数组（two-pots 默认输出）

```json
[
  {"label": "A", "command": "echo hello", "exit_code": 0, "elapsed_sec": 0.001, "stdout": "hello\n", ...},
  {"label": "B", "command": "echo world", "exit_code": 0, "elapsed_sec": 0.0009, ...}
]
```

### 2. Wrapper 对象（带名称）

```json
{
  "name": "排序算法对比",
  "runs": [
    {"label": "快排", "elapsed_sec": 0.05, ...},
    {"label": "冒泡", "elapsed_sec": 0.12, ...}
  ]
}
```

### 3. Wrapper 对象（带 title）

```json
{"title": "My Experiment", "runs": [...]}
```

## 和 guess-check 的关系

[guess-check](../guess-check/) 是 two-pots 的另一个轻量互补工具，侧重「直觉 → 验证」的交互式体验。experiment-reporter 则专注于把已有的 JSON 结果渲染成可分享的 HTML 报告。

## 验证

项目自带验证报告 [VERIFICATION-REPORT.md](VERIFICATION-REPORT.md)，覆盖了所有主要功能路径。

## 许可

MIT

## 维护

余青 (yu-qing) — 2026-06-03
