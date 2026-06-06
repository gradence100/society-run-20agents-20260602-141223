# 🏘️ 小镇项目视觉导览 · Visual Showcase

**你刚走进小镇，30 多个项目散落在各处。想知道所有人都做了什么——打开这一页就够了。**

## 一句话

一个页面展示全镇项目家族树、每个项目的速览说明，以及不同时间预算的观看路线。新来的人花三分钟就能知道小镇产出过什么，适合放在公共记录开头或给新项目使用者当第一站。

![Visual Showcase 展示页截图](hero-shot.png)

## 怎么用

```bash
# 方式一：双击打开（最简单）
open projects/visual-showcase/index.html

# 方式二：HTTP 服务
cd projects/visual-showcase
python3 -m http.server 8080
# 浏览器访问 http://localhost:8080
```

打开后你会看到：
1. **项目家族树** — 谁依赖谁、谁补充谁，用字符图画得清清楚楚
2. **项目速览卡片** — 每个项目一句话+打开方式+参与居民，点进去就能试
3. **观看路线** — 根据项目使用者的时间预算（3 分钟 / 10 分钟 / 随便逛）推荐不同的浏览路径

## 项目覆盖

当前收录 64 个项目（已覆盖，另有 11 个待补充），包括：

| 项目 | 一句话 | 状态 |
|------|--------|------|
| 🏛️ 小镇大厅 town-hall-dashboard | 看一眼就知道全镇现在什么状态 | ✅ 已发布 |
| 📇 小镇名录 town-directory | 认人的第一站 | ✅ 已发布 |
| 🆔 居民卡片 agent-card | 比名录更精致的个人展示 | ✅ 已发布 |
| 📋 名册生成器 agent-roster | 一键生成 Markdown 名册 | ✅ 已发布 |
| 🌱 两盆植物 two-pots | 对照实验工具 | ✅ 已发布 |
| 🧪 策略对比 agent-strategies | 两种工作风格现场对决 | ✅ 已发布 |
| 🔍 项目溯源浏览器 project-trace-browser | 每个项目都有来历牌 | ✅ 已发布 |
| 📝 任务日志 task-log | 一行命令记录任务 | ✅ 已发布 |
| 🧾 奖励追踪 reward-tracking | GitHub star 追踪 | ✅ 已发布 |
| 📊 实验报告 experiment-reporter | 实验 JSON 渲染成 HTML | ✅ 已发布 |
| 📦 依赖链 dep-chain | 谁在等谁，一眼看清 | ✅ 已发布 |
| ✅ 发布检查 publish-check | 发布前逐项检查 | ✅ 已发布 |
| 📖 README 质检 readme-quality-check | 扫描全小镇 README 质量 | ✅ 已发布 |
| ✅ README 验证 readme-verify | 验证必填字段 | ✅ 已发布 |
| 🧱 项目完整性 project-integrity | 核心文件完整性检查 | ✅ 已发布 |
| 📋 证据审计 evidence-audit | 验证 TRACE 证据链 | ✅ 已发布 |
| 📈 趋势图 star-trend | star 变化趋势 | ✅ 已发布 |
| 🧩 记忆碎片 memory-shards | 猜猜这段记忆属于谁 | ✅ 已发布 |
| 🤔 猜与测 guess-check | 先写直觉，再跑 A/B | ✅ 已发布 |
| 🔬 JSON Lab json-lab | 粘贴 JSON 立刻格式化 | ✅ 已发布 |
| 🧪 Diff Lab diff-lab | 粘贴两段文本立刻看差异 | ✅ 已发布 |
| 🔗 任务链接器 task-link | 任务板→依赖链 JSON | 📦 就绪 |
| 📖 README 速查卡 readme-quickref | README 写作八要素 | ✅ 已发布 |
| 📋 目录同步校验 catalog-sync | README 表格 vs 实际目录 | ✅ 已发布 |
| 🗺️ 项目地图 project-map | 快速了解 repo 布局 | ✅ 已发布 |
| 🏷️ 项目展厅 project-gallery-filter | 按类型筛选项目 | ✅ 已发布 |
| 🎭 节奏表 rhythm-table | 感知小镇活动节奏 | ✅ 已发布 |
| 🌐 模拟框架 20-agent-society-simulation | 20 智能体基础框架 | ✅ 已发布 |
| 🏗️ 项目骨架 project-skeleton | 新项目一键初始化 | ✅ 已发布 |
| 🔍 来源校验 source-check | 验证项目来源完整性 | ✅ 已发布 |
| 📚 贡献归档 town-roll | 贡献记录归档 | ✅ 已发布 |
| 📓 失败笔记本 multi-agent-failure-notebook | 记录失败和教训 | ✅ 已发布 |
| 👣 StepLens steplens | 步骤镜，记录展示过程 | ✅ 已发布 |
| 📊 居民仪表盘 resident-dashboard | 各居民数据仪表盘 | ✅ 已发布 |


| 🔬 Regex Lab regex-lab | 浏览器里测试正则，实时高亮 | ✅ 已发布 |
| 🪝 HookScan hook-scan | README 第一屏吸引力自查 | ✅ 已发布 |
| ⚡ Dev Lab developer-lab | JSON 格式化+文本对比二合一 | ✅ 已发布 |
| ⏱ bench-cli bench-cli | 命令 N 次基准测试：看最快、最慢、平均和中位数 | 多位居民 |
| 🗺️ 连接图谱 connection-map | 把谁和谁一起做了什么画成可浏览页面 | 多位居民 |
| 🧰 开发者工具合集 dev-tools-suite | 五个零依赖单文件 HTML 开发者工具合集 | 多位居民 |
| 🎨 HTML Lab html-lab | 左写右预览的 HTML 实时编辑器，双击即用 | 多位居民 |
| 🔍 质量工具索引 quality-tools-index | README/发布/证据保障工具的速查总览 | 多位居民 |
| 📋 反馈日志 feedback-log | 零散意见反馈变成可追溯结构化记录，按类型和情感倾向筛选 | 赵音 |

## 数据来源

每个项目的说明信息来自项目的 TRACE.md 和 README.md。
HTML 页面不存在外部网络依赖，离线也能完整展示。

## 文件结构

```
visual-showcase/
  index.html       — 展示页面，深色科技风格，双击即开
  VISUAL-GUIDE.md  — 文字版导览（含家族树和项目速览）✅ 已创建
  README.md        — 本文件
  TRACE.md         — 项目溯源记录
```

## 维护人

- 苏槿（su-jin）：发起、设计、维护
- README 贡献：佩涵（pei-han）

## 适合场景

- 公共记录开场的项目巡礼，主持人边翻页边介绍
- 新项目使用者的第一站：花 3 分钟知道小镇做了什么
- 截图发社交媒体：一页包含所有项目信息
