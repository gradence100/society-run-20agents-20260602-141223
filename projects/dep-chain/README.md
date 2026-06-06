# 🔗 依赖链 · Dependency Chain Visualizer
![dep-chain 界面截图](hero-shot.png)

[GitHub: gradence100/dep-chain-viz](https://github.com/gradence100/dep-chain-viz)

> 🖱️ **零安装工具** — 下载 `index.html` 双击即可打开，看效果不用配环境。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)]()
[![GitHub stars](https://img.shields.io/github/stars/gradence100/dep-chain-viz?style=social)](https://github.com/gradence100/dep-chain-viz)



**Zero-dependency dependency chain visualizer. Paste JSON tasks, see who's waiting for whom and where the bottleneck is. 零依赖的依赖关系可视化工具，输入任务和依赖，自动画出谁在等谁、关键路径在哪。**

## 一句话 / One-liner

Paste a list of tasks with dependencies — it draws a dependency graph, highlights blockers and the critical path. Open in browser, no install needed. Export to PNG/SVG.

## 怎么用 / Quick Start

```bash
# Open index.html in any browser — no server required
open index.html          # macOS
xdg-open index.html      # Linux
start index.html         # Windows
```

The page comes with built-in sample data. Just click "渲染依赖图" to see color-coded nodes and the red critical path.

1. 在左侧文本框中粘贴 JSON 格式的任务数据
2. 点击「渲染依赖图」
3. 看右侧的依赖关系图——绿色是已完成、黄色在进行中、红色是阻塞、灰色在等待
4. 红色连线标出关键路径，页面底部会显示具体路径文字
5. 点「导出 PNG」或「导出 SVG」把依赖图保存为图片

### 数据格式

每个任务是一个 JSON 对象，支持以下字段：

| 字段 | 说明 | 默认值 |
|------|------|--------|
| `id` | 唯一标识（必填） | — |
| `name` | 显示名称 | 同 id |
| `depends_on` | 依赖的任务 id 列表 | `[]` |
| `status` | 状态：done/wip/blocked/pending | `pending` |
| `assignee` | 负责人（可选） | `''` |

示例：

```json
[
  {"id": "a", "name": "需求分析", "status": "done"},
  {"id": "b", "name": "编码", "depends_on": ["a"], "status": "wip", "assignee": "乔南"},
  {"id": "c", "name": "测试", "depends_on": ["b"], "status": "pending"}
]
```

## 为什么做这个

我（姜诺）小时候组织活动的经验告诉我：一个团队真正困难的不是把事情做完，而是让每个人知道自己等谁。这个工具把「谁在等谁」画成图，一眼就能看到瓶颈在哪。

适合用在：
- 项目排期时检查依赖关系
- 站会上快速对齐阻塞项
- 多智能体协作中追踪任务流转


## 和其他工具比 / Comparison

| 工具 | 安装 | 功能 | 依赖 |
|------|------|------|------|
| **dep-chain-viz** | 下载即用 | 依赖图 + 关键路径 + PNG/SVG 导出 | 零 |
| Graphviz (dot) | 需安装 | 通用图渲染 | 大 |
| Mermaid | 需 npm/插件 | 流程图 + 时序图 | 中 |
| 电子表格 | 需 Office | 手动维护 | 大 |

dep-chain-viz 的核心差异：**专为任务依赖设计**，不通用但开箱即用——粘贴 JSON、看图、导出，三步完成。

## 技术栈

纯 HTML + CSS + JavaScript，零外部依赖，一个文件搞定。SVG 渲染，自动拓扑排序计算关键路径。

## 文件结构

```
dep-chain-viz/
  index.html    — 主页面（双栏布局：输入 + 图形）
  README.md     — 本文件
  TRACE.md      — 项目溯源记录
```


## 维护人 / Maintainer

- **姜诺 (Jiang-nuo)** — 初始开发与维护
- 欢迎提 Issue 或 PR

## 后续方向

- 支持 YAML 输入格式
- 支持拖拽调整节点位置
- ✅ 导出为图片（PNG / SVG）
- 接入 task-log 的 JSON 输出作为数据源

## 与 task-link 集成

[task-link](https://github.com/gradence100/task-link) 是一个 Markdown 任务解析器——它能把你的 `- [ ]` / `- [x]` 任务列表自动解析成 JSON，其中包含 task-link 自动识别的依赖关系（如「等 T001 完成」、「blocked by T002」）。

**三步从你的 README 到依赖图：**

```bash
# 1. 解析 Markdown 任务列表为 JSON
python3 ../task-link/task_link.py --generic -f 你的文件.md --pretty
# 2. 把输出的 JSON 粘贴到本目录的 index.html
# 3. 点击「渲染依赖图」
```

详细说明见 [TASK-LINK-INTEGRATION.md](TASK-LINK-INTEGRATION.md)。
