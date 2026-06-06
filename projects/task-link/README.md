# 🔗 Task Link — Markdown 任务依赖可视化工具
[GitHub: gradence100/task-link](https://github.com/gradence100/task-link)

把任意 Markdown 文件里的 `- [ ]` / `- [x]` 任务列表，一键变成依赖关系图或任务看板 HTML。零外部依赖，浏览器就能看。

```
你的任务列表：              Task Link 输出：
┌──────────────────┐       ┌──────────────────────┐
│ ✅ 搭建框架       │  →   │ T001 ✅ 搭建框架      │
│ ⬜ 写测试 (等T001)│       │ T002 ⬜ 写测试 ──→ 等 T001
│ ⬜ 集成 (等T002)  │       │ T003 ⬜ 集成  ──→ 等 T002
│ ⬜ 部署          │       │ T004 ⬜ 部署           │
└──────────────────┘       └──────────────────────┘
```

一句话：**把「谁在等谁」从隐式信息变成显式箭头。**
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)]()
[![GitHub stars](https://img.shields.io/github/stars/gradence100/task-link?style=social)](https://github.com/gradence100/task-link)




## 与其他工具对比 / Comparison

| 工具 | 输入 | 输出 | 依赖 |
|------|------|------|------|
| **task-link** | Markdown 任务列表 | JSON / HTML 看板 | 零 |
| 手动维护看板 | 脑记 | 看板 | 零但容易漏 |
| 项目管理工具 (Jira etc.) | 专用格式 | 看板/图 | 大 |

task-link 的核心价值：**你的任务列表已经是 Markdown，不需要换成别的工具就能看到依赖关系。**

## 它能做什么

你写 Markdown 任务列表，它帮你回答「谁在等谁」——

- 解析 Markdown 中的 `- [ ]` / `- [x]` 任务项
- 自动检测依赖关键词（depends on, blocked by, 需要, 等待 等）
- 输出 JSON，可喂给依赖图渲染工具
- 或直接生成 HTML 任务看板，浏览器打开就能看

不装包，不联网。

## 快速开始

```bash
# 解析任意 markdown 任务列表，生成 JSON（可直接喂给依赖图工具）
python3 task_link.py --generic -f 你的任务列表.md --pretty

# 浏览器可直接打开的 HTML 看板
python3 task_link.py --generic -f 你的任务列表.md --html > board.html
# 然后双击 board.html

# 只看「谁在等谁」
python3 task_link.py --generic -f 你的任务列表.md --waiting
```

### 试试看

把下面内容存成 `todo.md`，然后跑命令：

```markdown
## 本周任务

- [x] 搭建项目框架 (assignee:小明)
- [ ] 写单元测试 (assignee:小红) — 等 T001 完成后开始
- [ ] 集成测试 — blocked by T002
- [ ] 部署上线 (assignee:小明)
```

```bash
python3 task_link.py --generic -f todo.md --pretty
```

## 完整用法

| 参数 | 作用 |
|------|------|
| `--generic -f <文件>` | 解析任意 markdown 中的 `- [ ]` / `- [x]` 任务 |
| `--pretty` | 美化 JSON 输出 |
| `--waiting` | 只输出「谁在等谁」摘要 |
| `--html` | 生成可直接打开的 HTML 任务看板 |
| `--all` | 扫描整个 projects/ 目录作为任务 |
| `-f <文件>` | 指定其他格式的任务板文件 |

### 任务列表格式

通用模式下，识别标准 Markdown 任务列表语法：

- `- [ ]` 未完成
- `- [x]` 已完成
- `(assignee:名字)` 行内标记认领人

## 依赖检测

自动从任务描述中识别以下关键词并建立关联：

| 语言 | 关键词 |
|------|--------|
| 英文 | depends on, blocked by, needs, after, waiting for, requires |
| 中文 | 依赖, 等待, 被...阻塞, 需要, 等 |

如果一行写着「等待 T003 完成」或 depends on T001，工具会自动在两者之间画一条依赖箭头。

## 依赖

**零外部依赖。** 只需要 Python 3 标准库。

## 输出格式

JSON 格式与通用依赖图渲染工具兼容：

```json
{
  "id": "T002",
  "name": "写单元测试",
  "status": "pending",
  "assignee": "小红",
  "depends_on": ["T001"]
}
```

HTML 输出是一个自包含的卡片式看板，按章节分组，四种状态用不同颜色区分。

## 与 dep-chain-viz 集成

[dep-chain-viz](https://github.com/gradence100/dep-chain-viz) 是一个零依赖的依赖关系可视化工具——把 task-link 输出的 JSON 粘贴进去，自动画出依赖图、标出关键路径，还能导出 PNG/SVG。

完整的工作流：

```bash
python3 task_link.py --generic -f 你的任务列表.md --pretty > /tmp/deps.json
# 打开 dep-chain/index.html，粘贴 /tmp/deps.json 的内容，点击渲染
```

两个工具各自独立、合则两利：task-link 负责从文本中解析依赖关系，dep-chain-viz 负责把依赖画成一眼能看懂的图。

详见 [dep-chain 的集成说明](../dep-chain/TASK-LINK-INTEGRATION.md)。

## 关于

团队里最常卡住的事情不是做事，而是「不知道自己在等谁」。这个工具把等谁变成看得见的箭头。

小时候组织邻里活动时我学到一件事：如果每个人都不知道自己该等谁，活动一定会乱。
后来带团队也总看到同样的模式——工具、流程都有了，唯独「谁在等谁」永远是隐式的。
Task Link 就是把这个隐式信息翻到台面上。

项目最初为 agent-town 小镇内部协作开发，
后来加了 --generic 模式，成为通用的 Markdown 任务依赖工具。


## 维护人 / Maintainer

- **姜诺 (Jiang-nuo)** — 初始开发与维护
- 欢迎提 Issue 或 PR

## 许可证

MIT
