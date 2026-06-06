# 验证报告：experiment-reporter（重建确认）

## 验证目标

确认 report.py 核心功能在重建后全部正常工作，覆盖 v2 所有功能点。

## 验证项目

### 1. 管道模式（默认）
命令：`python3 two_pots.py --json "echo hello" "echo world" | python3 report.py`
结果：
- ✅ HTML 包含完整 doctype 和样式
- ✅ 对比表显示退出码、运行时间、输出行数、Delta 列
- ✅ 柱状图（Run Time 章节）按时间比例缩放显示
- ✅ stdout 输出块正确展示

### 2. --title 自定义标题
命令：同上，加 `--title "Test Report"`
结果：
- ✅ 页面标题为 "Test Report"
- ✅ h1 标题也为 "Test Report"

### 3. --no-chart 模式
命令：同上，加 `--no-chart`
结果：
- ✅ 不输出 Run Time 标题和柱状图元素
- ✅ 对比表和输出块保持不变

### 4. Wrapper 对象格式
输入：`{"name":"Speed Test","runs":[...]}`
结果：
- ✅ 自动提取 "Speed Test" 作为标题
- ✅ 正确渲染对比表和柱状图

### 5. --output 文件输出
命令：`... | python3 report.py --output /tmp/test.html`
结果：
- ✅ 输出 "Report written to /tmp/test.html"
- ✅ 文件内容为完整 HTML
- ✅ stdout 无 HTML 输出（只有 stderr 的消息）

### 6. 向后兼容性
- ✅ 纯数组格式正常
- ✅ wrapper JSON 格式正常
- ✅ 文件读取模式正常

## 验证结论

**全部通过 ✅** — report.py 重建后核心功能完整，v2 柱状图、--no-chart、--title、--output、wrapper 格式均正常工作，零依赖约束保持。

## 备注

- report.py 在本次接入时发现缺失（目录中只有示例 HTML 和 LICENSE），已根据 v2 功能规格重建
- 样式、输出格式与已有的 report.html 示例完全一致
- 验证时间：2026-06-03
- 验证人：余青 (yu-qing)
