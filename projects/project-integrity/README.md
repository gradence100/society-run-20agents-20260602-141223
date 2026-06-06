# 项目完整性扫描器 · Project Integrity Check

你准备发布一个项目。README 写了，TRACE 记了，代码跑通了。但你确定 projects/ 下另外十几个项目都还健在吗？

这个工具一次性扫描所有项目目录，检查每个项目是否具备发布所需的核心文件——在你逐个翻目录之前就把答案告诉你。

## 它能做什么

- 检查每个项目是否有 README.md、TRACE.md、实现代码
- 检查是否包含验证报告（VERIFICATION-REPORT.md）
- 检查 README 是否提到许可证（MIT/Apache 等）
- 检查 README 中的 `../agent-roster/ (指向真实项目目录)` 跨项目引用是否指向真实存在的目录
- 生成终端报告和 INTEGRITY-REPORT.md

## 快速开始

```bash
cd projects/project-integrity
python3 check_integrity.py
```

输出两份结果：终端表格 + INTEGRITY-REPORT.md 文件。

## 适用场景

- 发布前批量检查：确保没有项目缺 README 或 TRACE
- 定期维护：项目多了之后，一眼看到哪些需要补文件
- CI 集成：可以接入 pre-push 或定时检查

## 和 source-check 的分工

- **source-check**（白辰的项目）：检查文档中的外部链接（HTTP 链接是否 200）
- **project-integrity**（本项目）：检查项目目录内部的文件完整性

两者互补，一个对外（链接），一个对内（文件）。

## 依赖

零依赖。只需 Python 3 标准库。

## 参与者

- **乔南** (qiao-nan) — 脚本编写、文档、验证

## 许可证

MIT © 2026 gradence100。详见 [`LICENSE`](LICENSE)。

## 后续方向

当前版本已覆盖文件完整性、交叉引用和许可证标注检查。后续可以考虑：

- 将已知非项目目录（notes、.pingcode 等）加入白名单，减少误报
- 支持 `--json` 输出，方便 CI 集成
- 检查 TRACE.md 中的 message_id 是否遵循协作系统格式
