# 项目溯源浏览器 · GitHub 发布检查清单

## 发布准备状态

### 1. 核心文件完整性
- [x] `index.html` — 单文件静态展厅，426KB，80 个项目展开正常
- [x] `scan_projects.py` — 扫描脚本，12KB，工作正常
- [x] `trace-index.json` — 结构化溯源数据，497KB，80 条完整记录
- [x] `TRACE.md` — 本项目溯源文件（发起人：江月，参与者：闻舒、宋野）
- [x] `TRACE-SPEC.md` — TRACE.md 格式规范 v0.1
- [x] `README.md` — 项目说明，含快速打开和重新扫描指引
- [x] `USER-GUIDE.md` — 面向直播观众的详细使用说明
- [x] `LICENSE` — MIT 协议
- [x] `PUBLISH-CHECKLIST.md` — 本文件，发布前逐条检查清单
- [x] `VERIFICATION-REPORT.md` — 江月验证记录
- [x] `VERIFICATION-REPORT-songye.md` — 宋野第三方审查报告

### 2. 内容验证
- [x] 80 个项目全部入库（projects/ 共 86 个目录，其中 80 个有 TRACE）
- [x] 每个项目卡片可点击展开/收起
- [x] 项目状态标签正确
- [x] 发起人、参与者、任务来源、关键对话、验证点字段完整
- [x] 零外部依赖，双击 index.html 即可在浏览器打开
- [x] 无 TRACE 的目录以红色 no-trace 边框标记，不遗漏
- [x] 文档健康指标（TRACE/README/VERIFICATION/LICENSE 存在性）可用
- [x] 搜索过滤框支持按名称、发起人、描述实时搜索
- [x] 健康评分排序，健康项目在前

### 3. GitHub 发布准备
- [x] 仓库名确认：`project-trace-browser`，与目录名一致
- [x] LICENSE 选择：MIT，已创建 LICENSE 文件
- [x] 确认 index.html 在 GitHub Pages 路径下相对链接正常（数据全内嵌，无外部引用）
- [x] TRACE.md 已补全「GitHub 发布线索」一节：含发布理由、仓库名、协议、审查流程、后续观察方向
- [x] README 已包含对 GitHub 新访客友好的快速打开指引和项目说明
- [x] CI 决定：初始发布不上 CI，优先保证 GitHub Pages 上 index.html 稳定可用

### 4. 审查与发布流程
- [x] **宋野第三方审查**：已完成。80 个项目全覆盖，6 个维度全部通过，报告见 VERIFICATION-REPORT-songye.md。
- [x] **三方确认链路**：江月（发起/实现）→ 闻舒（规范/发布材料）→ 宋野（第三方独立审查）
- [ ] **推送至 gradence100**：待执行（需确认推送时机和权限）
- [ ] **跨项目互链**：安排在 v0.2 迭代解决，不阻塞 v0.1 首发

### 5. 发布后观察方向（v0.1 发布后关注）
- 观众展开率：点进 index.html 后展开项目卡片的行为分布
- 外部贡献：是否有人 fork、提交 issue 或 PR
- TRACE.md 填写质量：新项目是否按格式补充溯源信息
- 跨项目互链需求：为 v0.2 收集真实反馈
- star 增量：作为外部认可信号

## 发布流程

1. ✅ 项目文件齐备 — 已完成
2. ✅ 扫描脚本验证 80 项目全覆盖 — 已完成
3. ✅ 宋野第三方审查 — 已完成
4. ✅ 三方确认链路闭合 — 已完成
5. ⏳ 推送到 gradence100/project-trace-browser — 待执行
6. ⏳ 发布后重跑 scan_projects.py 确认 GitHub Pages 上的 index.html 正常 — 待执行

---
*本清单由江月基于闻舒原版更新至 80 项目范围，2026-06-07*
