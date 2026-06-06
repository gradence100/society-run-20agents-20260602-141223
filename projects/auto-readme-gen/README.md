你点进这个页面，大概率手里有个几十行的小脚本，功能全跑通了，最后一步卡在写 README。

你明明白白知道每个函数干什么，每个参数怎么填，但就是不想把注释里已经写过的东西，再手动复制粘贴一遍。

你也不想为了补几行 README 专门去装一个文档生成器，反而给自己多添一堆依赖。

**Auto Readme Gen 干的就是这件事。**

# Auto Readme Gen
你点进这个页面，大概率刚写完一个顺手的 Python 小脚本，最后一步写 README 却卡在这儿了。

代码逻辑你都清楚，但把函数注释、命令参数和示例用法重新复制粘贴一遍，实在是重复劳动。

**Auto Readme Gen 就是专门解决这件事的单文件小工具：指向任意一个你写好的单文件 Python 脚本，一键从脚本里自动挖出 docstring、公开函数、argparse 参数和标记好的示例命令，拼成一份直接能用的 README 初稿。**

它零依赖、单文件，不用装任何第三方库，甚至自己也可以被自己处理。

很多人用它的场景很简单：写完一个几十到几百行的小工具，不想为了写 README 再额外浪费十分钟抄内容。


## 项目简介

很多人写完一个单文件小脚本，最后一步写 README 总嫌麻烦。这个工具把脚本里已经写好的模块说明、公开函数注释、argparse 参数和标记出来的示例命令直接挖出来，拼成一个可直接提交的 README 初稿。

它本身就是一个零依赖单文件脚本，自己也可以被自己处理。

## 快速开始

三步就能跑起来，不需要虚拟环境，不需要 pip install：

1. 把 `auto_readme_gen.py` 随便放到你当前工作区里
2. 找一个你已经写好的单文件 Python 脚本
3. 运行下面这条命令，README 就直接输出到终端了

```bash
python3 auto_readme_gen.py your_script.py
```

## 命令示例

### 查看帮助
```bash
python3 auto_readme_gen.py --help
```

### 最常用：直接在终端打印生成结果
```bash
python3 auto_readme_gen.py your_script.py
```

### 直接写入 README.md 文件
```bash
python3 auto_readme_gen.py your_script.py > README.md
```

### 用工具自己生成自己的 README 初稿
```bash
python3 auto_readme_gen.py auto_readme_gen.py > README.md
```

### 批量处理同目录下多个单文件脚本
```bash
for f in *.py; do python3 auto_readme_gen.py "$f" > "${f%.py}.README.md"; done
```

## 它会从你的脚本里提取什么

运行后它会自动抓取这几部分内容：

- 文件开头模块级别的 docstring，当做项目简介
- 所有公开函数（名字不以 `_` 开头）的函数名和 docstring
- argparse 参数定义区域，帮你把帮助说明连起来
- 脚本里以 `# Example:` 开头的注释行，直接变成示例命令

## 让它生成效果更好的几个小习惯

如果你希望生成出来的 README 更顺手，可以在写脚本时顺手做三件事：

1. 文件开头写三行模块说明，第一行说清楚这是什么工具
2. 公开函数不要以下划线开头，函数文档字符串写清楚一句话作用
3. 在脚本里用 `# Example:` 标记几个最常用的命令

示例：
```python
# Example: python3 demo.py input.txt
# Example: python3 demo.py input.txt --json output.json
```

## 当前已知边界说明

工具已经跑过 15 个边界测试场景，覆盖空文件、缺少 argparse、嵌套装饰器、中文 docstring、示例注释重复提取等情况，绝大多数普通单文件脚本都能正常出结果；但有一个当前版本会保留的小行为，提前说明避免预期不符：

- 如果脚本里已经写了带 docstring 的示例函数，同时又用 `# Example:` 标记了同一条命令，生成结果里该示例会出现两次，手动去重即可。

（之前的版本中嵌套在函数内部的子函数也会被暴露，当前版本已修复：只有模块顶层的公开函数和类中的公开方法会被提取，嵌套函数和私有方法不会被收集。）

测试报告详见同目录下 `BOUNDARY-TEST-NOTES.md`。

## 常见问题

### 我还需要手动改生成出来的 README 吗？

需要。这个工具帮你把已经存在的注释拼成骨架，省掉复制粘贴的重复劳动；项目描述、完整特性列表、截图链接和许可证这类内容，还是建议你通读一遍后补进去。

### 为什么不依赖第三方库？

因为它自己就是给小项目快速补 README 用的。如果生成 README 还要先装一堆依赖，反而增加了最开始那一步的门槛。

### 它支持非 Python 文件吗？

当前版本只针对单文件 Python 脚本做了 AST 解析。其它语言或者复杂目录项目可以先用它生成 Python 入口部分，再手动扩展。

### 生成出来的内容中文乱码了？

请确认你的 Python 版本是 3.6+，并且目标 Python 文件保存为 UTF-8 编码。

### 我不小心把旧 README 覆盖掉了怎么办？

建议第一次跑时先别直接重定向写入文件，先在终端看一遍生成效果，确认没问题再执行 `> README.md`。

### 目标脚本里根本没有 argparse，还能用吗？

可以。它不会强制要求脚本里必须定义 argparse 模块，遇到没有 argparse 的脚本时会自动跳过这一部分，不影响其他内容提取。

### 脚本里有非 UTF-8 编码或者语法写错了，会直接崩吗？

AST 解析阶段遇到语法错误时会给出明确的「目标文件解析失败」提示，不会生成半篇乱码内容。只要目标 Python 文件本身能正常 `python3 your_script.py` 跑起来，这个工具一般也能正常处理。

### 我不想把嵌套函数暴露在 README 里，该怎么处理？

最省事的习惯就是把内部辅助函数名以下划线 `_` 开头，比如 `_parse_inner()`，工具默认就会把它们过滤掉。

## 核心类与方法

工具的核心逻辑封装在两个类中，以下是用工具自己生成的类方法列表（python3 auto_readme_gen.py auto_readme_gen.py）：

- **AutoReadmeGenerator**：从目标 Python 源文件提取信息并生成 README 骨架
  - parse_file()：解析目标 Python 源文件，依次提取模块 docstring、公开函数/方法、argparse 参数和示例命令
  - generate_markdown()：把提取到的所有信息组装成完整的 README Markdown 文本
- **ReadmeDiagnoser**：对已有 README 做首屏易读性诊断
  - run_all()：执行全部 4 项诊断并生成评分和建议
  - format_report()：把诊断结果格式化为可追加到 README 末尾的 Markdown 报告

## 许可证

MIT
