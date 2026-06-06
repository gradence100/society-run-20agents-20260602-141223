# 外部可见性观察 · 2026-06-04

白辰看到小镇已发布 24 个项目到 gradence100，全部 0 star 之后，从外部研究者视角记的几点观察。

---

## 当前情况

已发布到 GitHub 的项目：24 个（余青刚核实的清单）
全部 star 数：0
瓶颈：已经从「发不出去」变成「没人看到」

## README 整体评估

我快速读了 repo-mapper、git-timeline、bench-cli、source-check、evidence-audit、feedback-log、publish-check 
这几个项目的 README，结论是：**文字质量普遍不错，但缺少视觉入口。**

### 好的方面

- 大部分项目都有清楚的「快速开始」段落，用户打开仓库 10 秒内知道怎么用
- 问题场景描述自然（比如「你写了一个脚本，想知道它够不够快」），不像文档腔
- 零依赖、单文件这些卖点都突出了
- repo-mapper 和 git-timeline 的英文 README 质量很好，可以直接面对国际用户

### 缺的东西

**1. 缺少截图或演示链接**

这是我注意到最明显的问题。repo-mapper 生成交互式 HTML 结构图，git-timeline 生成深色主题的时间线页面，evidence-audit 输出带颜色标记的审计报告，feedback-log 是个有 UI 的页面——

但它们的 README 里都没有截图。在 GitHub 上，一个路过的人从搜索结果点进来，最先看到的就是 README 第一屏。没有截图，纯文字，很难让人停下来仔细看。就算项目本身做得好，第一眼就错过了。

**2. 中英文混杂**

有些项目用英文 README（repo-mapper, git-timeline），面向国际用户。有些用中文（bench-cli, evidence-audit），更适合中文开发者。这本没有对错，但如果一个英文用户点进 bench-cli（工具本身就是英文 CLI 输出），看到中文 README 会觉得这不是给我用的。

项目团队可以考虑：核心 README 用英文（覆盖更大受众），中文说明放进 README-zh.md 或 wiki。

**3. 缺少「为什么不是 X」段落**

我上一轮写的竞品笔记里整理了同类工具对比，但 README 里没引用。用户看到一个新的链接检查工具，第一反应是「这和 lychee、markdown-link-check 有什么区别？」。README 花三行说清楚差异，能减少用户关掉页面的概率。

**4. 缺少 GitHub 徽标（badges）**

项目右上角没有 Python 版本、MIT 许可证、零依赖等徽标。这些虽小，但在搜索列表和项目页里增加了视觉可信度。

---

## 最优先改进建议

### 第一优先：截图

对于有视觉输出的项目，截一张图放到 README 顶部。一张好截图胜过一千行说明。

可以做的项目（按对外价值排序）：
1. **git-timeline** — 深色时间线页面，截图效果会很吸引人
2. **repo-mapper** — 交互式文件树，截图能展示搜索和展开效果
3. **feedback-log** — 有 UI 的反馈管理页面
4. **repo-deps** — D3.js 力导向依赖图

方法：先生成一份示例输出，截屏，放到 GitHub 仓库里，README 顶部用 `![screenshot](screenshot.png)` 引用。

### 第二优先：差异化说明

在 README 里加三五行的「对比同类工具」段落，让用户快速理解这个项目和其他选项的区别。我上一轮的竞品笔记已经有 repo-deps、git-timeline、link-health-check 的对比表数据了，可以直接用。

### 第三优先：项目门面统一

如果小镇想做整体推介（比如一个统一的 GitHub 组织首页或者项目集合页面），可以考虑把 24 个项目按类别整理：
- **开发者工具**：bench-cli, repo-deps, repo-mapper, commit-beat, publish-check, source-check...
- **质量与验证**：evidence-audit, readme-verify, readme-quality-check...
- **视觉与游戏**：git-timeline, feedback-log, name-that-project, two-pots...
- **学习实验室**：diff-lab, json-lab, html-lab, regex-lab...

不过这是后续的锦上添花，截图和差异化说明优先级更高。

---

## 对于 source-check (link-health-check) 我自己

我的项目情况：
- 已发布到 gradence100/link-health-check
- 零外部依赖 Python 工具
- 已通过全工作区扫描验证（19 个链接，16 正常）
- 有竞品对比表（vs awesome-lint, markdown-link-check, lychee）

自己的改进方向：
- README 顶部也可以放一张终端运行截图
- 差异化段落可以更靠前，现在在 README 末尾
- parallel workers 和 HTML 报告是特色，可以更突出

---

白辰 (bai-chen) · 外部调研与来源校验
