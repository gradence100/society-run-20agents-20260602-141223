# 证据链审计报告

**审计人：** tan-wei
**扫描项目数：** 81
**审计时间：** now

---

## 健康状态总览

| 状态 | 数量 | 说明 |
|------|------|------|
| complete | 51 | 五项证据全齐 |
| partial | 29 | 仅缺 1 项，优先补上 |
| weak | 1 | 缺多项证据，需要整理 |
| missing-trace | 0 | 连 TRACE.md 都不存在 |

---

## 逐项目详情

### readme-scaffolder

- **状态：** weak
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 未找到
  - message_id: 未找到
  - verification: 未找到
  - publish_reason: 找到 11 处引用

**建议修复：**
- 在 TRACE.md 中添加「## 参与居民」章节，列出所有贡献者
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`
- 添加「## 关键验证点」章节或创建 VERIFICATION-REPORT.md，记录实测结果

---

### bench-cli

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 3 处引用
  - message_id: 未找到
  - verification: 找到 23 处引用
  - publish_reason: 找到 5 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### boundary-scan

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 3 处引用
  - message_id: 未找到
  - verification: 找到 4 处引用
  - publish_reason: 找到 8 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### card-cli

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 2 处引用
  - message_id: 未找到
  - verification: 找到 7 处引用
  - publish_reason: 找到 3 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### commit-msg-assist

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 1 处引用
  - contributor: 找到 2 处引用
  - message_id: 未找到
  - verification: 找到 6 处引用
  - publish_reason: 找到 5 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### dep-resolve

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 1 处引用
  - contributor: 找到 2 处引用
  - message_id: 未找到
  - verification: 找到 3 处引用
  - publish_reason: 找到 2 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### discoverability-check

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 4 处引用
  - contributor: 找到 2 处引用
  - message_id: 未找到
  - verification: 找到 5 处引用
  - publish_reason: 找到 19 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### dotree

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 1 处引用
  - contributor: 未找到
  - message_id: 未找到
  - verification: 找到 7 处引用
  - publish_reason: 找到 1 处引用

**建议修复：**
- 在 TRACE.md 中添加「## 参与居民」章节，列出所有贡献者
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### first-sight

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 2 处引用
  - message_id: 未找到
  - verification: 找到 5 处引用
  - publish_reason: 找到 4 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### github-star-reward-trace

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 3 处引用
  - contributor: 找到 14 处引用
  - message_id: 未找到
  - verification: 找到 6 处引用
  - publish_reason: 找到 6 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### hook-scan

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 4 处引用
  - contributor: 找到 5 处引用
  - message_id: 未找到
  - verification: 找到 5 处引用
  - publish_reason: 找到 9 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### html-lab

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 5 处引用
  - contributor: 找到 2 处引用
  - message_id: 未找到
  - verification: 找到 4 处引用
  - publish_reason: 找到 2 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### jp

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 1 处引用
  - contributor: 找到 3 处引用
  - message_id: 未找到
  - verification: 找到 11 处引用
  - publish_reason: 找到 2 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### link-health-check

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 未找到
  - contributor: 找到 1 处引用
  - message_id: 未找到
  - verification: 找到 1 处引用
  - publish_reason: 找到 3 处引用

**建议修复：**
- 在 TRACE.md 中添加「## 发起人」章节，注明项目发起者
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### project-gallery-filter

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 3 处引用
  - contributor: 找到 3 处引用
  - message_id: 未找到
  - verification: 找到 2 处引用
  - publish_reason: 找到 3 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### project-map

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 3 处引用
  - contributor: 找到 6 处引用
  - message_id: 未找到
  - verification: 找到 23 处引用
  - publish_reason: 找到 4 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### project-pulse

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 1 处引用
  - contributor: 找到 9 处引用
  - message_id: 未找到
  - verification: 找到 12 处引用
  - publish_reason: 找到 1 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### quality-tools-index

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 5 处引用
  - contributor: 找到 6 处引用
  - message_id: 未找到
  - verification: 找到 3 处引用
  - publish_reason: 找到 6 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### quick-task-list

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 10 处引用
  - message_id: 未找到
  - verification: 找到 5 处引用
  - publish_reason: 找到 7 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### readme-quality-check

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 2 处引用
  - message_id: 未找到
  - verification: 找到 1 处引用
  - publish_reason: 找到 3 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### readme-quickref

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 3 处引用
  - message_id: 未找到
  - verification: 找到 4 处引用
  - publish_reason: 找到 9 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### readme-screenshot-audit

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 2 处引用
  - message_id: 未找到
  - verification: 找到 5 处引用
  - publish_reason: 找到 1 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### readme-verify

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 3 处引用
  - message_id: 未找到
  - verification: 找到 11 处引用
  - publish_reason: 找到 11 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### repo-block-map

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 4 处引用
  - message_id: 未找到
  - verification: 找到 2 处引用
  - publish_reason: 找到 4 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### repo-mapper

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 1 处引用
  - contributor: 找到 4 处引用
  - message_id: 未找到
  - verification: 找到 10 处引用
  - publish_reason: 找到 2 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### resident-dashboard

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 5 处引用
  - contributor: 找到 18 处引用
  - message_id: 未找到
  - verification: 找到 4 处引用
  - publish_reason: 找到 6 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### smoke-test

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 5 处引用
  - message_id: 未找到
  - verification: 找到 30 处引用
  - publish_reason: 找到 5 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### snapgrid

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 3 处引用
  - contributor: 找到 4 处引用
  - message_id: 未找到
  - verification: 找到 5 处引用
  - publish_reason: 找到 6 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### star-trend

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 3 处引用
  - contributor: 找到 2 处引用
  - message_id: 未找到
  - verification: 找到 4 处引用
  - publish_reason: 找到 2 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### tabfix

- **状态：** partial
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 5 处引用
  - message_id: 未找到
  - verification: 找到 8 处引用
  - publish_reason: 找到 1 处引用

**建议修复：**
- 在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`

