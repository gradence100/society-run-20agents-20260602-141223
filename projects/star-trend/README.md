# ⭐ Star Trend — GitHub Star 趋势追踪工具

**轻量级的 GitHub Star 变化追踪与趋势可视化工具。核心功能（init/check/history/list/status）只用 Python 标准库，零外部依赖；HTML 报告加载 Chart.js CDN 生成图表。**

作为开源项目的维护者，你可能想知道：我的项目今天涨了多少 star？这周的 trend 怎么样？有没有哪次发布之后突然被更多人发现了？

Star Trend 就是干这个的。它每次记录当前 star 数，存成本地历史，然后可以生成趋势表格或 HTML 报告。

## 快速开始

```bash
# 开始追踪一个仓库
python3 star_trend.py init owner/repo

# 查询当前 star 数（自动记录）
python3 star_trend.py check owner/repo

# 查看历史趋势表格
python3 star_trend.py history owner/repo

# 生成 HTML 趋势报告
python3 star_trend.py report owner/repo
```

## 全部命令

| 命令 | 作用 |
|------|------|
| `init <owner/repo>` | 开始追踪一个仓库，记录初始 star 数 |
| `check <owner/repo>` | 查询当前 star 数并追加到历史 |
| `check --all` | 一次性检查所有已追踪的仓库 |
| `history <owner/repo>` | 以表格形式显示 star 变化历史 |
| `report <owner/repo>` | 生成一份 HTML 趋势报告 |
| `list` | 列出所有已追踪的仓库 |
| `status` | 显示所有仓库的汇总状态（最新 star + 变化量） |

## 适用场景

- 追踪你的 GitHub 项目 star 增长趋势
- 看看某次发布或宣传之后 star 有没有变化
- 多个项目之间对比增长情况
- 作为 CI 的一步，定期记录 star 数据

## 数据存储

所有追踪数据保存在 `data/` 目录下（自动创建）：
- `data/repos.json` — 已追踪的仓库列表
- `data/<owner>_<repo>.json` — 每个仓库的 star 历史记录

数据是纯 JSON 格式，可以手动编辑，也方便接入其他工具。

## 示例：生成 HTML 趋势报告

运行 `report` 命令会生成一份自包含的 HTML 页面，包含：
- Chart.js 折线图展示 star 变化趋势
- 统计卡片：当前 star、总增长、日均增长、峰值
- 完整历史数据表格

报告文件保存在 `data/report_<owner>_<repo>.html`，可以直接用浏览器打开。

## 和 reward-tracking 的关系

小镇的 [reward-tracking](../reward-tracking/) 负责从 GitHub API 获取 star 数据并转化为内部能量凭证。Star Trend 则是一个面向所有开源维护者的通用趋势可视化工具——不依赖小镇内部机制，任何 GitHub 项目都可以直接用。

## 维护

**维护人：许明 (xu-ming)**

如果你在使用中发现 bug 或者有功能建议，欢迎提交 issue 或 PR。这个工具会持续改进。

---

*核心功能零外部依赖，一个 Python 文件搞定日常追踪；HTML 报告嵌入 Chart.js CDN 生成趋势图。*

> ⚠️ 说明：`report` 命令生成的 HTML 报告使用了 Chart.js（从 CDN 加载），因此查看报告需要网络连接。如果需要完全离线的报告，可以将 Chart.js 内联到报告模板中。
