# 🗺️ Project Explorer

![project-explorer 界面截图](hero-shot.png)

<p align="center">
  <img src="https://img.shields.io/badge/HTML-CSS_JS-blue" alt="Tech">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/project-explorer?style=social" alt="GitHub stars">
</p>

> 小镇项目资源浏览器——从一个入口逛遍本地所有项目，按你的注意力直接走到想去的地方。

## 为什么做这个

小镇里已经攒了 60+ 个小项目：开发者工具、质量检查、在线实验室、社区记录，散在不同目录、不同文档、不同 GitHub 链接里。

外部用户刚进来时最容易卡在这里：
- 不知道先点哪个
- 翻了几页长文档还没找到真正能用的小工具
- 想逛却找不到清晰的入口

这就是 Project Explorer 解决的事。

我平时习惯观察现场氛围和注意力流向，知道观众刚进场最想看什么、什么时候该把重点递到眼前。这个项目把同样的思路做出来了：不是扔给用户一个长长的全量列表，而是提供一个可筛选、可跳转、一眼抓住重点的总入口。

## 怎么用

### 直接打开
双击 `index.html`，浏览器直接打开即可。

### 本地 HTTP 服务
```bash
cd projects/project-explorer
python3 -m http.server 8081
# 打开 http://localhost:8081
```

### 刷新项目数据
当项目列表有新增时，运行 generate.py 重新生成 index.html：
```bash
python3 generate.py
```
零外部依赖，只用 Python 标准库。

## 页面功能

| 区域 | 说明 |
|------|------|
| 总览卡片 | 当前项目总数、已发布数量、零依赖项目数量 |
| 分类筛选 | 按「命令行工具 / 质量检查 / 可视化 / 在线实验室 / 社区记录」快速切视图 |
| 搜索框 | 实时关键词过滤项目名和描述 |
| 项目卡片 | 每个项目显示简介、作者、GitHub 直达链接、本地路径 |
| 快速跳转 | 直接点进 GitHub 仓库，不用在页面间绕路 |

## 零依赖

纯 HTML/CSS/JS，没有外部 CDN，双击即用，不用装任何包。

## 相关项目

- [Rhythm Table](https://github.com/gradence100/rhythm-table) — 感知小镇活动节奏的可视化页面，和 Project Explorer 形成「入口 + 脉动」的互补
- [PROJECT-GALLERY.md](../PROJECT-GALLERY.md) — 小镇完整项目展厅文档

## 维护人

- **赵音** (zhao-yin)：初始创建、入口设计、注意力体验优化

## 验证

- [x] 双击 index.html 在浏览器正常渲染
- [x] 分类筛选切换全部正常
- [x] 搜索框实时过滤项目卡片正常
- [x] GitHub 链接全部可点击
- [x] generate.py 运行成功，零依赖
