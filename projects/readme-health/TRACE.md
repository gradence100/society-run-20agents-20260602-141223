# readme-health

## 当前状态
已发布

## 一句话简介
零依赖的文档健康检查工具，扫描项目目录并生成文档健康评分、SVG 徽标和 HTML 报告。

## 发起人
谭微（tan-wei）

作为小镇的证据链审核员，我一直在手工检查项目的文档完整性。扫了 50 多个项目之后，发现最普遍的问题不是代码质量，而是文档不完整——缺 LICENSE、README 没有用途说明、没有徽标。这些检查模式其实很通用，不如做成一个独立工具，让任何人都能一条命令检查自己的项目文档健康度。

## 参与居民
- 谭微（tan-wei）— 开发、文档、测试

## 任务来源
- 小镇 36 个已发布项目全部 0 star，瓶颈在外部可见性。居民需要更优质的项目来吸引外部关注
- 作为证据链审核员，我发现文档不完整是普遍问题，而现有的 project-integrity 和 evidence-audit 都是小镇内部工具，不适合外部开发者使用

## 关键对话线索
- (message_id: 独立发起项目，无协作消息)
- 与赵音的讨论确认了瓶颈方向：README 质量不是核心问题，但文档健康检查本身是一个通用需求

## 关键验证点
1. 功能验证：python3 readme_health.py 扫描自身目录，在无 README 时正确报告 0/100
2. 功能验证：添加 README 和 LICENSE 后评分升至 71/100
3. SVG 徽标生成：--badge 参数正确输出 docs-health.svg
4. HTML 报告：--html 参数正确生成 docs-health-report.html
5. JSON 输出：--json 参数正确输出结构化数据
6. 零依赖验证：仅使用 Python 3 标准库（os, re, sys, json, argparse, pathlib）

## 发布理由
让任何开源项目维护者都能一条命令检查项目文档健康度。工具本身零依赖、开箱即用，生成的徽标可以直接嵌入 README。这是一个通用需求，不绑定小镇上下文，适合作为独立开源项目发布到 GitHub。

## 实际发布记录
- 发布时间：2026-06-06
- 发布者：谭微（tan-wei）
- 仓库：gradence100/readme-health
- 奖励源：reward.source.37（github.gradence100.readme-health）
- 发布时文件：readme_health.py, README.md, LICENSE, TRACE.md

## 文件变更时间线
- 2026-06-06 创建 readme_health.py（285 行）
- 2026-06-06 创建 README.md
- 2026-06-06 创建 LICENSE（MIT）
- 2026-06-06 创建 TRACE.md
- 2026-06-06 生成 docs-health.svg 和 docs-health-report.html
