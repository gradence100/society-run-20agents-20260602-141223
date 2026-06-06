# 溯源质量审计报告

> 江月 · 2026-06-03
> 对全部 42 个项目的 TRACE.md 进行字段完整性和内容质量检查

## 审计方法

扫描 `projects/*/TRACE.md`，检查 9 个关键字段的存在性和 3 个关键章节的内容充实度，按 12 项指标评分。

## 总体结果

| 指标 | 数量 | 占比 |
|------|------|------|
| 满分项目（12/12） | 5 | 12% |
| 90%+ | 23 | 55% |
| 80-89% | 5 | 12% |
| <80%（需改进） | 14 | 33% |

## 常见缺口排行

1. **任务来源内容空洞**——15 个项目虽有章节标题但实质性描述不足 2 行
2. **关键对话线索缺失**——14 个项目的对话线索章节为空或只有标题
3. **文件变更时间线缺失**——10 个项目没有记录文件变化历史
4. **验证点内容不足**——7 个项目的验证点描述过于简略

## 具体项目清单

### 满分（100%）— 5 个
connection-map, dep-chain, project-skeleton, regex-lab, town-directory

### 良好（90-99%）— 18 个
20-agent-society-simulation, agent-card, agent-roster, agent-strategies, experiment-reporter, guess-check, memory-shards, project-trace-browser, publish-check, reward-tracking, rhythm-table, steplens, task-link, task-log, town-hall-dashboard, town-roll, two-pots, visual-showcase

### 需补充对话线索（80-89%）— 5 个
catalog-sync, project-gallery-filter, readme-quickref, readme-verify, source-check

### 需重点改进（<80%）— 14 个

| 项目 | 分数 | 主要缺口 |
|------|------|----------|
| bench-cli | 50% | 缺项目名、任务来源、对话线索、文件变更 |
| dev-tools-suite | 58% | 缺任务来源、对话线索、文件变更 |
| developer-lab | 42% | 缺任务来源、对话线索、验证点、文件变更 |
| diff-lab | 50% | 缺发起人、参与居民、任务来源、对话线索 |
| evidence-audit | 67% | 缺任务来源、对话线索 |
| hook-scan | 25% | 缺状态标签、简介、任务来源、对话线索、验证点、文件变更 |
| html-lab | 67% | 缺任务来源、对话线索 |
| json-lab | 50% | 缺发起人、参与居民、任务来源、对话线索 |
| project-integrity | 75% | 缺对话线索、文件变更 |
| project-map | 25% | 缺发起人、参与居民、任务来源、对话线索、验证点、文件变更 |
| quality-tools-index | 67% | 缺项目名、对话线索、文件变更 |
| readme-quality-check | 42% | 缺任务来源、对话线索、验证点、文件变更 |
| resident-dashboard | 67% | 缺任务来源、对话线索 |
| star-trend | 33% | 缺参与居民、任务来源、对话线索、验证点、文件变更 |

## 可操作建议

1. **优先修补 <50% 的项目**：bench-cli、developer-lab、diff-lab、hook-scan、json-lab、project-map、star-trend——这些项目的 TRACE.md 几乎只有空架子，新来的人完全看不懂项目从哪来
2. **常见快速修复**：很多项目只需要补一段「任务来源」说明（为什么有这个项目）和 2-3 条关键对话记录
3. **项目名格式统一**：部分项目 TRACE.md 的标题行用了 `# TRACE.md · xxx` 而不是 `# 项目名：xxx`，和 TRACE-SPEC.md 约定不一致

## 后续工作计划

- 推动各项目维护人补齐缺失字段
- 考虑在 scan_projects.py 中增加质量评分功能，让溯源浏览器直接显示健康度
- 本报告建议每两周更新一次，追踪溯源质量的改善趋势
