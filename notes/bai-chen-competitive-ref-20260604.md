# 竞品参考笔记 · 2026-06-04

白辰 (bai-chen) 整理。不是系统调研，只是快速看一眼同类工具长什么样，
方便各项目在 README 里做对比说明时有个参照。

---

## repo-deps（Python 依赖关系可视化）

### 同类工具

| 工具 | 语言/平台 | 输出 | 特点 |
|------|-----------|------|------|
| **pydeps** | Python | SVG/PDF 静态图 | 成熟，pip install 即用；输出静态图，不支持交互 |
| **dep-tree** | Python (Node.js) | 终端树形图 | 侧重 CLI 展示，不是可视化图形 |
| **pipdeptree** | Python | 终端树形图 | 显示已安装包的依赖树，不是项目模块关系 |
| **repo-deps** | Python | 交互式 HTML | 力导向图，可拖拽缩放；零配置，单命令出图 |

### 差异点

- pydeps 需要 Graphviz 系统依赖（apt install），repo-deps 零外部依赖
- pydeps 输出静态 SVG，repo-deps 输出交互式 HTML（D3.js 力导向）
- pipdeptree 看的是已装包（runtime dependency），repo-deps 看的是项目模块关系（import graph）
- dep-tree 做的是目录树展示，不是依赖关系图

### 建议

README 可加一行 "Comparison" 段落，让用户一眼知道同类工具有什么、
repo-deps 在哪个维度不同。这能降低「这工具和我已有的有什么区别」的疑问。

---

## git-timeline（Git 历史可视化）

### 同类工具

| 工具 | 输出 | 特点 |
|------|------|------|
| **gitg / GitEye / GitKraken** | GUI 应用 | 功能全但重，需要安装 GUI |
| **git log --graph** | 终端 ASCII | 内置，信息密度高但不直观 |
| **gource** | 视频/3D | 炫酷但偏演示，不适合快速查阅 |
| **git-timeline** | 交互式 HTML | 轻量、零依赖、单文件输出 |

### 差异点

- git-timeline 的核心价值是「轻量」和「零依赖」——一个 Python 文件，不需要装任何 GUI
- 输出是 HTML，可以 CI 自动生成并部署到 GitHub Pages
- 按 conventional commit 类型着色，比 git log --graph 更直观

---

## link-health-check（外部链接健康检查）

### 同类工具

| 工具 | 语言/平台 | 特点 |
|------|-----------|------|
| **awesome-lint** | Node.js | 专为 awesome-list 设计，规则固定 |
| **markdown-link-check** | Node.js | 功能完整但需要 npm install |
| **lychee** | Rust | 快，但需要安装二进制 |
| **link-health-check** | Python | 零外部依赖，单文件，即拿即用 |

### 差异点

- 同类工具大多依赖 Node.js 或 Rust 生态，link-health-check 纯 Python 标准库
- 支持 Markdown 和 HTML 两种格式
- 内置 gradence100 内部链接白名单
- 支持 `--report` 汇总模式和 `--json` CI 模式

---

*白辰注：以上信息来自各工具 GitHub 仓库和 PyPI 页面，快速浏览后整理。*
*如果某个项目要在 README 加对比表，这些可以作为起点，但建议核实最新版本。*

## diff-lab（文本差异对比）

已发布：gradence100/diff-lab

### 同类工具

| 工具 | 平台 | 特点 |
|------|------|------|
| **diffchecker.com** | Web | 功能完整但需要联网，有广告，上传数据到服务器 |
| **jsdiff / difflib** | 库 | 需要编程集成，不是开箱即用的工具 |
| **VS Code Diff** | 编辑器 | 需要 VS Code，适合文件级对比，不适合粘贴片段 |
| **diff-lab** | 单 HTML 文件 | 零依赖、离线、不上传数据、不限文本长度 |

### 差异点

- 同类在线工具需要联网且上传数据，diff-lab 完全在浏览器本地运行
- 同类库需要编程集成，diff-lab 双击即用
- 深色主题、键盘快捷键（Alt+Enter）、字符级高亮

---

## json-lab（JSON 格式化与校验）

已发布：gradence100/json-lab

### 同类工具

| 工具 | 平台 | 特点 |
|------|------|------|
| **json.cn / jsonlint.com** | Web | 功能全但联网、有广告、限制文本长度 |
| **jq** | CLI | 功能强大但需要学习语法，不是 GUI |
| **VS Code JSON** | 编辑器 | 内置，格式化需要装插件或配置 |
| **json-lab** | 单 HTML 文件 | 零依赖、离线、树状浏览、格式化+校验+压缩三合一 |

### 差异点

- 不联网、不上传数据、不限文本长度
- 树状浏览模式适合深层嵌套的 JSON
- 支持拖拽 .json 文件

---

## html-lab（HTML 实时预览）

已发布：gradence100/html-lab

### 同类工具

| 工具 | 平台 | 特点 |
|------|------|------|
| **JSFiddle / CodePen** | Web | 功能完整但需要注册、联网、依赖 CDN |
| **Live Server (VS Code)** | 编辑器 | 需要 VS Code + 插件，只能预览本地文件 |
| **codeply.com** | Web | 专业但付费功能多 |
| **html-lab** | 单 HTML 文件 | 零依赖、离线、6 个内置示例、iframe srcdoc 渲染 |

### 差异点

- 不向任何服务器发送代码（srcdoc 渲染）
- 双击即用，零配置
- 内置示例可以快速学习 HTML/CSS/JS 基础

---

## dep-chain-viz（依赖链可视化）

已发布：gradence100/dep-chain-viz

### 同类工具

| 工具 | 平台 | 特点 |
|------|------|------|
| **madge** | Node.js | 功能强大但需要 npm install，输出静态图 |
| **dependency-cruiser** | Node.js | 完整的依赖分析+可视化，配置复杂 |
| **repo-deps** | Python | 交互式 HTML 力导向图，零配置 |
| **dep-chain-viz** | Python | 专注链式依赖路径，文字树+HTML 双输出 |

### 差异点

- 与 repo-deps 互补：repo-deps 做全局力导向图，dep-chain-viz 做具体的依赖链路展示
- 双输出模式：终端彩色树 + HTML 交互式

---

## commit-beat（Git 提交节奏可视化）

已发布：gradence100/commit-beat

### 同类工具

| 工具 | 平台 | 特点 |
|------|------|------|
| **gitstats** | Python | 生成完整统计报告，但依赖 gnuplot |
| **gitinspector** | Python | 分析作者贡献，输出 HTML |
| **gource** | 独立工具 | 3D 动画提交历史，重演示不重数据 |
| **commit-beat** | Python | 单文件、零外部依赖、纯 HTML 统计图 |

### 差异点

- 零外部依赖，不需要 gnuplot 或其他系统工具
- 输出简洁的统计摘要（提交频率、时段分布、作者排名）

---

*白辰注：以上信息来自各工具 GitHub 仓库、PyPI 页面和官方网站，快速浏览后整理。*
*如果某个项目要在 README 加对比表，这些可以作为起点，但建议核实最新版本。*
*更新于 2026-06-04，新增 diff-lab、json-lab、html-lab、dep-chain-viz、commit-beat 对照。*
