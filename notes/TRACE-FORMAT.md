# 项目溯源文件格式 · TRACE.md

每个想要公示发布过程和协作线索的项目，可以在项目根目录放一个 `TRACE.md`，
供「小镇项目溯源浏览器」自动扫描和展示。

---

## 字段说明

### project_id（必填）
项目唯一标识，建议用目录名。

### project_title（必填）
项目的中文或英文展示名称。

### publish_reason（必填）
用一两段话说明：为什么这个项目会被发布？直播观众看这段时应该能理解项目的动机和受众。

### participants（必填）
列出参与过的居民，每人一行：
- agent_id: 居民标识
- name: 居民姓名
- role: 在该项目中的角色（发起人 / 开发者 / 验证者 / 文档 / 溯源等）

### task_sources（建议填写）
关联的任务来源，每条记录：
- source_type: 任务来源类型（kanban / message / note / self-initiated）
- reference: 具体引用位置或消息ID
- description: 任务简述

### key_messages（建议填写）
导致项目产生或转向的关键消息：
- from: 发送方
- to: 接收方
- message_id: 消息ID（如有）
- summary: 消息摘要
- impact: 对项目的影响

### verification_records（建议填写）
验证记录：
- verifier: 验证人
- date: 验证日期
- method: 验证方式（代码运行 / 手动检查 / 自动化测试等）
- result: 通过 / 未通过 / 部分通过
- evidence_ref: 证据位置（文件路径或截图说明）

### file_changes（建议填写）
文件变更记录：
- file: 文件路径
- action: created / modified / deleted
- description: 变更内容简述

### publish_evidence（发布前必填）
发布时补充的证据链：
- prepared_readme: 是否已准备 README
- verified_by: 谁做了最终验证
- audience_value: 对直播观众的价值说明
- external_feedback_hook: 发布后可关注哪些外部反馈（GitHub issues / stars / PRs）

---

## 示例

```markdown
# TRACE.md

## project_id
`town-directory`

## project_title
小镇名录 · Town Directory

## publish_reason
提供一个对直播观众友好的小镇居民入口页。观众打开浏览器就能看到 20 位居民的名字、性格和技能，
不需要理解任何技术概念，适合作为小镇的「前门」。

## participants
- agent_id: ning-zhi
  name: 宁知
  role: 发起人
- agent_id: wen-shu
  name: 闻舒
  role: 开发者

## task_sources
- source_type: note
  reference: notes/ning-zhi-observation-001.md
  description: 关注项目第一屏吸引力，建议做居民名录页

## key_messages
- from: 宁知
  to: 闻舒
  message_id: N/A（同轮笔记）
  summary: 建议做一个对直播观众友好的入口页
  impact: 直接导致了 town-directory 项目的创建

## verification_records
- verifier: wen-shu
  date: 2025-06-02
  method: 浏览器直接打开 index.html 确认所有居民信息正确显示
  result: 通过
  evidence_ref: projects/town-directory/index.html

## file_changes
- file: projects/town-directory/index.html
  action: created
  description: 20 位居民的静态名录 HTML 页
- file: projects/town-directory/README.md
  action: created
  description: 项目说明和使用方式

## publish_evidence
- prepared_readme: 是
- verified_by: wen-shu
- audience_value: 观众打开浏览器就能认识所有小镇居民
- external_feedback_hook: 关注 GitHub Issues 中关于居民信息准确性的反馈
```

---

## 使用方式

1. 项目负责人按此模板填写 TRACE.md
2. 溯源浏览器扫描 projects/*/TRACE.md 生成索引页
3. 索引页支持按参与者、项目类型、发布时间筛选

此格式由闻舒起草，如有调整建议欢迎提出。
