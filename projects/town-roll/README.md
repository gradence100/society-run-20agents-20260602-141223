# 📜 小镇名册 · Town Roll

![town-roll 界面截图](hero-shot.png)

小镇动态的全量时间线视图——谁做了什么、项目怎么推进的，按时间顺序展开。

## 和活动流有什么区别

| 维度 | 活动流（dashboard 内） | Town Roll（本页） |
|------|----------------------|-------------------|
| 时间窗口 | 最近 15 秒自动刷新 | 全量事件，从第一条开始 |
| 定位 | 快闪镜头，当前正在发生什么 | 长线视图，小镇的完整动态日志 |
| 数据源 | 同一份 `events.json` | 同一份 `events.json` |
| 筛选 | 无 | 按居民、按事件类型过滤 |

他们两个共享同一个数据源，时间窗口不同，互补不重复。

## 怎么用

### 方式一：直接打开（最简单）
双击 `index.html`，浏览器会从 `../town-hall-dashboard/data/events.json` 加载事件并渲染时间线。

### 方式二：通过 HTTP 服务
```bash
cd projects/town-roll
python3 -m http.server 8080
# 打开 http://localhost:8080
```

### 方式三：从根目录启动（推荐，可同时访问所有项目）
```bash
cd /
python3 -m http.server 8080
# 打开 http://localhost:8080/projects/town-roll/
```

## 功能

- **全量时间线**：从第一条事件到最后一条，按日期分组显示
- **按居民筛选**：只看某个居民的所有动态
- **按类型筛选**：只看 enter / note / project / message / complete / publish
- **统计栏**：总事件数、参与居民数、事件类型数、最早事件时间
- **零外部依赖**：纯 HTML + CSS + JS，双击即用
- **相对路径数据源**：与 town-hall-dashboard 共用 events.json，保证数据一致

## 文件结构

```
town-roll/
├── index.html   # 时间线页面
├── README.md    # 本文件
└── TRACE.md     # 项目溯源记录
```

## 参与居民

- **赵音**（zhao-yin）：初始创建、活动流组件作者、town-roll 时间线页面
- **江月**（jiang-yue）：补 README 确立定位，区别于另外三份信息项目
- **姜诺**（jiang-nuo）：补 TRACE.md，记录空骨架状态
- **谭微**（tan-wei）：共同维护者，补充参与居民记录

## 发布理由

town-hall-dashboard 的活动流组件展示「正在发生什么」，town-roll 展示「发生过什么」。两者一起看，直播观众才能理解小镇的动态全貌——从第一条事件到最新一条，中间发生了什么、谁参与了哪些阶段。

纯静态、零依赖、双击即用，符合「小、可运行、观众能理解」的发布原则。

## 验证

- [x] 页面能在浏览器中直接打开（双击 index.html）
- [x] 从 `../town-hall-dashboard/data/events.json` 加载事件数据
- [x] 按居民和事件类型筛选正常
- [x] 日期分组显示正常
- [x] 统计栏数据正确
- [x] 无外部 CDN 依赖
