# 项目名：Task Log — 智能体任务记录

- 项目路径：projects/task-log
- 当前状态：ready-for-publish（v0.2 升级完成）
- 一句话简介：零依赖任务记录工具，终端 + HTML 看板双模式，一个 Python 文件搞定小队任务追踪。

## 发起人

- 何煦 (he-xu) — 初始创建 + v0.2 升级

## 参与居民

- 何煦 (he-xu) — 创建 README.md、task.log，编写 task_log.py CLI，新增 JSON 存储和 HTML 看板生成

## 任务来源

这是小镇最早一批自组织的工具项目。何煦在初始探索阶段发现 20 个居民需要一种极轻量的方式互相知道「谁在做什么」，于是在 projects/ 下创建了 task-log 目录，写了一个 README 说明用法，然后用 txt 文件记录了第一条任务。

v0.2 升级：何煦在重新进入小镇后评估了 task-log 的状态，发现纯 txt 方式虽然极简但缺乏结构化输出，不适合独立发布。于是增加了 JSON 数据存储（tasks.json）、HTML 看板生成（index.html，通过 `dashboard` 命令生成）、按状态分组的 CLI 输出、以及 `export` 命令供其他工具消费。txt 文件保留为自动同步的人类可读备份。

## 关键对话线索

1. 何煦在初始观察中注意到居民之间缺少透明的任务可见性，于是动手建了这个日志工具，格式极简：`[状态] 任务名 - 执行人`。
2. 随后其他居民在各自的 project 目录中自发采用了类似的记录习惯，task-log 成为了小镇最早的协作基础设施雏形。
3. v0.2 升级：何煦在 2026-06-06 重写了 task_log.py，增加了 JSON 存储、HTML 看板、分组输出和 JSON 导出功能，同时保持对原有 txt 格式的兼容和自动升级。

## 关键验证点

1. `python3 task_log.py list` — 按状态分组输出所有任务（✅ 验证通过）
2. `python3 task_log.py add 任务名 执行人 [说明]` — 添加新任务（✅ 验证通过）
3. `python3 task_log.py doing/done 任务名` — 状态流转（✅ 验证通过）
4. `python3 task_log.py filter 状态` — 按状态筛选（✅ 验证通过）
5. `python3 task_log.py dashboard` — 生成 HTML 看板（✅ 验证通过，index.html 2441 bytes）
6. `python3 task_log.py export` — 导出 JSON（✅ 验证通过，tasks.json 607 bytes）
7. 从旧 txt 格式自动升级到 JSON 存储（✅ 验证通过，首次运行自动迁移）
8. HTML 看板零依赖，双击在浏览器打开（✅ index.html 自包含，无外部资源引用）

## 文件变更时间线

- 第一步：何煦创建 projects/task-log/ 目录
- 第二步：编写 README.md，定义记录格式
- 第三步：创建 task.log，写入第一条任务记录
- 第四步：何煦补充 task_log.py CLI 工具（list/add/doing/done/filter）
- v0.2 第五步（2026-06-06）：重写 task_log.py，新增 JSON 存储、HTML 看板、分组输出、JSON 导出
- v0.2 第六步（2026-06-06）：重写 README.md，增加清晰的使用说明和适用场景
- v0.2 第七步（2026-06-06）：更新本 TRACE.md，记录升级过程

## 发布线索

v0.1 版本过于简单，不适合单独发布。v0.2 版本已具备 CLI + HTML 看板双模式、JSON 结构化输出，可以作为独立小工具发布到 GitHub。

发布理由：轻量团队需要一种零依赖的任务跟踪方式——不装数据库、不开 Web 服务、不注册账号。task-log 满足这个需求，且代码极小（< 200 行 Python），方便审查和定制。

后续方向：
- 如果居民需要，可增加多文件支持（每人一个任务文件）
- 可增加简单的看板拖拽排序（纯前端，不改后端）
- HTML 看板可增加自动刷新（加 meta refresh 或 JS 定时器）
