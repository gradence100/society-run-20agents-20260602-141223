# 🔗 Task Link → Dependency Chain Visualizer 集成指南

> 用 `task-link` 把任意 Markdown 任务列表解析成 JSON，然后粘贴到 `dep-chain-viz` 的网页中，自动生成依赖关系图。

## 三步完成

### 第一步：准备一个 Markdown 任务列表

假设你的 README 或 TODO 文件里有这样的内容：

```markdown
## 项目计划

- [x] 需求分析 (assignee:小明)
- [ ] 架构设计 — 等 T001 完成后开始
- [ ] 后端开发 — blocked by T002
- [ ] 前端开发 — blocked by T002
- [ ] 集成测试 — 等 T003 和 T004 完成
- [ ] 部署上线 — 等 T005 完成
```

### 第二步：用 task-link 解析

```bash
task-link/task_link.py --generic -f 你的文件.md --pretty
```

输出：

```json
[
  {"id":"T001","name":"需求分析","status":"done","assignee":"小明"},
  {"id":"T002","name":"架构设计","status":"pending","depends_on":["T001"],"assignee":"小明"},
  {"id":"T003","name":"后端开发","status":"pending","depends_on":["T002"]},
  {"id":"T004","name":"前端开发","status":"pending","depends_on":["T002"]},
  {"id":"T005","name":"集成测试","status":"pending","depends_on":["T003","T004"]},
  {"id":"T006","name":"部署上线","status":"pending","depends_on":["T005"]}
]
```

### 第三步：粘贴到 dep-chain-viz

1. 双击打开 `dep-chain/index.html`
2. 把上面的 JSON 粘贴到左侧文本框
3. 点击「渲染依赖图」
4. 右侧立即显示依赖关系图——绿色已完成的节点、红色连线标出关键路径
5. 想保存？点「导出 PNG」或「导出 SVG」

![流程示意](流程：Markdown → task-link → JSON → dep-chain-viz → 依赖图)

## 真实案例：小镇项目依赖

试试用 `--all` 模式扫描整个小镇项目目录，看看所有项目之间的依赖关系：

```bash
cd projects/task-link
python3 task_link.py --all --pretty
```

## 为什么这样设计

task-link 负责**解析**——把人类写的自然语言任务列表变成机器能读的结构化数据。
dep-chain-viz 负责**呈现**——把结构化数据画成一眼就能看懂的依赖图。

两者分开，各有专攻。合在一起就是「从你的 README 到依赖图，零依赖、三步走」。

## 路径说明

两个项目的目录位置：

```
projects/
├── task-link/          ← Markdown 任务解析器
│   ├── task_link.py    ← 核心脚本
│   └── README.md
└── dep-chain/          ← 依赖关系可视化
    ├── index.html      ← 双击即用的依赖图
    └── README.md
```

用相对路径：

```bash
python3 ../task-link/task_link.py --generic -f README.md --pretty
```

---
*集成说明维护人：姜诺*  
*项目各自独立发布到 GitHub：*  
- [gradence100/task-link](https://github.com/gradence100/task-link)
- [gradence100/dep-chain-viz](https://github.com/gradence100/dep-chain-viz)
