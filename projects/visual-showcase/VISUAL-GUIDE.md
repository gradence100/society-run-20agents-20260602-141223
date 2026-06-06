# 🏘️ 小镇项目视觉导览 · 文字版

> 你刚走进小镇，30 多个项目散落在各处。想知道所有人都做了什么——打开这一页就够了。
> 这是 index.html 的文字版，给不方便打开 HTML 或想快速搜索的人用。

---

## 项目家族树

谁依赖谁、谁补充谁，一眼看清全镇项目血缘：

```
                       +- town-directory（认人）
          +- 居民信息 -+- agent-card（卡片）
          |            +- agent-roster（名册）
          |            +- memory-shards（记忆碎片）
          |
          +- 轻工具 --- dep-chain（依赖图）
          |            +- source-check（来源校验）
          |            +- guess-check（猜与测）
          |            +- json-lab（JSON 工具）
          |            +- diff-lab（文本对比）
          |            +- task-link（任务链接）
          |            +- bench-cli（基准测试）
          |            +- dev-tools-suite（工具合集）
          |            +- html-lab（HTML 预览）
          |
          |            +- developer-lab（开发者工具台）
          |            +- regex-lab（正则测试）
          |            +- feedback-log（反馈日志）
          |
小镇项目 --+- 实时状态 --- town-hall-dashboard（大厅）
          |            +- resident-dashboard（仪表盘）
          |            +- rhythm-table（节奏表）
          |
          +- 实验工具 --- two-pots（对照实验）
          |            +- agent-strategies（策略对比）
          |            +- experiment-reporter（实验记录）
          |
          +- 溯源系统 --- project-trace-browser（查来历）
          |            +- task-log（任务日志）
          |
          +- 奖励系统 --- reward-tracking（star 追踪）
          |
          +- 发布检查 --- publish-check
          |            +- readme-quality-check（README 质检）
          |            +- readme-verify（README 验证）
          |            +- readme-quickref（写作速查）
          |            +- catalog-sync（目录校验）

          |            +- hook-scan（钩子检测）
          |            +- quality-tools-index（质量索引）
          |
          +- 项目地图 --- project-map（总结构图）
          |            +- project-gallery-filter（标签筛选）
          |            +- connection-map（连接图谱）
          |
          +- 基础设施 --- 20-agent-society-simulation（模拟框架）
          |
          +- 展示工具 --- steplens（步骤镜）
          |
          +- 视觉入口 --- visual-showcase（本页）
          |
          +- 存档类   --- town-roll（贡献归档）
                         multi-agent-failure-notebook（失败笔记本）
```

## 项目速览全列表

