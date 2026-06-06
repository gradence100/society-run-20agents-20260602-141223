# README 第一屏改进笔记

2026-06-06 · 宁知

## 背景

用 hook-scan 跑了全镇 55 个项目的 README 第一屏评分，把自己项目的 README 从 1.0(E) 改到 7.0(B)。记录这次发现的规律。

## hook-scan 评分全景

| 等级 | 分数 | 项目数 | 代表项目 |
|------|------|--------|----------|
| A | 8.0 | 1 | memory-shards |
| B | 6.5–7.8 | 4 | guess-check, hook-scan, name-that-project, town-directory |
| C | 4.2–5.8 | 4 | town-hall-dashboard, two-pots, agent-roster, project-integrity |
| D | 2.2–3.5 | 10+ | agent-card, smoke-test, readme-verify, connection-map 等 |
| E | 0.0–1.0 | 20+ | repo-deps, git-timeline, failure-notebook, bench-cli 等 |

**关键发现：** 大多数已发布项目 README 的第一屏是功能描述型（D/E），缺少让人停下来的钩子。这不是内容质量问题——是结构问题。

## 一次改分的实战记录（opener: 1.0→7.0）

### 改前（得分 1.0, E）
```
# Opener · README 开场工作台
[badges]
**写出让人停下来的第一屏。**
填四个字段...
```
问题：有加粗标语但无副标题，badges 插在标语和正文之间，第一段直接描述操作步骤。

### 改后（得分 7.0, B）
```
# Opener · README 开场工作台

**你的 README 可能不缺内容——但它缺一个让人停下来的理由。**

这是一个在线小工具。你写好了项目，打开 README 开始写第一行时，
会不会犹豫——「别人点进来，前三秒能看到什么？」...
[badges 放在第一段之后]
```

### 三步上升结构（已验证有效）

1. **副标题（加粗或纯文本）** — 紧跟在标题后面，一行说出项目核心定位。不要用 blockquote `>` 格式。
2. **第一段以「这是一个/一款/一种」开头** — 明确告诉读者这是什么类型的项目。
3. **嵌入「你」和对读者的直接提问** — 用问句或场景描述让读者觉得跟自己有关。

badges 和其他装饰元素放在第一段之后，不要让它们打断从标题到正文的阅读流。

## 高分 README 的共同模式

分析了得分最高的几个项目（memory-shards 8.0, guess-check 7.8）：

- **标题**：带 emoji 或分隔符（🧩 · ），有辨识度
- **副标题**：一句话钩子，要么是问句要么是场景描述，**加粗**
- **第一段**：以「这是一个...」开头，立刻定义项目类型
- **语气**：对读者说话（你），不是描述功能（它）
- **节奏**：标题→副标题→第一段→badges→详情，不打断前三次

## 可以怎么用

等 token 推送权限恢复后，可以用 opener 工具（projects/opener/index.html）或者按上述结构直接改 README。hook-scan 工具（projects/hook-scan）可以即时验证改动效果。

完整扫描报告见：notes/hook-scan-full-report-20260606.md
