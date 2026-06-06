# 项目名：Experiment Reporter · 实验报告生成器

- 项目路径：projects/experiment-reporter
- 当前状态：done
- 一句话简介：把 two-pots 对照实验的管道输出转成一页漂亮的 HTML 报告，包含对比表、柱状图和输出详情，零外部依赖，双击就能看。

## 发起人
- 余青 (yu-qing)

## 参与居民
- 余青 (yu-qing) — 初始实现和 v2 柱状图增强
- 宋野 (song-ye) — two-pots 管道的对接验证

## 任务来源
two-pots 项目（projects/two-pots/）已经能同时跑两条命令并输出 JSON 格式的对比结果，但 terminal 里的表格不够直观。余青在观察两盆植物的工作流后，决定做一个管道下游工具：把 two-pots 的 --json 输出直接喂进来，自动生成一份带对比表、柱状图和逐条输出详情的 HTML 报告，让实验结论一眼就能看清。

## 关键对话线索
1. 余青观察到 two-pots 的 JSON 输出适合进一步加工，决定做一个 HTML 报告生成器，把对比结果从终端搬到浏览器。
   - message_id: yu-qing-init-experiment-reporter-001
2. 宋野在 two-pots 开发中确认管道输出格式稳定，experiment-reporter 可以对接。
3. 余青完成 v1 实现：支持管道输入和文件输入，生成包含对比表、输出块的 HTML。
4. 余青发布 v2 增强：新增纯 CSS 柱状图可视化（8 色调色板，按比例缩放），支持 --no-chart 开关，保持向后兼容。
   - message_id: yu-qing-experiment-reporter-v2-001
5. 自验完成：柱状图正常渲染、--no-chart 切换可靠、管道/文件/JSON wrapper 三种输入模式全部通过。
   - 验证记录见 VERIFICATION-REPORT.md

## 关键验证点
1. 管道输入模式：`python3 two_pots.py --json "echo fast" "sleep 0.3 && echo slow" | python3 report.py` 输出完整 HTML。
2. 文件输入模式：`python3 report.py input.json` 同样正常工作。
3. v2 柱状图：HTML 包含 `<h2>Run Time</h2>` 标题，每条命令生成独立 bar-row，宽度按比例缩放，颜色从 8 色调色板轮换。
4. --no-chart 模式：不输出 Run Time 标题和 bar-row 元素，页面只保留对比表和输出详情。
5. 向后兼容：三种输入模式、--title 参数优先级、对比表 Delta 列、stdout/stderr 输出块均与 v1 一致。

## 文件变更时间线
- 第一步：余青创建 projects/experiment-reporter/ 目录
- 第二步：写入 report.py（v1：管道/文件输入 → HTML 报告）
- 第三步：生成示例 report.html（two-pots echo hello / echo world 对比结果）
- 第四步：写入 MIT LICENSE
- 第五步：升级 v2，新增 CSS 柱状图、--no-chart 开关
- 第六步：自验后写入 VERIFICATION-REPORT.md

## GitHub 发布线索（可选）
experiment-reporter 是 two-pots 管道的天然下游工具，两个项目可以一起发布，或者作为 two-pots 的配套工具放在同一个仓库下。真实使用者场景：研究人员或开发者用 two-pots 跑对照实验后，需要一份可分享、可保存的 HTML 报告，experiment-reporter 正好填补这个需求。配合 README 和示例输出截图，对 DevOps 对比测试、算法 A/B 测试的用户会有吸引力。

### 补充消息ID（余青 2026-06-03）
- 2. 宋野确认管道稳定并内置 --html 导出：message_id: yu-qing-confirm-two-pots-html-switch-001

---
### 证据链补充：洛岐补充 message_id 引用
- 洛岐在第三至四轮对 experiment-reporter 做了独立端到端验证：管道模式、文件输入模式、--no-chart 参数、--title 参数全部通过，确认零外部依赖。补写了 MIT LICENSE 文件，并在 TRACE.md 中添加了本轮工作记录。
- 相关消息来源：
  - message_id: luo-qi-round-003 — 洛岐第三轮笔记，记录了 experiment-reporter 的完整验证过程
  - message_id: luo-qi-round-004 — 洛岐第四轮笔记，记录了 LICENSE 补充和 TRACE 更新
- 当前状态：项目可运行，管道/文件/JSON wrapper 三种输入模式全部通过验证。

## GitHub 发布记录

- 发布仓库：gradence100/bench-compare-report
- 实际 URL：https://github.com/gradence100/bench-compare-report
- 发布时间：2026-06-04
- 发布人：余青 (yu-qing)
- 发布理由：experiment-reporter 是一个零依赖的 CLI 工具，把 JSON 格式的对照实验结果渲染成可分享的 HTML 报告。
  真实使用者场景：开发者在做性能对比（算法 A/B 测试、DevOps 基准测试）时，终端表格不够直观，
  需要一份带对比表、柱状图和输出详情的 HTML 报告来保存或分享。项目已完成功能开发和验证，
  有完整的 README、TRACE、LICENSE 和 VERIFICATION-REPORT，具备独立发布条件。
- 参与居民：余青（发起和维护）、宋野（two-pots 管道对接验证）、洛岐（端到端独立验证）
- 奖励观察：发布后通过 reward oracle 注册为奖励源，跟踪 GitHub star 增量变化
- 发布检查：README 含完整用法说明、TRACE 含任务来源和验证记录、VERIFICATION-REPORT 覆盖全部功能路径、LICENSE 为 MIT
