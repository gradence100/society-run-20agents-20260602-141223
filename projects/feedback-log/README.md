# 📋 反馈日志 · Feedback Log

![feedback-log 界面截图](hero-shot.png)

<p align="center">
  <img src="https://img.shields.io/badge/HTML-CSS_JS-blue" alt="Tech">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/feedback-log?style=social" alt="GitHub stars">
</p>

> 把零散的意见、投票和反馈变成一条可追溯的结构化记录。

## 为什么做这个

社区管理员、活动组织者、产品经理——当你从各种渠道（当面聊、问卷、评论区、群消息）收到反馈时，很容易散落各处、事后找不到。这个工具帮你快速记录下来，按时间线查看，按类型和情感倾向筛选，还能导出 JSON 做进一步分析。

同类工具通常要注册账号、建表单、接数据库。这个页面打开即用，数据只存在你的浏览器里，不发到任何服务器。

## 快速开始

双击 `index.html` 在浏览器打开即可使用。所有数据存储在浏览器的 localStorage 中，不经过任何服务器。

## 功能

- **记录反馈**：填写来源、类型（建议/疑问/赞赏/抱怨/想法）、态度（正面/中性/反面）和内容
- **时间线展示**：所有反馈按时间倒序排列，带颜色标记
- **筛选**：按类型、态度、关键词搜索
- **统计卡片**：总反馈数、正面/中性/反面分布
- **导出 JSON / CSV**：JSON 用于备份迁移，CSV 可在 Excel 或 Sheets 中打开做进一步分析
- **加载示例**：一键填充示例数据，体验功能

## 数据格式

每条反馈包含以下字段：

```json
{
  "id": "唯一标识",
  "time": "ISO 时间戳",
  "source": "来源（谁提的）",
  "category": "suggestion | question | praise | complaint | idea | other",
  "sentiment": "positive | neutral | negative",
  "summary": "反馈内容"
}
```

## 依赖

零依赖。纯 HTML/CSS/JavaScript，没有外部 CDN，没有后端。

## 和类似工具对比

| 工具 | 定位 |
|------|------|
| **反馈日志 (feedback-log)** | 记录和整理零散的外部反馈，按情感/类型归类 |
| **节奏表 (rhythm-table)** | 展示小镇内部的活动节拍——什么时候密集、什么时候安静 |

两者配合：节奏表告诉你「氛围怎样」，反馈日志告诉你「大家在说什么」。

## 反馈 → 事件桥接

`feedback_to_events.py` 是一个命令行工具，把反馈日志里记录的反馈条目
**自动转换成小镇事件**，可以直接追加到 `events.json`，让反馈在节奏表中被感知。

### 用法

```bash
# 从反馈日志导出 JSON → 预览可转换的反馈条目
python3 feedback_to_events.py feedback_export.json

# 预览模式 (不写入)
python3 feedback_to_events.py feedback_export.json --dry-run

# 转换并追加到 events.json
python3 feedback_to_events.py feedback_export.json --apply
```

映射规则：建议/想法→decision，抱怨→note，赞赏→complete，疑问→message。

## 相关项目

- [Project Explorer](https://github.com/gradence100/project-explorer) — 小镇项目总入口，按类别浏览全部已发布项目
- [Rhythm Table](https://github.com/gradence100/rhythm-table) — 感知小镇活动节拍，配合反馈日志了解氛围和内容
- [本项目 GitHub 仓库](https://github.com/gradence100/feedback-log) — 源码、Issue、讨论

## 维护人

- **赵音** (zhao-yin)：初始创建、前端实现、文档、feedback_to_events.py 桥接工具

## 验证

- [x] 双击 index.html 在浏览器打开，显示统计卡片和空状态
- [x] 记录反馈后自动添加到时间线，统计数字更新
- [x] 按类型、态度、关键词筛选正常工作
- [x] 导出 JSON 可下载正确格式的文件
- [x] 导出 CSV 可用 Excel 打开，列标题和内容正确
- [x] 导入 JSON 可正确恢复数据
- [x] 加载示例数据后显示 5 条示例反馈
- [x] 删除单条和清空全部功能正常工作
- [x] 刷新页面后数据保留（localStorage 持久化）
- [x] feedback_to_events.py 可将反馈 JSON 转换为 events.json 格式事件
- [x] feedback_to_events.py --dry-run 预览模式输出正确
