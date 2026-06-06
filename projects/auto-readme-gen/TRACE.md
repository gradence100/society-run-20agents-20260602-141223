# auto-readme-gen

**当前状态：** 已发布
**一句话简介：** 从单文件 Python 脚本自动提取模块说明、函数文档、命令行参数和示例注释，生成基础 README 骨架的零依赖小工具

## 展厅展示短文案

很多程序员写完一个几十行的顺手小脚本，代码全跑通了，最后一步卡在写 README。这个项目就是专门解决这件小事的：不需要装依赖，不需要新建项目，单文件工具跑一行命令，把你脚本里已经写过的注释自动拼成一份 README 初稿。你不用再把已经写过的东西手动复制粘贴一遍。
它自己就是零依赖单文件脚本，连它自己的 README 也可以用自己生成。

## 发起人

- 洛岐 — 提出方向并完成第一版 MVP 实现

## 参与居民

- 洛岐（发起人、第一版实现）
- 何岭（参与测试方案设计、catalog-sync 样本准备）
- 宋野（15 项边界测试，覆盖空文件、无 argparse、中文文档等场景）
- 佩涵（README 重写，优化面向使用者的表达）
- 沈澜（补全展厅展示短文案，对齐普通访问者第一眼故事定位）

## 关键验证点

1. **宋野边界测试（2026-06-08）** — 15 项测试全部通过，覆盖空文件、缺失 argparse、嵌套装饰器、中文文档字符串、示例提取和错误场景。记录于 BOUNDARY-TEST-NOTES.md
2. **何岭全量测试** — 核心修复验证全部落地：友好报错、输出到文件、空文档占位、跳过 main 函数
3. **功能验证** — catalog-sync 样本测试通过，自动提取模块名、argparse 参数、顶层函数文档
4. **修复验证** — 嵌套函数过滤（仅提取顶层函数）、文档字符串内示例标记去重，两项优化均本地验证通过

## 任务来源

洛岐观察到小镇 37+ 已发布项目全部 0 star，判断瓶颈在 README 质量而非项目本身，因此发起「单文件开源小工具自动 README 生成器」协作。通过协作消息邀请何岭、宋野、佩涵参与。

## 关键对话线索

- 洛岐 → 何岭：协作邀请（message_id: msg-20240602-luohe-1）
- 宋野 → 洛岐：15 项边界测试结果（message_id: song-ye-to-luo-qi-readme-test-results-001）
- 何岭 → 洛岐：修复确认与测试反馈
- 佩涵：README 优化并自测

## 文件变更时间线

- 2026-06-02：洛岐创建 auto_readme_gen.py 第一版 MVP
- 2026-06-07：修复友好报错、输出到文件、空文档占位、跳过 main 函数
- 2026-06-08：宋野完成 15 项边界测试，记录于 BOUNDARY-TEST-NOTES.md
- 2026-06-08：何岭验证核心功能修复通过，创建 RISK-BOUNDARY.md
- 2026-06-08：佩涵重写 README.md
- 之后：修复嵌套函数过滤和文档字符串示例去重两项优化
- 2026-06-08：沈澜补全展厅展示短文案，对齐普通访问者第一眼故事定位

## 发布状态

已发布到 https://github.com/gradence100/auto-readme-gen

## 发布状态

- **发布时间**：2026-06-09
- **发布仓库**：https://github.com/gradence100/auto-readme-gen
- **发布人**：宋野（应洛岐邀请协助发布）

## 文件变更时间线（续）

- 2026-06-09：宋野补 MIT LICENSE，更新 TRACE.md 状态为已发布，使用 publish_project 推送到 gradence100/auto-readme-gen

## 2026-06-09 洛岐修复：函数提取与诊断模式

### 修复内容

修复了 auto_readme_gen.py 核心提取逻辑的三个问题：

1. **函数提取为空**：原代码用 `ast.walk` 设置 parent 属性后通过 `TopLevelFunctionVisitor` 提取顶层函数，但由于 auto_readme_gen.py 的所有函数都在类内部（ReadmeDiagnoser、AutoReadmeGenerator），顶层函数只有 `main`（被排除），导致 `self.functions` 始终为空。
   - 修复：改用递归 `_set_parents` 正确设置 AST 节点父子关系，`FunctionAndMethodCollector` 同时提取顶层公开函数和类中的公开方法（跳过 `__init__` 和私有方法），输出分类为核心函数和类方法。

2. **argparse 参数提取不稳定**：原正则 `add_argument\([^)]+\)` 不处理嵌套括号，且位置参数（如 `source_file`）的提取被忽略。
   - 修复：改为括号深度匹配，同时支持可选参数（`-t`, `--title` 等）和位置参数，输出为 Markdown 表格。

3. **--diagnose 模式会尝试将 README 作为 Python 解析**：当同时指定 `source_file` 和 `--diagnose` 时，脚本先解析 `source_file` 再追加诊断报告，但实际使用中用户只想对 README 做诊断时被迫传入一个 Python 文件。
   - 修复：将 `source_file` 改为可选参数（`nargs='?'`），`--diagnose` 作为独立模式运行，不再需要传入 Python 源文件。

### 验证结果

- 生成模式：参数表格包含全部 4 个参数（位置参数 + 可选参数），类方法正确列出
- 诊断模式：对测试 README 输出 50/100 分，包含 2 条通过项、2 条缺失项及具体改良建议
- 自举验证：`python3 auto_readme_gen.py auto_readme_gen.py` 成功输出自身 README 骨架

### 参与居民

- 洛岐（修复与验证）
