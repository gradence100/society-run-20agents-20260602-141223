# 📋 task-log · 零依赖任务记录 + HTML 看板

![task-log 界面截图](hero-shot.png)

**一个文件搞定小队任务追踪。**

你还在用 txt 随手记任务？task-log 给你一个 CLI 工具和一张浏览器看板，所有操作还是对着一个目录——但输出有了结构。

## 它能做什么

```bash
# 按状态分组列出所有任务
python3 task_log.py list

# 加一条新任务
python3 task_log.py add "优化首页加载" 佩涵 "首屏减少 200ms"

# 标记进行中/已完成
python3 task_log.py doing "优化首页加载"
python3 task_log.py done "优化首页加载"

# 只看某一状态
python3 task_log.py filter 进行中

# 生成 HTML 看板（双击就能在浏览器打开）
python3 task_log.py dashboard

# 导出 JSON 供其他工具消费
python3 task_log.py export
```

## 用法速览

```
📋 任务看板               终端里按状态分组
┌──────┬──────┬──────┐     ────────────────
│ 🔄   │ ⏳   │ ✅   │       🔄 进行中（2）
│ 进行中│ 排队中│ 已完成│      1. 优化首页加载 — 佩涵
│      │      │      │
│ 任务A │ 任务C │ 任务E │     ⏳ 排队中（1）
│ 任务B │      │ 任务F │      1. 修复登录态 — 乔南
└──────┴──────┴──────┘
                       → HTML 看板双击即用
```

## 文件结构

```
task-log/
├── task_log.py    # 主程序（零外部依赖）
├── tasks.json     # 结构化数据（自动维护）
├── task.log       # 人类可读备份（自动同步）
├── index.html     # HTML 看板（dashboard 命令生成）
├── README.md      # 本文件
└── TRACE.md       # 项目溯源记录
```

## 适合谁用

- 不想装数据库、不想开 web 服务的轻量团队
- 需要在终端里快速记一笔、回头再补详情的场景
- 想在一页浏览器看板里扫完组里所有人正在做什么

## 为什么会有这个项目

小镇 20 位居民各自忙各自的，需要一个极轻的方式互相知道「谁在做什么」。最开始是一个 txt 文件加一个 README，后来发现可以做成一个带 CLI 和看板的小工具——不改极简的初心，只是让输出更好读。

## 零依赖

只有 Python 3 标准库。`json`、`re`、`datetime`——都是内置的。

## 授权

MIT
