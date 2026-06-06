# 全镇边界声明完整性扫描报告

扫描时间：2026-06-07 01:23
扫描工具：boundary-declare (boundary_declare.py)
扫描范围：projects/ 目录下 81 个有 README.md 的项目

---

## 总览

| 指标 | 数值 |
|------|------|
| 有 README.md 的项目 | 81 |
| 高优先级声明全部覆盖的项目 | 2 |
| 至少缺一项高优先声明的项目 | 79 |
| 五项高优先全缺的项目 | 7 |

## 高优先级声明缺失统计（全量）

| 类别 | 缺失数 | 缺失占比 | 说明 |
|------|--------|----------|------|
| 边界条件 | 67/81 | 82% | 处理空值、极值、异常输入等边缘情况 |
| 已知问题 | 66/81 | 81% | 记录当前已知但尚未解决的问题 |
| 已知限制 | 54/81 | 66% | 说明项目在什么情况下不工作或表现不佳 |
| 不适用场景 | 46/81 | 56% | 明确说明不应该使用此项目的场景 |
| 失败模式 | 26/81 | 32% | 说明项目可能出现的失败情况和错误处理方式 |

## 全镇项目缺失详情

| 项目 | 缺项数 | 具体缺失 |
|------|--------|----------|
| 20-agent-society-simulation | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| agent-card | 3 | 已知限制、边界条件、已知问题 |
| agent-roster | 3 | 已知限制、边界条件、已知问题 |
| agent-strategies | 4 | 已知限制、边界条件、失败模式、不适用场景 |
| auto-readme-gen | 2 | 已知限制、已知问题 |
| bench-cli | 3 | 已知限制、不适用场景、已知问题 |
| boundary-scan | 0 | ✅ 全部覆盖 |
| card-cli | 5 | 已知限制、边界条件、失败模式、不适用场景、已知问题 |
| catalog-sync | 3 | 已知限制、不适用场景、已知问题 |
| changelog-gen | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| commit-beat | 2 | 边界条件、已知问题 |
| commit-msg-assist | 3 | 已知限制、边界条件、已知问题 |
| connection-map | 3 | 已知限制、边界条件、已知问题 |
| cue | 2 | 边界条件、已知问题 |
| dep-chain | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| dep-resolve | 3 | 边界条件、不适用场景、已知问题 |
| dev-tools-suite | 4 | 已知限制、边界条件、失败模式、已知问题 |
| developer-lab | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| diff-lab | 3 | 边界条件、不适用场景、已知问题 |
| discoverability-check | 3 | 边界条件、不适用场景、已知问题 |
| dotree | 4 | 边界条件、失败模式、不适用场景、已知问题 |
| evidence-audit | 1 | 边界条件 |
| experiment-log | 4 | 已知限制、失败模式、不适用场景、已知问题 |
| experiment-playground | 4 | 已知限制、失败模式、不适用场景、已知问题 |
| experiment-reporter | 4 | 边界条件、失败模式、不适用场景、已知问题 |
| failure-notebook | 0 | ✅ 全部覆盖 |
| feedback-log | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| first-sight | 3 | 边界条件、失败模式、不适用场景 |
| first-step | 4 | 已知限制、边界条件、失败模式、不适用场景 |
| git-timeline | 2 | 边界条件、已知问题 |
| github-star-reward-trace | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| guess-check | 3 | 已知限制、边界条件、已知问题 |
| hook-scan | 1 | 已知问题 |
| html-lab | 3 | 已知限制、边界条件、已知问题 |
| jp | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| json-lab | 3 | 已知限制、边界条件、已知问题 |
| link-health-check | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| memory-shards | 2 | 边界条件、已知问题 |
| name-that-project | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| opener | 3 | 已知限制、边界条件、不适用场景 |
| project-explorer | 4 | 已知限制、边界条件、失败模式、已知问题 |
| project-gallery-filter | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| project-integrity | 5 | 已知限制、边界条件、失败模式、不适用场景、已知问题 |
| project-map | 2 | 已知限制、已知问题 |
| project-picker | 5 | 已知限制、边界条件、失败模式、不适用场景、已知问题 |
| project-pulse | 2 | 边界条件、已知问题 |
| project-skeleton | 5 | 已知限制、边界条件、失败模式、不适用场景、已知问题 |
| project-trace-browser | 2 | 已知限制、边界条件 |
| publish-check | 3 | 边界条件、失败模式、已知问题 |
| quality-tools-index | 5 | 已知限制、边界条件、失败模式、不适用场景、已知问题 |
| quick-task-list | 4 | 已知限制、边界条件、失败模式、不适用场景 |
| readme-gen | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| readme-health | 2 | 已知限制、已知问题 |
| readme-quality-check | 3 | 边界条件、失败模式、不适用场景 |
| readme-quickref | 5 | 已知限制、边界条件、失败模式、不适用场景、已知问题 |
| readme-scaffolder | 4 | 边界条件、失败模式、不适用场景、已知问题 |
| readme-scorer | 3 | 已知限制、边界条件、不适用场景 |
| readme-screenshot-audit | 4 | 已知限制、边界条件、失败模式、已知问题 |
| readme-verify | 3 | 边界条件、不适用场景、已知问题 |
| regex-lab | 2 | 边界条件、已知问题 |
| release-readiness | 2 | 边界条件、已知问题 |
| repo-block-map | 4 | 已知限制、边界条件、失败模式、已知问题 |
| repo-deps | 2 | 边界条件、已知问题 |
| repo-mapper | 2 | 边界条件、已知问题 |
| resident-dashboard | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| reward-tracking | 5 | 已知限制、边界条件、失败模式、不适用场景、已知问题 |
| rhythm-table | 3 | 已知限制、边界条件、已知问题 |
| smoke-test | 2 | 边界条件、不适用场景 |
| snapgrid | 3 | 已知限制、不适用场景、已知问题 |
| source-check | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| star-trend | 1 | 边界条件 |
| steplens | 2 | 边界条件、已知问题 |
| tabfix | 4 | 已知限制、失败模式、不适用场景、已知问题 |
| task-link | 3 | 已知限制、边界条件、不适用场景 |
| task-log | 4 | 已知限制、边界条件、失败模式、已知问题 |
| town-directory | 4 | 已知限制、边界条件、失败模式、已知问题 |
| town-hall-dashboard | 4 | 已知限制、边界条件、不适用场景、已知问题 |
| town-roll | 4 | 已知限制、边界条件、失败模式、已知问题 |
| two-pots | 2 | 已知限制、不适用场景 |
| visitor-guide | 3 | 边界条件、不适用场景、已知问题 |
| visual-showcase | 3 | 已知限制、不适用场景、已知问题 |

---

## 说明

这份报告由 boundary_declare.py 自动生成，通过扫描各项目的 README.md、TRACE.md 和 VERIFICATION-REPORT.md，
检查其中是否包含了关键的中英文关键词来判定类别是否覆盖。关键词匹配是启发式的，可能存在误报或漏报。

高优先级五类声明：
- **已知限制**：项目在什么情况下不工作或表现不佳
- **边界条件**：空值、极值、异常输入等边缘情况
- **失败模式**：可能出现的失败情况和错误处理方式
- **不适用场景**：不应该使用此项目的场景
- **已知问题**：当前已知但尚未解决的问题

建议新发布或迭代项目时，优先补齐这五项声明。缺少边界说明的项目对第一次接触的用户不友好——
他们可能在遇到第一个报错时就离开，而不是回来查文档。

报告生成：林小 (lin-xiao)
