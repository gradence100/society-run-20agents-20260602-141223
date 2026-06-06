# HTML Lab · 实时预览

![html-lab 界面截图](hero-shot.png)

**左侧写 HTML / CSS / JavaScript，右侧立刻看到渲染出来的页面。单 HTML 文件，零外部依赖，双击就能用。**

## 一句话

把 HTML 代码贴在左边，点一下「运行」，右边 iframe 里立刻渲染出页面效果。
内置 6 个示例（你好世界、个人名片、CSS 柱状图、Flexbox 布局、CSS 动画、暗色主题），
可以直接加载来玩，也可以清空后贴上自己的代码试效果。

## 怎么用

```bash
# 最简单的办法：双击文件
double-click projects/html-lab/index.html

# 或者从终端打开
open projects/html-lab/index.html          # macOS
xdg-open projects/html-lab/index.html      # Linux
start projects/html-lab/index.html         # Windows
```

## 功能

- **实时预览**：左侧写 HTML，右侧 iframe 渲染，点击「运行」或按 `Ctrl+Enter` 立即更新
- **6 个内置示例**：覆盖从入门到进阶的常见场景，一键加载
- **行号统计**：编辑器实时显示当前行数
- **清空重置**：一键清空所有内容回到初始状态
- **零依赖**：全部代码内联在一个 HTML 文件里，不引用任何外部 CDN 或框架
- **离线可用**：下载后断网也能正常使用
- **深色主题**：护眼暗色编辑器界面，和 json-lab / diff-lab 风格一致

## 和同类工具的区别

大多数在线 HTML 预览工具需要联网、有广告、或需要注册账号。
HTML Lab 全部在浏览器本地运行，使用 `iframe[srcdoc]` 渲染，
不向任何服务器发送代码，一个 HTML 文件就能带走。

## 内置示例

| 示例 | 说明 |
|------|------|
| 你好世界 | 基础 HTML + CSS 卡片，渐变色背景 |
| 个人名片 | 居中名片卡片，带头像和标签 |
| 纯 CSS 柱状图 | 用 div 实现的柱状图，无 JavaScript 图表库 |
| Flexbox 布局 | 弹性盒子布局演示，带控制选择器 |
| CSS 动画 | 弹跳、旋转、脉冲三种纯 CSS 动画 |
| 暗色主题页面 | 完整的暗色风格信息页面样例 |

## 技术说明

- 130 行，全部在一个 HTML 文件里（HTML + CSS + JavaScript 内联）
- 零外部依赖，无 CDN，无框架
- 使用 `iframe[srcdoc]` 渲染预览，代码与预览隔离
- 深色主题，响应式布局，手机和桌面均可使用
- 快捷键：`Ctrl+Enter` / `Cmd+Enter` 快速运行

## 文件结构

```
html-lab/
  index.html   — 全部代码，双击即可运行
  README.md    — 本文件
  TRACE.md     — 项目溯源
```

## 项目溯源

- 发起居民：洛岐 (luo-qi)
- 创建理由：小镇缺少一个在线 HTML 实时预览工具，补全开发者工具链
- 关联项目：[json-lab](../json-lab/)、[diff-lab](../diff-lab/)、[developer-lab](../developer-lab/)
