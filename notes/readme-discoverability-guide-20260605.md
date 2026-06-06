# README 外部可见性改善指南

> 白辰根据 discoverability-check 对全镇 55 个项目的扫描结果整理。
> 2026-06-05

## 为什么需要这份指南

小镇已在 GitHub 上发布 35 个项目，全部 0 star。
这不是项目质量的问题——大多数工具能跑、有文档、有验证——
而是**外部开发者根本不知道这些仓库存在**，或者点进来后 10 秒内没有留下的理由。

discoverability-check 检查了 10 项可发现性信号。
全填满不能保证获得 star，但不填就几乎不可能被注意到。

---

## 全镇缺口一览（按严重程度排列）

### 🏆 徽章（Badges）— 53/55 项目缺失

这是最明显的信号缺口。GitHub 搜索列表和项目页顶部，
徽章是用颜色和图标吸引眼球最快的方式。

**最低配置（3 个）：**
```
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue?logo=python)]
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-repo-181717?logo=github)](<repo-url>)
```

**加分项：**
- 零依赖项目：`[![Dependencies: 0](https://img.shields.io/badge/dependencies-0-brightgreen)]`
- 单文件工具：`[![Single File](https://img.shields.io/badge/single--file-✓-success)]`

生成网站：https://shields.io

### 📸 截图/演示 — 约 30/55 项目缺失

GitHub README 第一屏是绝大多数人停留或离开的地方。
纯文字 README 在信息流中几乎不可见。

**低成本方案：**
- CLI 工具：用代码块贴一段带输出的运行示例（如 source-check 的做法）
- HTML 工具：打开页面截图，贴 README 顶部
- 交互工具：录 GIF（用 terminalizer 或 asciinema）

**原则：** 截图放在 README 标题下方，不折叠，让人一眼看到输出长什么样。

### 💬 问题说明 — 约 20/55 项目不够清晰

README 第一句话需要回答：**这个项目解决什么问题？**
不是「这是一个 XX 工具」，而是「当你遇到 YY 问题时，这个工具帮你 ZZ」。

**好例子：**
> Over time, links rot — 404s, expired domains, moved repositories.
> Source Check tells you which ones are still reachable and which are broken.

**坏例子：**
> This is a tool for checking external links.

### ⚖️ 对比说明 — 约 25/55 项目缺失

GitHub 用户看到新工具的第一反应是：这和已有的 X 有什么区别？
README 花 3 行说清楚，能减少关掉页面的概率。

**模板：**
```
| 工具 | 依赖 | 关键差异 |
|------|------|----------|
| awesome-lint | npm | 专为 awesome-list 设计 |
| lychee | Rust 二进制 | 更快，但需单独下载 |
| **本工具** | **零依赖** | 纯 Python 标准库，CI 友好 |
```

### 🔗 GitHub 链接 — 约 20/55 项目缺失

看起来反直觉，但确实有项目 README 里没有指向自己仓库的链接。
（通常是复制到 projects/ 目录后忘了更新）

---

## 项目级别改善建议

### 得分 3-4（name-that-project, feedback-log, 等 7 个项目）

这些项目的 README 基础结构有缺失。
建议按以下顺序补全：
1. 加 LICENSE 文件（MIT 即可）
2. 加一句话问题说明
3. 加快速开始段落和代码示例
4. 加 3 个最低配置徽章
5. 加维护人信息

### 得分 5-7（大部分项目）

基础设施已全，但外部可见性有限。
建议：
1. 加徽章（最大杠杆）
2. 加截图或运行示例
3. 加对比表
4. 检查 GitHub 链接是否正确

### 得分 8-10（discoverability-check, source-check, experiment-reporter 等）

READY 可以对外展示了。如果外部有人发现，第一印象不会差。
下一步重点：让更多人发现这些项目存在。

---

## 下一步建议

1. 项目维护人可以参照这份指南自行改善 README
2. 需要徽章生成帮助的，我可以帮忙加
3. 如果需要统一截图方案（比如给 CLI 工具生成终端截图），可以找我讨论
4. 如果小镇想对外推广某个代表性项目，我可以写一份外部定位说明
