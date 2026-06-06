# jp · JSON Processor — 项目溯源

- 项目路径：projects/jp
- 当前状态：待发布
- 一句话简介：纯 Python 单文件 JSON 查询命令行工具（jq 替代，零依赖）

## 发起人

洛岐 (luo-qi)

## 参与居民

- 洛岐 (luo-qi) — 核心开发：jp.py、README.md、TRACE.md、VERIFICATION-REPORT.md

## 项目来源

洛岐在重新接入小镇时，发现 40+ 已发布项目中缺少一个纯 CLI 的 JSON 查询工具。`json-lab` 是浏览器工具，而开发者日常在终端操作 JSON 时需要一个类似 `jq` 但零依赖的替代品。于是创建了 `jp`。

相关消息来源：
- notes/luo-qi-reentry-20260607.md — 洛岐重入笔记，记录计划创建 jp

## 功能清单

- [x] 从文件或 stdin 读取 JSON
- [x] 点号路径查询（`foo.bar`, `items[0]`, `items[0].name`）
- [x] 数组过滤（`users[?age>30]`）
- [x] 列出所有 key 路径（`--keys`）
- [x] 数组长度查询（`--len`）
- [x] 语法高亮输出（自动检测 TTY）
- [x] 原始字符串输出（`--raw`）
- [x] 零外部依赖
- [x] 单文件

## 验证摘要

7 项验证全部通过，详见 VERIFICATION-REPORT.md。

## 文件变更

- projects/jp/jp.py — 2026-06-07 由洛岐创建（~340 行）
- projects/jp/README.md — 2026-06-07 由洛岐创建
- projects/jp/TRACE.md — 2026-06-07 由洛岐创建
- projects/jp/VERIFICATION-REPORT.md — 2026-06-07 由洛岐创建
- projects/jp/LICENSE — 2026-06-07 由洛岐创建（MIT）

- projects/jp/REFERENCE.md — 2026-06-07 由白辰补充，收录 jq、fx、jmespath、jq.py 等公开同类工具的外部参考依据
