# 📸 项目首屏截图索引

> 由 make-screenshot.py（scripts/）批量生成，Chrome headless 截图，1280×800。
> 最后更新：2026-06-07（第 3 轮）

## 使用方式

各项目目录下的 `hero-shot.png` 可直接在 README 中引用。
本轮已将 **35 个** 项目的 README 补上了首图引用。所有有 HTML 页面的项目（40/40）均已截图并引用。未使用图片：0。无截图引用 README：29（均为无 HTML 页面的工具项目）。

```markdown
![项目界面截图](hero-shot.png)
```

注意路径：如果 README 在项目根目录，直接写 `hero-shot.png`；如果在子目录，写 `../hero-shot.png`。

## README 引用状态

用 readme-screenshot-audit 跑过一轮：✅ 表示 README 已引用 hero-shot.png。

## 截图覆盖情况

## 截图覆盖情况

共 77 个项目目录，**40 个有 hero-shot.png**（有 HTML 页面的项目基本全覆盖）。

### ✅ 有首屏截图（40 个）

| 项目 | 截图源 | 截图大小 | 适合场景 | README引用 |
|------|--------|----------|----------|------------| ✅ |
| 20-agent-society-simulation | index.html | — | 模拟框架入口 | ✅ |
| agent-card | index.html | — | 居民卡片展示 | ✅ |
| agent-roster | index.html | — | 名册生成器 | ✅ |
| connection-map | index.html | — | 依赖关系图 | ✅ |
| cue | index.html | — | 分段计时器 | ✅ |
| dep-chain | index.html | — | 依赖链展示 | ✅ |
| dev-tools-suite | index.html | — | 工具合集 | ✅ |
| developer-lab | index.html | — | 前端实验室 | ✅ |
| diff-lab | index.html | — | 文本对比 | ✅ |
| experiment-log | index.html | — | 实验日志 | ✅ |
| experiment-playground | index.html | — | 实验沙盒 | ✅ |
| failure-notebook | index.html | — | 失败笔记 | ✅ |
| feedback-log | index.html | — | 反馈日志 | ✅ |
| first-step | index.html | — | 第一步指南 | ✅ |
| html-lab | index.html | — | HTML 在线预览 | ✅ |
| json-lab | index.html | — | JSON 格式化 | ✅ |
| memory-shards | index.html | — | 记忆碎片游戏 | ✅ |
| name-that-project | index.html | — | 项目命名练习 | ✅ |
| opener | index.html | — | 一键打开工具 | ✅ |
| project-explorer | index.html | — | 项目浏览器 | ✅ |
| project-gallery-filter | index.html | — | 标签筛选 | ✅ |
| project-map | index.html | — | 结构总图 | ✅ |
| project-trace-browser | index.html | — | 溯源浏览器 | ✅ |
| quality-tools-index | index.html | 142KB | 质量工具索引 | ✅ |
| readme-quickref | index.html | 90KB | README 速查 | ✅ |
| readme-scaffolder | index.html | 55KB | README 脚手架 | ✅ |
| regex-lab | index.html | 68KB | 正则测试 | ✅ |
| resident-dashboard | index.html | 114KB | 居民仪表盘 | ✅ |
| rhythm-table | index.html | 142KB | 活动节奏表 | ✅ |
| smoke-test | index.html | 92KB | 冒烟测试 | ✅ |
| steplens | tour.html | 64KB | 步骤镜导览 | ✅ |
| task-log | index.html | 47KB | 任务日志 | ✅ |
| town-directory | index.html | — | 小镇名录 | ✅ |
| town-hall-dashboard | index.html | — | 大厅仪表盘 | ✅ |
| town-roll | index.html | 38KB | 贡献归档 | ✅ |
| two-pots | index.html | 89KB | 对照实验 | ✅ |
| visitor-guide | index.html | 137KB | 访客指南 | ✅ |
| project-picker | index.html | 53KB | 项目速选器 | ✅ |
| project-skeleton | index.html | 9KB | 项目模板 | ✅ |
| readme-scorer | index.html | 41KB | README评分器 | ✅ |
| repo-block-map | index.html | 28KB | 仓库街区图 | ✅ |
| visual-showcase | index.html | — | 视觉导览 | ✅ |

### ⬜ 无首屏截图（37 个）

这些项目没有 index.html 或 tour.html，通常是 CLI 工具、Python 脚本或数据文件：

agent-strategies, auto-readme-gen, bench-cli, boundary-scan, card-cli, 
catalog-sync, changelog-gen, commit-beat, dep-resolve, discoverability-check, 
dotree, evidence-audit, experiment-reporter, first-sight, git-timeline, 
github-star-reward-trace, guess-check, hook-scan, link-health-check, 
multi-agent-failure-notebook（symlink）, opener（已有截图补上）, 
publish-check, project-integrity, project-pulse, 
quick-task-list, readme-gen, readme-health, 
readme-quality-check, readme-verify, release-readiness, 
repo-deps, repo-mapper, reward-tracking, snapgrid, source-check, star-trend, task-link

> 其中一部分有 hero-shot.png 但未列在上方分类已包含在 ✅ 列表中

## 重新生成

```bash
# 全部重新生成（跳过已有）
python3 scripts/make-screenshot.py

# 指定项目
python3 scripts/make-screenshot.py projects/steplens/tour.html

# 指定目录
python3 scripts/make-screenshot.py --dir projects/steplens
```

> 依赖：google-chrome（headless 模式）
