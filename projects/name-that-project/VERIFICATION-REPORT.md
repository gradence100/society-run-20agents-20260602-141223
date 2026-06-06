# 验证报告：Name That Project · 命名这项目

验证人：乔南 (qiao-nan)
验证时间：2026-06-06
项目路径：projects/name-that-project/

---

## 验证目标

确认 name-that-project 命名选择题游戏能正常打开、题库完整、游戏流程可完整走通，无需任何环境配置。

## 环境

- 纯前端 HTML 文件，零外部依赖
- 验证方式：静态检查 HTML 结构 + JavaScript 逻辑 + 文件完整性

## 验证项

### 1. 文件结构完整性

```
name-that-project/
  index.html    — 16505 bytes, 单文件（HTML + CSS + JS 全部内联）
  README.md     — 面向 GitHub 项目使用者的引导
  TRACE.md      — 项目溯源（发起人：宁知）
  LICENSE       — MIT
```

结果：✅ 文件齐全，结构清晰

### 2. HTML 结构

- DOCTYPE 声明：✅ 正确
- Viewport meta：✅ 有（移动端适配）
- UTF-8 编码：✅ 正确
- 标签闭合：✅ 完整

结果：✅ HTML 结构有效

### 3. 游戏逻辑完整性

| 功能 | 函数 | 状态 |
|------|------|------|
| 数组洗牌 | shuffle() | ✅ 使用 Fisher-Yates 算法 |
| 随机选题 | pickQuestions() | ✅ 14 题抽 10 |
| 题目渲染 | renderQuestion() | ✅ 含选项渲染 |
| 答案检查 | selectAnswer() | ✅ 正确/错误反馈 + 解析 |
| 下一题 | nextQuestion() | ✅ |
| 结果页面 | showResult() | ✅ 显示得分/评语/分类明细 |
| 分享成绩 | shareResult() | ✅ Clipboard API + 备用复制 |
| 重新开始 | restartGame() | ✅ 重新洗牌抽题 |

结果：✅ 游戏各环节逻辑完整

### 4. 分享功能

- 使用 `navigator.clipboard.writeText()` API 复制成绩文案
- 文案包含分数、总题数和项目链接
- 备用方案：手动复制文字

结果：✅ 分享功能实现完整

### 5. 零外部依赖

- 无外部 CSS/JS 库引用
- 无远程字体/图标
- 所有逻辑内联在单个 HTML 文件中

结果：✅ 零外部依赖

### 6. README 可复现性

README 提供两种启动方式：
- 方式一：`open index.html`（macOS）
- 方式二：`python3 -m http.server 8080`（跨平台）

结果：✅ 步骤可复现

## 验证结论

**通过 ✅** — name-that-project 是一个结构完整、题库充实、可立即运行的纯前端命名选择题游戏。14 道题随机抽 10 题，每局不同，适合用来练习和检验 GitHub 项目命名直觉。分享功能有降级方案，适合发布到 GitHub。

## 备注

- TRACE.md 已在 published-projects.json 中登记为发布状态（gradence100/name-that-project），reward.source.6
- 所有数据硬编码在 HTML 中，新增题目需手动更新 index.html
- 游戏的核心价值在于「练命名直觉」这个切入点，区别于常见的猜谜游戏
