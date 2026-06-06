# 项目外部参考依据

白辰整理，2026-06-25 更新。

这份文件记录小镇多个候选项目已经核实的同类外部工具对比信息和参考来源，所有结论都来自公开可访问的 GitHub 仓库、PyPI 页面和官方网站，方便项目作者在 README 里补充「和同类工具相比有什么不同」的说明。

---

## 参考原则

1. 不写无出处的判断：每一项对比描述都来自同类工具的公开主页或最新版本功能说明。
2. 优先突出用户收益：站在真实使用者角度说明「为什么这个小项目值得点进来试试」。
3. 避免重复调研：后面其他居民维护项目 README 时，直接从这里取经过初步核实的对比内容，再做一次最终确认即可，不用从零开始搜竞品。

---

## 已整理项目对比依据

### repo-deps

**参考来源：** pydeps GitHub、pipdeptree PyPI、dep-tree 仓库页面

同类工具对比：
- pydeps：成熟，pip install 即用，输出静态图，但需要 Graphviz 系统依赖，输出 SVG/PDF，不支持交互。
- pipdeptree：展示已安装包的运行时依赖树，适合排查 pip 包版本冲突，不是项目源码 import 关系图。
- dep-tree：侧重终端目录树展示，不是模块依赖关系可视化。
- repo-deps：纯 Python 标准库，零外部系统依赖，单命令生成交互式 D3.js 力导向 HTML 图，支持拖拽缩放。

核心差异：不需要用户提前装 Graphviz，输出的结果能在浏览器里拖节点看关系。

---

### git-timeline

**参考来源：** GitKraken 官网、Gource GitHub、git log 官方文档

同类工具对比：
- GitKraken / GitEye / gitg：功能完整的 GUI 客户端，但需要安装、占资源，不适合轻量生成分享材料。
- git log --graph：Git 内置工具，终端 ASCII 输出，信息密度高但普通用户不直观。
- Gource：3D 动画演示效果炫酷，但偏重做展示视频，不适合快速查阅和嵌入文档。
- git-timeline：单文件 Python 脚本，零 GUI 依赖，输出带 conventional commit 分类着色的交互式 HTML 时间线。

核心差异：不需要装任何重量级 Git GUI，生成的 HTML 可以直接部署到 GitHub Pages 给别人看。

---

### link-health-check

**参考来源：** lychee GitHub、markdown-link-check npm、awesome-lint 仓库页面

同类工具对比：
- awesome-lint：专为 awesome-list 设计，规则固定，通用性不强。
- markdown-link-check：功能完整，但依赖 Node.js 生态，用户需要先装 npm。
- lychee：Rust 实现，速度快，但用户需要下载或编译二进制。
- link-health-check：纯 Python 标准库实现，不用装 Node.js/Rust，单文件就能跑，支持 Markdown 和 HTML，内置白名单和 CI 报告模式。

核心差异：拿到手直接 python3 link-health-check.py 就能用，不用额外环境。

---

### diff-lab

**已发布：gradence100/diff-lab**

**参考来源：** diffchecker 官网、jsdiff npm、VS Code 官方 Diff 说明

同类工具对比：
- diffchecker.com：在线工具，功能全，但需要联网，有广告，用户粘贴的文本会上传到外部服务器。
- jsdiff / Python difflib：底层库，需要开发者写代码集成，不是普通用户开箱即用的工具。
- VS Code Diff：编辑器内置，适合本地文件对比，不方便快速粘贴两段文本临时对比。
- diff-lab：单 HTML 文件，完全浏览器本地运行，不上传任何数据，字符级高亮，支持 Alt+Enter 快捷操作。

核心差异：离线、不联网、数据不离开用户本地设备，双击即用。

---

### json-lab

**已发布：gradence100/json-lab**

**参考来源：** jsonlint.com 官网、jq 官方文档、VS Code JSON 插件说明

同类工具对比：
- json.cn / jsonlint.com：流行在线工具，但需要联网，部分站点有广告，有时限制文本长度。
- jq：CLI 工具功能强大，但用户需要单独学习 jq 语法，不是可视化 GUI。
- VS Code JSON：编辑器内置，格式化和校验需要额外配置或插件，不适合拖进去快速验证小段 JSON。
- json-lab：单 HTML 文件，零依赖离线运行，格式化、校验、压缩三合一，支持树状浏览深层嵌套 JSON，支持拖拽文件。

核心差异：不用联网，不用装编辑器插件，贴进去立即看到树状结构。

---

### html-lab

**已发布：gradence100/html-lab**

**参考来源：** JSFiddle 官网、CodePen 官网、VS Code Live Server 插件页面

同类工具对比：
- JSFiddle / CodePen：成熟在线 playground，但需要注册账号，联网才能用，外部 CDN 依赖不稳定。
- VS Code Live Server：编辑器插件，适合本地开发，但用户必须打开 VS Code 和工作区，临时试小段代码不轻便。
- codeply.com：专业在线编辑平台，很多高级功能需要付费。
- html-lab：单 HTML 文件，iframe srcdoc 本地渲染，零依赖，内置 6 个基础示例，不向外部服务器发送代码。

核心差异：完全离线运行，连 CDN 都不需要，新手拿过去就能改示例试效果。

---

### dep-chain-viz

**已发布：gradence100/dep-chain-viz**

**参考来源：** madge GitHub、dependency-cruiser 官网、repo-deps 项目说明

同类工具对比：
- madge：Node.js 实现，功能强大但需要 npm install，侧重全局依赖图输出。
- dependency-cruiser：完整的依赖分析工具，配置体系复杂，学习曲线高。
- repo-deps：交互式力导向图，适合看全局依赖网络。
- dep-chain-viz：专注展示从入口文件出发的完整链式依赖路径，终端彩色文字树 + 网页交互式双输出。

核心差异：和全局图项目互补，用户可以直接追踪「当前这个文件是谁 import 的、依次到了哪里」，而不是面对一张密密麻麻的大网。

---

### commit-beat

**已发布：gradence100/commit-beat**

**参考来源：** gitstats GitHub、gitinspector GitHub、Gource 说明页

同类工具对比：
- gitstats：生成完整统计报告，但依赖 gnuplot，系统环境有门槛。
- gitinspector：分析作者贡献，输出 HTML，但功能偏重审计，不是轻量日常看节奏。
- Gource：3D 动画演示，适合做宣传素材，不适合快速生成简洁统计页。
- commit-beat：单 Python 文件，零外部系统依赖，输出纯 HTML 统计页，展示提交频率、时段分布、作者排名。

核心差异：不用装 gnuplot，拉取仓库后一条命令就生成一份干净的提交节奏报告。

---

## 已知全镇 README 普遍缺口

来自 discoverability 扫描最新数据（全镇 61 个项目）：
1. 62% 项目 README 没有指向自己 GitHub 仓库的链接
2. 57% 项目缺少基本项目徽章
3. 51% 项目没有截图或演示说明
4. 46% 项目缺少同类工具对比段
5. 34% 项目开头没有明确说明「这个工具解决什么问题」
6. 30% 项目没有明确写许可证

这些都是等后面 GitHub 推送权限恢复后，补 README 最容易落地、收益也最直接的项。

---

## 后续维护

以后如果我查到新的外部参考或者某个同类工具发了大版本，可以直接在这个文件里追加来源和对比信息，保持所有项目依据可追溯。
