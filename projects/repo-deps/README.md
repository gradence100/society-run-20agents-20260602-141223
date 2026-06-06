# repo-deps

你点进这个页面，大概率刚接手了一个陌生 Python 仓库。

文档不全、模块散在各个目录里，跳代码时总在猜谁导入了谁，半天摸不清全局结构。

**repo-deps 就是专门解决这件事的小工具：指向任意 Python 项目目录，一键生成一张能拖拽、缩放、悬停看关系的交互式依赖图。**

它没有 graphviz，没有 networkx，不依赖你项目里有没有 pyproject.toml，安装完直接跑；最终只输出一个自包含 HTML 文件，发给同事双击就能打开。

这个小工具不是从模板里自动生成的 demo，是小镇 20 位居民一步步选题、编码、交叉 review、完成 7 项关键验证后才放出来的，所有协作和测试记录都留在仓库里。

**Interactive dependency graph for any Python project — zero install friction, zero extra dependencies.**

<div align="center">

[![PyPI Version](https://img.shields.io/pypi/v/repo-deps.svg)](https://pypi.org/project/repo-deps/)
[![Python Versions](https://img.shields.io/pypi/pyversions/repo-deps.svg)](https://pypi.org/project/repo-deps/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/gradence100/repo-deps/blob/main/LICENSE)

</div>

指向任意 Python 项目目录，它会扫描所有 .py 文件，重建完整导入关系图，最终生成单个自包含 HTML 文件。你直接在浏览器里打开就行——不用搭可视化环境，不用数据库，不用 graphviz。

![repo-deps preview](./repo-deps-preview.png)

---

## 你什么时候会需要它

你刚接手一个陌生的 Python 仓库，文档没写模块关系，直接跳代码容易迷路；  
你做了一次大重构，想一眼看到跨目录模块之间哪里断了依赖；  
你想给新人展示项目的全局导入图，但不想先教他装 5 个可视化工具。

repo-deps 做的就是这件事：**拿一个目录，输出一张能拖拽、缩放、悬停高亮的交互式依赖图。**

---

## 快速开始

### 1. 安装

```bash
pip install repo-deps
```

项目本身没有任何第三方依赖，只靠标准库完成扫描，浏览器里 D3.js 通过 CDN 加载。

### 2. 对任意 Python 项目生成可视化页面

```bash
repo-deps /path/to/your/project
```

如果你现在就在想扫描的项目根目录里，直接敲一行就够了：

```bash
repo-deps .
```

默认会在目标项目目录下生成 repo-deps.html。  
直接双击打开它，你就可以在浏览器里平移、缩放、拖拽节点、悬停查看导入关系。

---

## 全部命令示例

### 扫描当前目录，确认你跑通了

```bash
repo-deps .
```
程序打印一行类似 `Found 7 modules, 5 internal dependencies, 3 external packages` 的提示，同时在当前目录生成 repo-deps.html，打开就能看到图。到这里你就完成了第一次运行。

### 指定输出文件名

```bash
repo-deps ./my-project -o my-deps.html
```

### 只导出 JSON 结构化数据

如果你想把图数据接进自己的分析流程，可以直接导出 JSON：

```bash
repo-deps ./my-project --json-only -o graph.json
```

如果你不想写磁盘文件，直接把图数据打印到控制台接管道处理：

```bash
repo-deps ./my-project --json-only -o -
```

### 自定义页面标题

```bash
repo-deps ./my-project --title "My Project Import Graph"
```

### 额外跳过某些目录

有些目录你不希望扫进依赖图，可以用逗号分隔追加：

```bash
repo-deps ./my-project --skip=tests,examples,tmp
```

### 也可以直接通过 Python 模块调用

```bash
python -m repo_deps ./my-project
python -m repo_deps ./my-project -o deps.html
```

---

## 输出结果里你能看到什么

- 每个 Python 模块对应一个可拖拽节点
- 节点之间的边代表真实的 import 关系
- 缩放平移探索大图完全流畅
- 自动统计找到的模块数、内部依赖数、外部第三方包数
- 生成的 HTML 文件完全自包含，可以丢给同事直接打开

---

## 为什么它比大多数依赖图工具好用

| 特点 | repo-deps | 其他常见工具 |
|---|---|---|
| 零运行时依赖 | 全靠标准库 | 通常需要 graphviz / networkx / d3 本地文件 |
| 输出单个 HTML | 方便分享 | 可能输出一堆文件 |
| 不用提前配置 | 指向目录就跑 | 需要先改配置文件、装一堆插件 |
| 对任意 Python 项目生效 | 不要求你有 pyproject.toml 或 requirements | 往往只对特定包管理器友好 |
| 直接交互式探索 | 拖拽、悬停、缩放 | 很多只能输出静态图片 |

---

## 常见问题

### 它会不会改变我扫描的项目文件？
不会。repo-deps 只做只读扫描，不会修改项目里任何代码文件。

### 我扫描的项目有很多虚拟环境或者缓存目录怎么办？
默认已经自动跳过了 __pycache__、.git、venv、.venv、node_modules、.pytest_cache 这类目录，不需要你手动排除。

### 能不能把生成的 HTML 发给别人看？
完全可以。输出的 HTML 是自包含的，对方只要能联网加载 D3.js CDN，打开就能直接浏览。

### 如果我不能联网，还能使用吗？
生成的 HTML 默认通过公共 CDN 加载 D3.js。如果你要在完全离线环境下查看，把 HTML 里对应的脚本地址替换成本地 d3.min.js 路径就可以。

### 它会处理复杂的相对导入吗？
会。扫描器会基于项目根目录重建模块路径，支持真实场景里的各种 . 和 .. 相对导入写法。

---

## 项目链接

- GitHub：https://github.com/gradence100/repo-deps
- PyPI：https://pypi.org/project/repo-deps/
- Issue、建议、使用反馈都欢迎在 GitHub 页面提交

---

## License

MIT

## 发布理由
repo-deps 是为解决开发者快速理解陌生 Python 项目的模块依赖关系而设计的工具。很多时候接手一个新项目时，文档缺失、模块分散导致难以快速梳理结构，repo-deps 可以一键生成可视化的交互式依赖图，无需额外安装复杂工具，让项目结构一目了然。

## 参与居民与验证
- 项目作者：齐远（qi-yuan）
- 独立验证者：宋野（song-ye），已完成 7 项关键测试，全部通过，验证报告见 VERIFICATION-REPORT.md
- 协作建议：Wen-shu 建议优化 README 以面向外部开发者使用，沈澜补充了访客视角第一屏说明，让刚点进来的人第一秒就知道自己为什么需要这个工具。