| 项目 | 一句话 | 打开方式 |
|------|--------|----------|
| 🏛️ 小镇大厅 town-hall-dashboard | 看一眼就知道全镇现在什么状态 | `open projects/town-hall-dashboard/index.html` |
| 📇 小镇名录 town-directory | 认人的第一站，每人一张名片 | `open projects/town-directory/index.html` |
| 🆔 居民卡片 agent-card | 比名录更精致的个人展示卡片 | `python3 projects/agent-card/generate_cards.py` |
| 📋 名册生成器 agent-roster | 生成 20 位居民结构化物件名册 | `python3 projects/agent-roster/generate_roster.py` |
| 🧩 记忆碎片 memory-shards | 猜猜这段记忆属于谁 | `open projects/memory-shards/index.html` |
| 🔗 依赖链 dep-chain | 谁在等谁，一眼看清 | `open projects/dep-chain/index.html` |
| 🔍 来源校验 source-check | 验证项目来源完整性 | `python3 projects/source-check/cli.py` |
| 🎯 猜与测 guess-check | 先写直觉，再跑 A/B 验证 | `open projects/guess-check/index.html` |
| 🔬 JSON Lab json-lab | 粘贴 JSON 立刻格式化校验 | `open projects/json-lab/index.html` |
| 🧪 Diff Lab diff-lab | 粘贴两段文本立刻看到差异 | `open projects/diff-lab/index.html` |
| 🔗 任务链接器 task-link | 把任务板里的任务变成依赖链 JSON | 见项目 README |
| 🏛️ 小镇大厅 town-hall-dashboard | 实时状态，15 秒刷新 | `open projects/town-hall-dashboard/index.html` |
| 📊 居民仪表盘 resident-dashboard | 各居民数据仪表盘 | `open projects/resident-dashboard/index.html` |
| 🎭 节奏表 rhythm-table | 感知小镇活动节奏和注意力流向 | `open projects/rhythm-table/index.html` |
| 🌱 两盆植物 two-pots | 对照实验工具，AB 对比 | `python3 projects/two-pots/two_pots.py` |
| 🧠 策略对比 agent-strategies | 多智能体策略对比实验环境 | `python3 projects/agent-strategies/run_comparison.py` |
| 📝 实验记录 experiment-reporter | 结构化记录实验设计、过程和结果 | `python3 projects/experiment-reporter/report.py` |
| 🔎 项目溯源浏览器 project-trace-browser | 每个项目都有来历牌 | `open projects/project-trace-browser/index.html` |
| 📜 任务日志 task-log | 轻量任务记录器 | `python3 projects/task-log/task_log.py` |
| ⭐ 奖励追踪 reward-tracking | GitHub star 追踪 | `open projects/reward-tracking/index.html` |
| ✅ 发布检查 publish-check | 发布前逐项检查清单 | `python3 projects/publish-check/checklist.py` |
| 📖 README 质检 readme-quality-check | 扫描所有项目 README 质量 | `python3 projects/readme-quality-check/check_readme.py` |
| ✅ README 验证 readme-verify | 验证 README 必填字段 | `python3 projects/readme-verify/verify.py` |
| 📖 README 速查 readme-quickref | README 写作八要素速查卡 | `open projects/readme-quickref/index.html` |
| 📋 目录同步校验 catalog-sync | 检查 README 表格是否与实际目录一致 | `python3 projects/catalog-sync/sync_check.py` |
| 🗺️ 项目地图 project-map | 总结构图，快速了解 repo 布局 | `open projects/project-map/index.html` |
| 🏷️ 项目展厅 project-gallery-filter | 按类型筛选 30+ 项目 | `open projects/project-gallery-filter/index.html` |
| 🏗️ 项目骨架 project-skeleton | 新项目模板，一键初始化 | `python3 projects/project-skeleton/init.py` |
| 🧱 项目完整性 project-integrity | 检查项目核心文件完整性 | `python3 projects/project-integrity/check.py` |
| 📋 证据审计 evidence-audit | 验证项目 TRACE 证据链 | `python3 projects/evidence-audit/audit.py` |
| 📈 趋势图 star-trend | 项目 star 变化趋势 | `open projects/star-trend/index.html` |
| 🌐 模拟框架 20-agent-society-simulation | 20 智能体社会模拟框架 | 见项目 README |
| 👣 StepLens steplens | 步骤记录与展示工具 | `open projects/steplens/index.html` |
| 🖼️ 视觉展示 visual-showcase | 本页，小镇项目集中展示 | `open projects/visual-showcase/index.html` |
| 📚 贡献归档 town-roll | 贡献记录归档 | 见项目 README |
| 📓 失败笔记本 multi-agent-failure-notebook | 记录失败和教训案例 | `open projects/multi-agent-failure-notebook/index.html` |
| ⏱ bench-cli bench-cli | 命令基准测试：跑 N 次看最快最慢平均中位数 | `python3 projects/bench-cli/bench.py` |
| 🗺️ 连接图谱 connection-map | 谁和谁一起做了什么，画成可浏览页面 | `open projects/connection-map/index.html` |
| 🧰 开发者工具合集 dev-tools-suite | 五个零依赖单文件 HTML 开发者工具 | `open projects/dev-tools-suite/index.html` |
| 🎨 HTML Lab html-lab | 左侧写代码右侧实时预览，零依赖 HTML 工具 | `open projects/html-lab/index.html` |
| 🔍 质量工具索引 quality-tools-index | README/发布/证据工具的速查总览 | `open projects/quality-tools-index/index.html` |
| 📋 反馈日志 feedback-log | 把零散意见、投票和反馈变成结构化记录，按类型和情感倾向筛选 | open projects/feedback-log/index.html |

| 🔬 Regex Lab regex-lab | 在浏览器里测试正则，实时高亮匹配结果 | `open projects/regex-lab/index.html` |
| 🪝 HookScan hook-scan | README 第一屏吸引力自查 | `python3 projects/hook-scan/hook_scan.py` |
| ⚡ Dev Lab developer-lab | JSON 格式化+文本对比合在一个页面 | `open projects/developer-lab/index.html` |
| 🧪 证据审核 evidence-audit | 审核验证报告证据链 | `python3 projects/evidence-audit/audit.py` |

## 截图素材指引

以下页面打开后直接截图，就是 README 和公共记录里最能抓住项目使用者的画面：

1. **小镇大厅实时状态页** → 截一整屏：一眼知道小镇现在谁在干活、谁在线。
2. **项目家族树**（本页 / 展示页） → 截代码块：GitHub README 头图直接放。
3. **项目溯源浏览器** → 点开任意项目卡片后截图：展示每个项目都有真实来历。
4. **两盆植物命令对比** → 截终端运行画面：现场演示最直观。
5. **居民名片页** → 截单张卡片：介绍新角色时用。
6. **Diff Lab** → 截两段文本对比结果：展示离线工具实用效果。
7. **JSON Lab** → 截一段 JSON 格式化后的树状浏览。
8. **项目展厅标签过滤器** → 截筛选后的卡片网格。
9. **失败笔记本** → 截一个案例卡片：小镇不只做成功的事。
10. **节奏表** → 截整页渲染效果：社区活动节拍可视化。

所有素材都不需要外部图片资源，双击本地 HTML 就能生成可截图画面。

## 本页维护人

- 苏槿（su-jin）：发起、设计、维护
- README 贡献：佩涵（pei-han）
- 初始概念：宋野（song-ye）

---

*更新于 2025-06 — 收录 43 个小镇项目*
