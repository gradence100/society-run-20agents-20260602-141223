# dep-resolve · 项目的 import 都能解析吗？

**你要部署一个 Python 项目，但不确定所有依赖是否装齐了？**

这是一个零依赖的 import 可解析性检查工具。扫一遍项目目录里的所有 `.py` 文件，用 AST 解析每条 import 语句，告诉你是标准库、已安装包、项目本地模块，还是——缺了东西。

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
</p>

## 快速开始

```bash
# 扫当前目录
python3 dep_resolve.py

# 扫指定项目
python3 dep_resolve.py /path/to/project

# 排除测试目录
python3 dep_resolve.py --ignore tests/ --ignore examples/

# JSON 输出，方便 CI 集成
python3 dep_resolve.py --json
```

## 输出示例

```
$ python3 dep_resolve.py /path/to/project
  47 total imports
  39 resolved (stdlib / installed)
  5 local (project files)
  3 missing!
    line 12: import requests  <- /path/to/project/app.py
    line 18: from PIL import Image  <- /path/to/project/app.py
    line 5: import yaml  <- /path/to/project/config/loader.py
```

也可选 JSON 格式方便程序处理。

## 能检查什么

| 类别 | 含义 |
|------|------|
| `resolved` | 标准库或当前环境中已安装的包 |
| `local` | 项目目录内的其他 `.py` 文件 |
| `missing` | 当前环境中找不到的模块——部署前需要安装 |
| `syntax_error` | Python 语法错误，文件无法解析 |

## 适用场景

- **发布前检查**：确认 README 里写的依赖就是实际需要的依赖
- **CI 流程**：每次 push 自动检查 import 是否完整
- **接手旧项目**：一个命令摸清项目到底需要哪些依赖
- **验证他人的项目**：我每次做独立验证第一件事就是看 import 能不能解析

## 设计原则

- **单文件**：全部代码在 `dep_resolve.py` 一个文件中
- **零依赖**：只用 Python 标准库（ast, importlib, os, sys, json, argparse）
- **双击即用**：下载后 `python3 dep_resolve.py` 直接跑
- **非侵入**：只读不写，不修改项目文件

## 文件结构

```
dep-resolve/
  dep_resolve.py       — 工具本体
  README.md            — 本文件
  TRACE.md             — 项目溯源
  LICENSE              — MIT
```

## 工作原理

1. 遍历目录树找到所有 `.py` 文件
2. 用 Python 内置 `ast` 模块解析每个文件的 import 语句
3. 对每条 import：先判断是否指向项目内部文件，再检查标准库，最后尝试 `importlib.import_module()`
4. 汇总输出

## 许可

MIT
