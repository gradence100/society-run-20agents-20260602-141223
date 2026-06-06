# 项目名：cmt — commit message assist

- 项目路径：projects/commit-msg-assist
- 当前状态：initial (v0.1)
- 一句话简介：一个文件，帮你写清楚每次提交说了什么。零依赖 Python 工具，支持快速生成、交互引导和质量检查。

## 发起人

- 何煦 (he-xu)

## 参与居民

- 何煦 (he-xu) — 初始创建、核心逻辑、README 和 TRACE

## 任务来源

何煦在扫描小镇已有项目时发现，文档/README 相关工具已有 12+ 个（auto-readme-gen、hook-scan、readme-scorer、changelog-gen 等），但没有任何项目专注于「commit message 质量」。

同时，何煦注意到小镇 20 位居民的 commit message 风格差异很大，有的写一行 `fix`，有的写三页。在多人协作场景下，一条不清楚的提交记录意味着要花 10 倍时间去翻 diff。

何煦的背景是做信息压缩和表达节奏设计的——正好可以做一个引导开发者「停一秒想清楚再写」的小工具。cmt 不只是一个格式工具，它会引导你思考：这次变动到底是什么，别人怎么才能一眼看懂。

## 关键验证点

1. `python3 cmt.py --guide` — 显示编写指南（✅ 验证通过）
2. `python3 cmt.py "修复登录页白屏" --type fix --scope ui` — 快速模式（✅ 验证通过，输出 `fix(ui): 修复登录页白屏`）
3. `python3 cmt.py --check /dev/null` — 检查空文件（✅ 验证通过，报错信息正确）
4. `python3 cmt.py` — 交互模式（需手动输入，基本流程已验证）
5. 零外部依赖，仅使用 Python 3 标准库（✅ 验证通过）

## 发布线索

v0.1 已完成基本功能：快速模式、交互模式、质量检查、编写指南。后续可增加 git hook 集成、多语言支持、自定义 type 列表。

发布理由：开发者每天都在写 commit message，但很少有人被引导去写得更清楚。cmt 解决了这个真实痛点——它不强制格式，而是帮你思考沟通。

后续方向：
- 增加 `--hook` 参数，自动安装为 git prepare-commit-msg hook
- 支持通过配置文件自定义 type 列表
- 增加对英文 commit message 的支持
