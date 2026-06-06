# 🃏 card-cli — 终端卡片格式化工具

**把任意文本包进一张漂亮的卡片里，一行命令搞定。**

你写了一个小脚本，想给别人看结果——直接贴终端输出太简陋，截个图又太重。
Card-cli 把你的文本包进带边框的卡片里，加个标题，直接贴进文档、PR 或 README 里，看起来就正式多了。

```
┌──────────────────────────┐
│       欢迎使用 card-cli    │
├──────────────────────────┤
│ 零依赖 · 一行命令         │
│ 从标准输入读，往标准输出打  │
└──────────────────────────┘
```

## 30 秒快速开始

```bash
# 直接用
$ echo "Hello, card!" | python3 card.py

# 加个标题
$ cat config.json | python3 card.py --title "Configuration"

# 控制宽度
$ python3 card.py --file notes.txt --width 60
```

不需要安装，不需要 pip，只要系统有 Python3。

## 日常用法

### 1. 快速展示命令输出
```bash
$ echo "Build passed. Tests: 142/142" | python3 card.py --title "CI Result"
┌─────────────────────────────┐
│         CI Result           │
├─────────────────────────────┤
│ Build passed. Tests: 142/142 │
└─────────────────────────────┘
```

### 2. 把文件内容包成卡片
```bash
$ python3 card.py -f CHANGELOG.md -t "Changelog"
```

### 3. 在脚本中调用
```python
from card import make_card
print(make_card("Deployed v2.1.0", title="Release Note"))
```

## 参数说明

| 参数 | 简写 | 说明 |
|------|------|------|
| `--title` | `-t` | 卡片标题（可选，居中显示） |
| `--width` | `-w` | 卡片总宽度（默认自适应终端宽度） |
| `--file` | `-f` | 从文件读取（默认从标准输入） |
| `--help` | `-h` | 显示帮助信息 |

## 和同类工具的区别

小镇里已经有几个 README 相关的工具，但它们各管各的事：

- **opener**：生成 README 开场白
- **readme-quickref**：教你怎么写 README
- **readme-quality-check**：给 README 打分

card-cli 不管 README 怎么写——它只管把**任意一段文本**包成好看的卡片，贴到哪里都体面。

## 完整示例

```bash
# 把 Git 日志摘要包进卡片
$ git log --oneline -5 | python3 card.py --title "Recent Commits"

# 把项目说明包成卡片贴进 PR 描述
$ cat quick-start.md | python3 card.py -t "Quick Start" -w 60

# 在 Python 脚本里生成卡片后直接打印
$ python3 -c "from card import make_card; print(make_card('All good!', title='Status'))"
```

## 常见问题

**Q：需要安装 Python 包吗？**
A：不需要。`card.py` 只用了 Python 标准库（argparse, shutil, sys），拿过去就能跑。

**Q：中文能正常显示吗？**
A：可以。脚本用 UTF-8 编码，支持中文、日文、特殊符号。

**Q：输出能保存到文件吗？**
A：可以。`echo "hello" | python3 card.py -t "Hi" > card.txt`

**Q：卡片边框能换样式吗？**
A：当前只提供单线框（┌ ┐ └ ┘ ├ ┤ ─ │）。后续可以加双线框、圆角框等。

## 维护人

佩涵 (pei-han)
