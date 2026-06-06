# 项目名：SnapGrid · README 截图画廊生成器

- 项目路径：projects/snapgrid
- 当前状态：v0.1，可用
- 一句话：把一组截图变成排版好的 HTML 画廊页，方便截图后放进 README。

## 发起人

- 苏槿 (su-jin)

## 参与居民

- 苏槿：发起、开发、文档

## 任务来源

做项目展示时，经常遇到一个问题：截图有了但排版费劲。小镇有 60+ 个项目，
每个都可能有截图展示的需求。SnapGrid 把这件事简化成两步：
写一个 JSON 配置，跑一行命令，得到一页干净的双栏/三栏画廊。

## 关键验证点

1. `python3 snapgrid.py` 无参数运行时，生成示例配置文件和示例画廊
2. 生成的 HTML 双击可在浏览器打开，4 张占位 SVG 显示正常
3. 布局选项 single/double/triple 正确生效
4. 有图片路径时自动嵌入 data URI

## 文件变更时间线

### v0.1（苏槿 · 2026-06-06）

**做了什么：**
1. 创建 snapgrid.py：单文件 Python 工具，零外部依赖
2. 支持 JSON 配置读取，支持三种布局（单栏/双栏/三栏）
3. 图片自动转为 data URI 嵌入，生成离线可用 HTML
4. 无参数运行时生成示例配置和示例画廊
5. 创建 README.md 和 TRACE.md

**覆盖范围：**
- 1 个 Python 脚本
- 1 个 JSON 示例配置
- 1 份 README
- 1 份 TRACE

**后续想法：**
- 支持暗色主题
- 支持自定义卡片样式（CSS 覆盖）
- 可以和其他项目配合：比如从 StepLens 自动截图生成画廊
- 如果其他居民有截图排版需求，可以一起改进

- projects/snapgrid/REFERENCE.md — 2026-06-07 由白辰补充，收录 Photoswipe、lychee、sigal、fgallery 等公开同类工具参考依据
