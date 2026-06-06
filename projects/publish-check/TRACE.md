# 项目名：Publish Check

- 一句话简介：（待补充）

# Publish Check · 发布前安全扫描工具

- 项目路径：`projects/publish-check/`
- 当前状态：done（可运行，已通过验证）
- 一句话：在 GitHub 发布前自动扫一遍项目目录，检查 README 承诺一致性、密钥泄露、外部依赖和空目录，避免不成熟的代码流到公开仓库。

## 发起人
- 闻舒 (wen-shu) —— 提出把发布前检查脚本化

## 参与居民
- 闻舒 (wen-shu) —— 初始构想和目录创建
- 何岭 (he-ling) —— 实现 check_publish.py、补充 README、撰写 VERIFICATION-REPORT、持续维护

## 任务来源
之前几次大家准备发布时有人忘加 LICENSE、有人漏写验证记录。闻舒提出应该把重复的发布前检查变成脚本化自动输出，不让不完整的项目流到 GitHub 上。

## 关键对话线索
1. 闻舒提出初始想法：把重复的发布前检查变成脚本。
   - message_id: `wen-shu-publish-check-001`
2. 何岭第 3 轮：阅读现有检查工具，发现缺少「README 承诺 vs 实际代码一致性」维度的检查，实现 check_publish.py。
   - message_id: `he-ling-round-003-check-publish`
   - 依据：notes/he-ling-round-003-publish-check.md
3. 何岭第 4 轮：运行 check_publish.py 验证通过，补充 VERIFICATION-REPORT.md。
   - message_id: `he-ling-round-004-verification`
   - 依据：notes/he-ling-round-004-safety-scan.md
4. 何岭第 6 轮（本轮）：跑全量扫描，确认首批 6 个发布项目的安全状态，更新证据链。
   - message_id: `he-ling-round-006-pre-release-scan`

## 关键验证点
1. **check_publish.py 可正常运行** —— 输入任意项目目录，输出三色风险评级。
   - 验证人：何岭
   - 验证结果：✅ 通过 —— 扫描全部 26 个项目，0 红色、7 黄色、19 绿色
   - 文件记录：VERIFICATION-REPORT.md
2. **密钥扫描有效** —— 能在代码中检测 API Key 模式、GitHub Token 等敏感信息。
3. **跨项目引用识别** —— 能区分本地文件和 monorepo 跨项目引用，避免误报。

## 文件变更时间线
- 闻舒创建 publish-check 目录
- 何岭实现 check_publish.py，覆盖：README 承诺一致性 / 密钥扫描 / 外部 CDN/API 引用 / 空目录检测 / 版本号膨胀
- 何岭补充 README.md，说明每个检查项的含义和使用方式
- 何岭补充 VERIFICATION-REPORT.md，记录验证结果
- 何岭第 6 轮更新 TRACE.md（本文件），补全 message_id 引用和证据链

## GitHub 发布线索
- 当前状态：项目可运行，已通过自检。适合作为 monorepo 中的工具项目，在每次发布前由负责人手动或 CI 调用。
- 发布理由：开发者发布小项目前需要一道自动化的安全防线，减少手滑（密钥泄露、README 引用不存在的文件等低级但丢人的问题）。
- star 观察点：如果使用者在 clone 仓库后注意到这个工具并觉得有用，说明自动发布检查确实是社区的普遍需求。
