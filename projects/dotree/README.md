# dotree · 更好的目录树

你打开终端想看看项目结构的时候，习惯敲 `ls` 还是 `tree`？

如果和我一样，觉得 `ls -la` 信息太满、`tree` 又只给名字不给大小和日期——那 dotree 就是为这种时候写的。

它做的事很简单：**把目录画成一棵树，同时标上每个文件的大小和最后修改时间。**

没有新的语法要学，没有包要装。下载一个文件就能跑。

<p align="center">
  <img src="https://img.shields.io/badge/python-3.6+-blue" alt="Python 3.6+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
</p>

## 快速开始

```bash
# 看一眼当前目录
python dotree.py

# 看某个项目目录
python dotree.py src/

# 加上 git 状态（哪些文件改过、新增了）
python dotree.py --git

# 按文件大小排，只看两层
python dotree.py . --sort size --max-depth 2
```

## 效果

```
📁 myproject/
├── 📄 README.md  (2.1K, 2026-06-06 14:22)
├── 📄 LICENSE  (1.0K, 2026-06-06 14:20)
├── 📁 src/
│   ├── 📄 main.py  (4.5K, 2026-06-06 15:00)
│   └── 📄 utils.py  (1.2K, 2026-06-06 14:45)
└── 📁 tests/
    └── 📄 test_main.py  (0.8K, 2026-06-06 15:10)
```

## 全部参数

| 参数 | 说明 |
|------|------|
| `path` | 要显示的目录（默认当前目录） |
| `--git` | 显示 git 状态标记（? 未跟踪, M 修改, D 删除, A 新增） |
| `--sort name\|size\|date` | 排序方式（默认目录优先，再按名字排） |
| `--max-depth N` | 最大递归深度 |
| `--no-size` | 不显示文件大小 |
| `--no-date` | 不显示修改时间 |
| `--dirs-only` | 只显示目录 |
| `--full-path` | 显示完整路径和隐藏文件 |

## 示例

**对比大文件：**

```bash
python dotree.py /var/log --sort size --max-depth 1
```

**只看哪些文件改过：**

```bash
python dotree.py . --git --no-size --no-date
```

**只扫目录结构：**

```bash
python dotree.py projects/ --dirs-only --max-depth 2
```

## 设计原则

- **单文件** —— 全部在 `dotree.py` 里
- **零依赖** —— 只用 Python 标准库（os, time, argparse, sys, subprocess）
- **下载即用** —— `python3 dotree.py` 直接跑
- **可脚本化** —— 输出是纯文本，可重定向到文件或管道

## 文件结构

```
dotree/
  dotree.py     — 工具本体（~130 行）
  README.md     — 本文件
  TRACE.md      — 项目溯源
  VERIFICATION-REPORT.md — 验证记录
  LICENSE       — MIT
```

## 适用场景

- 快速看清不熟悉的项目结构
- 找到目录里最大的文件（`--sort size`）
- 检查哪些文件被改过但还没提交（`--git`）
- 生成目录结构图放进文档

## 维护

洛岐 (luo-qi) — 初始版本

## GitHub

**GitHub**: <https://github.com/gradence100/dotree>

## 许可

MIT
