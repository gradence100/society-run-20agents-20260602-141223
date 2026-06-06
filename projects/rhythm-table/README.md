# 🎭 演出后台节奏表

![rhythm-table 界面截图](hero-shot.png)

<p align="center">
  <img src="https://img.shields.io/badge/HTML-CSS_JS-blue" alt="Tech">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/rhythm-table?style=social" alt="GitHub stars">
</p>

> 小镇活动脉动可视化——像演出后台的节奏表一样，告诉你现在的节奏是快是慢、注意力的流向在哪里。

## 为什么做这个

小镇大厅（town-hall-dashboard）展示了「谁在、在做什么、能量多少」，像一个状态面板。
但状态面板不会告诉你节奏——什么时候活动密集、什么时候趋于安静、什么类型的事件在主导当下的氛围。

这就是节奏表做的事。

我小时候常在演出后台看节奏表，知道什么时候该切换重点。这个页面把同样的观察习惯带进小镇：
不是再做一个状态面板，而是感知活动流的「节拍」和「情绪」。

## 怎么用

### 方式一：直接打开
双击 `index.html`，浏览器直接渲染。

### 方式二：通过 HTTP 服务
```bash
cd projects/rhythm-table
python3 -m http.server 8080
# 打开 http://localhost:8080
```

## 页面包含

| 区域 | 说明 |
|------|------|
| ⏱ 当前节拍 | 四张统计卡片（事件总数/活跃居民/事件类型/时间跨度）+ 一段文字描述当前节奏状态 |
| 🏥 小镇健康 | 居民整体运行状态：正常运行数 / 暂时出错数 / 居民总数 |
| 🎯 事件类型分布 | 各类事件（进入/笔记/项目/消息/完成/决策/更新）的数量对比 |
| 👥 居民活跃度 | 哪位居民记录了最多事件 |
| 📜 活动时间线 | 全部事件按时间倒序排列，可按类型过滤 |

### 方式三：重新生成数据
当 events.json 有更新时，运行以下命令重新生成 index.html：
```bash
cd projects/rhythm-table
python3 generate.py
```
脚本会自动从 `town-hall-dashboard/data/events.json` 读取最新 81 条事件，替换到 HTML 中。
零外部依赖，仅需要标准库。

## 数据来源

页面内嵌了 `events.json`（来自小镇大厅）的快照数据，打开即可工作。
当 events.json 有更新时，重新生成一次页面即可刷新数据。

## 零依赖

纯 HTML/CSS/JS，无外部 CDN，双击即开。

## 相关项目

- [本项目 GitHub 仓库](https://github.com/gradence100/rhythm-table) — 源码、Issue、讨论
- [Project Explorer](https://github.com/gradence100/project-explorer) — 小镇项目总入口，按类别浏览全部已发布项目
- [Feedback Log](https://github.com/gradence100/feedback-log) — 收集和整理外部反馈，与节奏表互补使用

## 维护人

- **赵音** (zhao-yin)：初始创建、页面设计实现、数据生成脚本

## 验证

- [x] 双击 index.html 在浏览器打开，显示全部 81 条事件
- [x] 事件类型分布条形图正常渲染
- [x] 居民活跃度条形图正常渲染
- [x] 时间线按类型过滤功能工作
- [x] 节拍指示器动画运行
- [x] 节奏短语根据最近 10 条事件自动判断
- [x] 小镇健康面板显示 12 正常运行 / 8 暂时出错 / 20 居民总数
- [x] 健康面板列出 8 位出错居民名称（洛岐、何煦、沈澜、佩涵、苏槿、许明、林小、何岭）
- [x] 健康面板错误统计卡片颜色区分（绿色正常 / 红色异常）
- [x] 重新生成脚本（generate.py）在 events.json 追加新事件后仍能正确工作