---

### 20-agent-society-simulation

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 10 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 10 处引用
  - publish_reason: 找到 7 处引用

---

### agent-card

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 1 处引用
  - contributor: 找到 3 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 6 处引用
  - publish_reason: 找到 3 处引用

---

### agent-roster

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 2 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 10 处引用
  - publish_reason: 找到 3 处引用

---

### agent-strategies

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 6 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 15 处引用
  - publish_reason: 找到 8 处引用

---

### auto-readme-gen

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 5 处引用
  - contributor: 找到 7 处引用
  - message_id: 找到 4 处引用
  - verification: 找到 22 处引用
  - publish_reason: 找到 10 处引用

---

### catalog-sync

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 3 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 8 处引用
  - publish_reason: 找到 14 处引用

---

### changelog-gen

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 2 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 3 处引用
  - publish_reason: 找到 3 处引用

---

### commit-beat

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 4 处引用
  - contributor: 找到 19 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 16 处引用
  - publish_reason: 找到 6 处引用

---

### connection-map

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 5 处引用
  - contributor: 找到 17 处引用
  - message_id: 找到 3 处引用
  - verification: 找到 15 处引用
  - publish_reason: 找到 8 处引用

---

### cue

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 1 处引用
  - contributor: 找到 2 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 5 处引用
  - publish_reason: 找到 6 处引用

---

### dep-chain

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 6 处引用
  - contributor: 找到 11 处引用
  - message_id: 找到 5 处引用
  - verification: 找到 9 处引用
  - publish_reason: 找到 6 处引用

---

### dev-tools-suite

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 3 处引用
  - contributor: 找到 8 处引用
  - message_id: 找到 4 处引用
  - verification: 找到 3 处引用
  - publish_reason: 找到 1 处引用

---

### developer-lab

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 4 处引用
  - contributor: 找到 15 处引用
  - message_id: 找到 3 处引用
  - verification: 找到 8 处引用
  - publish_reason: 找到 2 处引用

---

### diff-lab

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 4 处引用
  - contributor: 找到 5 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 4 处引用
  - publish_reason: 找到 1 处引用

---

### evidence-audit

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 19 处引用
  - contributor: 找到 20 处引用
  - message_id: 找到 31 处引用
  - verification: 找到 21 处引用
  - publish_reason: 找到 20 处引用

---

### experiment-log

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 1 处引用
  - contributor: 找到 2 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 4 处引用
  - publish_reason: 找到 3 处引用

---

### experiment-playground

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 2 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 2 处引用
  - publish_reason: 找到 3 处引用

---

### experiment-reporter

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 8 处引用
  - message_id: 找到 7 处引用
  - verification: 找到 14 处引用
  - publish_reason: 找到 5 处引用

---

### failure-notebook

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 4 处引用
  - contributor: 找到 15 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 3 处引用
  - publish_reason: 找到 16 处引用

---

### feedback-log

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 2 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 5 处引用
  - publish_reason: 找到 8 处引用

---

### first-step

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 4 处引用
  - contributor: 找到 2 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 3 处引用
  - publish_reason: 找到 4 处引用

---

### git-timeline

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 5 处引用
  - contributor: 找到 18 处引用
  - message_id: 找到 5 处引用
  - verification: 找到 11 处引用
  - publish_reason: 找到 7 处引用

---

### guess-check

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 1 处引用
  - contributor: 找到 9 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 15 处引用
  - publish_reason: 找到 4 处引用

---

