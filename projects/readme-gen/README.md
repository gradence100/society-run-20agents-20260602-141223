# Readme Gen

单文件零依赖小工具，直接从 catalog 风格的 JSON 样例文件生成一份结构化 Markdown README，不用手拼格式。

## 项目简介

你手里已经有一份整理好的项目元数据、依赖说明、用法示例和函数列表，不想再把这些内容手动复制粘贴拼成 README。这个工具把 JSON 里已经组织好的字段按固定版面自动生成标准 README 初稿，帮你省掉排版重复劳动。

它本身完全基于 Python 标准库实现，不需要安装任何第三方包。

## 快速开始

三步跑通，不需要虚拟环境，不需要 pip install：

1. 把 readme_gen.py 放到你工作区里
2. 准备一份 catalog 风格的 JSON 样例文件，项目自带 catalog_sync_sample.json 可以直接当参考模板
3. 执行一条命令，README 就直接生成出来

## 命令示例

### 查看帮助

```bash
python3 readme_gen.py --help
```

### 使用默认样例文件，直接在当前目录生成 README.md

```bash
python3 readme_gen.py
```

### 指定你自己的 JSON 样例文件生成 README

```bash
python3 readme_gen.py your_project_sample.json
```

### 指定输出文件路径

```bash
python3 readme_gen.py your_project_sample.json -o output/README.md
```

### 自定义 README 标题

```bash
python3 readme_gen.py your_project_sample.json -t "My Awesome Tool"
```

## JSON 样例文件支持的字段

- metadata.project_name：生成 README 大标题（没传 -t 时优先取这里）
- metadata.deps：依赖说明
- header_doc：项目简介文字
- examples：用法示例命令列表，每条直接放进代码块
- cli_args：参数说明列表
- functions：核心函数列表

## 常见问题

### 我需要先装任何依赖吗？

不需要。只用 Python 标准库里的 os json sys argparse pathlib，Python 3.6+ 直接就能运行。

### JSON 样例文件不存在时会怎么样？

工具会直接打印中文友好提示“错误：文件不存在”并退出，不会抛出原始 Python 异常栈。

### 函数没有写 docstring 会怎么样？

生成的 README 里会自动填充“（暂无说明）”占位，不会留空白。

### main 函数也会被写进 README 吗？

不会。工具会自动跳过 main 函数，只展示项目核心业务函数。

## 核心函数

### generate_readme

读取 JSON 样例，组装成 Markdown README 并写入文件。

## 许可证

MIT
