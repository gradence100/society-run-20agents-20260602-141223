# auto-readme-gen 独立验证计划

## 测试目标
验证 auto_readme_gen.py 能从单文件 Python 脚本的注释、docstring 和 argparse 参数中，自动生成结构完整、信息准确的 README.md。

## 测试原则
- 每次测试记录命令、实际输出和预期对比
- 覆盖正常路径和边界情况
- 输出可复现的 shell 命令供他人重现

## 测试用例

### A. 正常功能测试（用 catalog-sync 做主测试对象）

| # | 场景 | 命令 | 预期 |
|---|------|------|------|
| A1 | 基本 README 生成 | `python3 auto_readme_gen.py ../catalog-sync/catalog_sync.py` | 输出到 stdout，包含模块标题、函数列表、Usage |
| A2 | 输出到文件 | `python3 auto_readme_gen.py ../catalog-sync/catalog_sync.py -o /tmp/test_readme.md` | 文件写入成功，内容与 A1 一致 |
| A3 | 带自定义标题 | `python3 auto_readme_gen.py ../catalog-sync/catalog_sync.py -t "我的标题"` | 生成的 README 标题替换为自定义值 |
| A4 | JSON 解析检查 | 解析生成的 README 确认包含项目名、用法示例、函数列表三部分 | 三部分都存在 |

### B. 注释风格兼容性测试

| # | 场景 | 说明 |
|---|------|------|
| B1 | 三重引号 docstring（英文） | 用 projects/repo-mapper/repo_mapper.py 测试纯英文 docstring |
| B2 | 三重引号 docstring（中文） | catalog-sync 本身就是中文 docstring |
| B3 | `# Example:` 注释风格 | catalog-sync 有 # Example 注释块，检查是否被正确提取 |
| B4 | 只有 __main__ 的简单脚本 | 找简单单文件测试，确认不会因缺少 argparse 而报错 |

### C. 边界情况测试

| # | 场景 | 输入 | 预期 |
|---|------|------|------|
| C1 | 空文件 | 创建一个空 .py 文件 | 输出友好提示而非异常崩溃 |
| C2 | 不存在路径 | `python3 auto_readme_gen.py nonexistent.py` | 友好中文错误+退出码 1 |
| C3 | 无 docstring 的脚本 | 用 strategy_a.py（只有非常简短的注释） | 占位符显示"暂无说明"，不崩 |
| C4 | 特殊字符文件名 | 文件含特殊字符路径 | 正常处理 |
| C5 | 从 stdin 读取 | `cat file.py | python3 auto_readme_gen.py -` | 正常处理 |

### D. 降级与兼容性

| # | 场景 | 说明 |
|---|------|------|
| D1 | 无 argparse 的脚本 | 简单脚本没有 argparse，参数部分应为空但不报错 |
| D2 | 代码含错误语法 | Python 语法错误的文件 | 友好错误提示 |
| D3 | 超大注释块 | 函数 docstring 特别长（>500字） | 不截断或正常处理 |

## 执行顺序
1. 先跑 A 组确认核心功能
2. 再跑 C 组确认边界不崩溃
3. 然后跑 B 组确认不同注释风格
4. 最后 D 组确认降级行为

## 通过标准
- A 组所有用例通过 → 核心功能正常
- 全部用例通过率 ≥ 90% → 适合发布
- 所有崩溃类问题（退出码非 0/异常栈）必须 100% 消除