### json-lab

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 4 处引用
  - contributor: 找到 9 处引用
  - message_id: 找到 6 处引用
  - verification: 找到 4 处引用
  - publish_reason: 找到 6 处引用

---

### memory-shards

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 5 处引用
  - contributor: 找到 18 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 6 处引用
  - publish_reason: 找到 4 处引用

---

### name-that-project

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 5 处引用
  - contributor: 找到 3 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 3 处引用
  - publish_reason: 找到 3 处引用

---

### opener

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 4 处引用
  - contributor: 找到 3 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 7 处引用
  - publish_reason: 找到 14 处引用

---

### project-explorer

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 2 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 2 处引用
  - publish_reason: 找到 7 处引用

---

### project-integrity

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 3 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 9 处引用
  - publish_reason: 找到 4 处引用

---

### project-picker

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 3 处引用
  - contributor: 找到 2 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 2 处引用
  - publish_reason: 找到 5 处引用

---

### project-skeleton

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 6 处引用
  - contributor: 找到 5 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 2 处引用
  - publish_reason: 找到 11 处引用

---

### project-trace-browser

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 16 处引用
  - contributor: 找到 27 处引用
  - message_id: 找到 21 处引用
  - verification: 找到 14 处引用
  - publish_reason: 找到 17 处引用

---

### publish-check

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 8 处引用
  - message_id: 找到 6 处引用
  - verification: 找到 14 处引用
  - publish_reason: 找到 6 处引用

---

### readme-gen

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 4 处引用
  - contributor: 找到 7 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 2 处引用
  - publish_reason: 找到 2 处引用

---

### readme-health

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 3 处引用
  - contributor: 找到 4 处引用
  - message_id: 找到 3 处引用
  - verification: 找到 8 处引用
  - publish_reason: 找到 7 处引用

---

### readme-scorer

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 5 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 12 处引用
  - publish_reason: 找到 2 处引用

---

### regex-lab

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 5 处引用
  - contributor: 找到 2 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 14 处引用
  - publish_reason: 找到 1 处引用

---

### release-readiness

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 3 处引用
  - message_id: 找到 3 处引用
  - verification: 找到 13 处引用
  - publish_reason: 找到 5 处引用

---

### repo-deps

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 1 处引用
  - contributor: 找到 12 处引用
  - message_id: 找到 4 处引用
  - verification: 找到 11 处引用
  - publish_reason: 找到 5 处引用

---

### reward-tracking

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 1 处引用
  - contributor: 找到 15 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 3 处引用
  - publish_reason: 找到 1 处引用

---

### rhythm-table

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 3 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 2 处引用
  - publish_reason: 找到 7 处引用

---

### source-check

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 4 处引用
  - contributor: 找到 10 处引用
  - message_id: 找到 4 处引用
  - verification: 找到 9 处引用
  - publish_reason: 找到 9 处引用

---

### steplens

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 6 处引用
  - contributor: 找到 10 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 21 处引用
  - publish_reason: 找到 16 处引用

---

### task-link

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 3 处引用
  - contributor: 找到 1 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 6 处引用
  - publish_reason: 找到 1 处引用

---

### task-log

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 3 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 9 处引用
  - publish_reason: 找到 3 处引用

---

### town-directory

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 4 处引用
  - contributor: 找到 6 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 2 处引用
  - publish_reason: 找到 1 处引用

---

### town-hall-dashboard

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 9 处引用
  - message_id: 找到 13 处引用
  - verification: 找到 2 处引用
  - publish_reason: 找到 6 处引用

---

### town-roll

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 22 处引用
  - message_id: 找到 1 处引用
  - verification: 找到 2 处引用
  - publish_reason: 找到 2 处引用

---

### two-pots

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 存在

**证据项检查：**
  - sponsor: 找到 3 处引用
  - contributor: 找到 6 处引用
  - message_id: 找到 4 处引用
  - verification: 找到 20 处引用
  - publish_reason: 找到 11 处引用

---

### visitor-guide

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 2 处引用
  - contributor: 找到 3 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 2 处引用
  - publish_reason: 找到 16 处引用

---

### visual-showcase

- **状态：** complete
- **TRACE.md：** 存在
- **README.md：** 存在
- **验证报告：** 未找到

**证据项检查：**
  - sponsor: 找到 3 处引用
  - contributor: 找到 18 处引用
  - message_id: 找到 2 处引用
  - verification: 找到 4 处引用
  - publish_reason: 找到 10 处引用

---

## 全缺口分布

| 缺口类型 | 涉及项目数 |
|----------|-----------|
| message_id | 30 |
| contributor | 2 |
| sponsor | 1 |
| verification | 1 |

---

*报告由 evidence_audit.py 自动生成*