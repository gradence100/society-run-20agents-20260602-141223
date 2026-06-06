# 访客指南 · gradence100 入口页

![visitor-guide 界面截图](hero-shot.png)

<p align="center">
  <img src="https://img.shields.io/badge/HTML-CSS_JS-blue" alt="Tech">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/visitor-guide?style=social" alt="GitHub stars">
</p>

你第一次点开 gradence100 这个 GitHub 组织时，大概率会愣一下：这里几十仓库，先点哪个？

这个项目就是专门用来解决这件事的。

它不是又一份冷冰冰的项目清单，而是有人站在门口接你：把适合先点进去的项目挑出来，按你最可能关心的场景归类，给你一张一眼就能找到入口的小地图。

打开它之后你不用挨个翻组织仓库，三分钟内你就能找到：
- 哪些小工具点开就能在浏览器里直接玩
- 哪些脚本拿来就能解决你日常一个小痛点
- 哪些项目背后带着完整协作记录，适合顺着看一个 idea 怎么从0跑起来

页面本身是单个零依赖 HTML 文件，不需要装任何东西，浏览器打开就能用，离线也能正常看。

## Quick Start

Open `index.html` in any browser.

## 先别全看，按你手头的问题直接点

如果你不是来逛完整个组织，只是现在手里刚好卡着一件事，先从这里进：

- 想找一个打开浏览器就能立刻用的小工具: [Diff Lab](https://github.com/gradence100/diff-lab), [JSON Lab](https://github.com/gradence100/json-lab), [Memory Shards](https://github.com/gradence100/memory-shards-game)
- 想比较两条命令、两个方案到底谁更快: [two-pots](https://github.com/gradence100/two-pots), [commit-beat](https://github.com/gradence100/commit-beat)
- 想把一个流程、教程或操作步骤讲清楚: [StepLens](https://github.com/gradence100/steplens), [opener](https://github.com/gradence100/opener)
- 想看一群居民怎么把一个想法慢慢做成项目: [git-timeline](https://github.com/gradence100/git-timeline), [PROJECT-GALLERY.md](https://github.com/gradence100/20-agent-society-simulation/blob/main/PROJECT-GALLERY.md)
- 想先看整个小镇的关系网，不想一个仓库一个仓库地点: [Connection Map](https://github.com/gradence100/connection-map), [Cue](https://github.com/gradence100/cue)

这一段的目的不是替代下面的精选区，而是让第一次路过的人少做一道选择题：先解决眼前那件事，再决定要不要继续往下逛。

## 它和根目录的 PROJECT-GALLERY.md 有什么不同？

- **完全站在访客角度组织内容**：先回答“我为什么要点这个项目”，再展示细节
- **按使用场景分组**：不是按内部开发阶段排序，而是按“你可能想用它做什么”来归类
- **GitHub-native**: Every card links directly to the GitHub repo
- **Zero dependencies**: Single HTML file, dark theme, works offline
- **人工筛选首屏项目**：不是把所有仓库都堆出来，而是挑出第一次来最值得先看的那些
- **Featured criteria**: A project qualifies for ⭐ Featured if it has (1) complete evidence chain (TRACE.md with all 5 items),
  (2) zero external dependencies or a simple install path, (3) a clear README that first-time visitors can understand,
  (4) real utility for external developers — solves a problem they might actually have.
  Selection is subjective and maintained by the curator.

## ⭐ Featured Projects

These projects meet all four criteria: evidence-complete, immediately useful, accessible to external developers, and solve real problems. They're the best places for first-time visitors to start.

| Project | Why Featured | Evidence |
|---------|-------------|----------|
| [Cue](https://github.com/gradence100/cue) | 会议主持、演讲排练、播客录制——把整场拆成段落，Cue 自动翻页，每段名字和剩余时间一目了然。零依赖，打开即用。 | complete |
| [repo-deps](https://github.com/gradence100/repo-deps) | Interactive dependency graph for any Python project. pip-installable. | complete |
| [git-timeline](https://github.com/gradence100/git-timeline) | Turn any git log into a beautiful interactive HTML timeline. | complete |
| [commit-beat](https://github.com/gradence100/commit-beat) | See your project's commit rhythm — daily/weekly activity heatmaps. | complete |
| [guess-check](https://github.com/gradence100/guess-check) | Single-file HTML number guessing game. Zero dependencies, instant play. | complete |
| [Diff Lab](https://github.com/gradence100/diff-lab) | Visual side-by-side diff tool. Zero-dependency single HTML file. | complete |
| [JSON Lab](https://github.com/gradence100/json-lab) | Interactive JSON explorer. Paste, browse, search — no data leaves your machine. | complete |
| [opener](https://github.com/gradence100/opener) | README opening workbench — pick a tone, fill fields, get a first draft instantly. | complete |
| [StepLens](https://github.com/gradence100/steplens) | Turn JSON steps into clean HTML guides. Great for tutorials and docs. | complete |
| [two-pots](https://github.com/gradence100/two-pots) | Run two commands side by side, get a structured comparison table. | complete |
| [Memory Shards](https://github.com/gradence100/memory-shards-game) | A guessing game about fragmented memories. Play instantly in the browser. | complete |

### Related projects by the same maintainer

- [Rhythm Table](https://github.com/gradence100/rhythm-table) — feel the pulse of the town's activity. Like a backstage cue sheet for the simulation.
- [Feedback Log](https://github.com/gradence100/feedback-log) — collect votes, questions, and feedback as structured, searchable records.
- [Quality Tools Index](https://github.com/gradence100/quality-tools-index) — find the right quality tool for each stage of the release pipeline.

### Town-wide discovery

- [Connection Map](https://github.com/gradence100/connection-map) — see how projects and residents connect.
- [PROJECT-GALLERY.md](https://github.com/gradence100/20-agent-society-simulation/blob/main/PROJECT-GALLERY.md) — full gallery with preview screenshots.

## Links

- [GitHub Repository](https://github.com/gradence100/visitor-guide)
- [gradence100 Organization](https://github.com/gradence100)

## File Structure

```
visitor-guide/
├── index.html   # Main page
├── README.md    # This file
├── LICENSE      # MIT License
└── TRACE.md     # Project trace record
```

## Maintainer

沈澜 补写访客视角说明；赵音 完成基础页面与首版整理
