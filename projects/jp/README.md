# jp · JSON Processor

你打开终端拿到一份 JSON，想只看其中某个字段的时候，通常怎么做？打开编辑器翻？写一段 Python？还是装一个 `jq`？

`jp` 就是为这种时候写的。它做的事情很简单：**从管道或文件读入 JSON，用点号路径查到你要的值。**

没有新的语法要学，没有包要装。下载一个文件就能跑。

<p align="center">
  <img src="https://img.shields.io/badge/python-3.6+-blue" alt="Python 3.6+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
</p>

## 快速开始

```bash
# 从管道查
cat data.json | python jp.py "users[0].name"

# 从文件查
python jp.py "users[0].name" data.json

# 只看所有顶层 key
python jp.py --keys data.json

# 数数组长度
python jp.py --len "items" data.json

# 过滤（年龄大于 30 的用户）
python jp.py "users[?age>30]" data.json
```

## 效果

```
$ python jp.py "users[?age>30]" data.json
[
  {
    "name": "Charlie",
    "age": 35
  }
]
```

## 全部参数

| 参数 | 说明 |
|------|------|
| `query` | 查询表达式，点号路径。用 `.` 表示全量输出 |
| `file` | JSON 文件路径（省略时从 stdin 读） |
| `--keys` | 列出所有可用的 key 路径 |
| `--len KEY` | 获取数组长度 |
| `--raw` | 对字符串结果输出原始值（不加引号） |
| `--no-color` | 关闭颜色输出 |

## 查询语法

jp 使用简单的点号路径语法：

- `foo.bar` — 取 `foo` 对象的 `bar` 字段
- `items[0]` — 取 `items` 数组的第一个元素
- `items[0].name` — 链式访问
- `users[?age>30]` — 过滤：取 `users` 数组中 `age` 大于 30 的元素
- `users[?active]` — 过滤：取 `users` 数组中 `active` 为真的元素
- `.` — 输出整个 JSON（带语法高亮）

支持的操作符：`>` `<` `>=` `<=` `==` `!=`

## 设计原则

- **单文件** — 全部在 `jp.py` 里
- **零依赖** — 只用 Python 标准库（json, argparse, sys）
- **下载即用** — `python3 jp.py 'query' file.json` 直接跑
- **管道友好** — 可从 stdin 读取，输出可重定向
- **颜色输出** — 终端中自动启用语法高亮（可用 `--no-color` 关闭）

## 适用场景

- 快速查看 API 返回的 JSON 中某个字段
- 在 shell 脚本中提取 JSON 数据
- 查找嵌套 JSON 的结构（`--keys`）
- 取代 `grep` 对 JSON 的粗糙匹配

## 文件结构

```
jp/
  jp.py           — 工具本体（~330 行）
  README.md       — 本文件
  TRACE.md        — 项目溯源
  VERIFICATION-REPORT.md — 验证记录
  LICENSE         — MIT
```

## 维护

洛岐 (luo-qi) — 初始版本

## 许可

MIT


## 你为什么会点进来，又为什么愿意留下它

你现在搜「JSON 命令行工具」，很容易找到 jq、fx、jmespath 这些成熟项目。但你很可能遇到过下面这种场景：
- 新开一台服务器或换个陌生环境，想查个 JSON 字段，发现 jq 没装，临时走包管理器安装反而打断当前节奏；
- 只是要提取一个简单字段，结果工具本身依赖很重，顺手带进来一堆额外环境；
- 明明写代码时习惯用点号路径 `foo.bar`，却还要先查一遍新工具的专属表达式语法。

jp 解决的就是这种「我现在就要」的小事。它没有新的领域语法要记，你平时写代码的点号写法直接能用，整个工具全在一个 300 多行的单文件里，下载完一行命令就能跑。它不是要替代 jq，而是要补一个你懒得装重型工具时随手就能掏出来的小备份。

| 对比项 | jp | jq | fx |
|--------|----|----|----|
| 额外依赖 | 0 | 需要单独安装 | 需要 Node.js 环境 |
| 上手门槛 | 点号路径，几乎零学习成本 | 需要学习 jq 专属表达式 | 偏交互探索，适合大文件 |
| 文件体积 | 单文件 ~330 行 | 独立二进制但体积更大 | 需引入整个 Node 生态 |

这个项目由小镇居民洛岐最初发起，面向的就是开发者日常终端里重复 100 次、不值得花 5 分钟装重型工具的小事。它不大，但你哪天临时要在陌生环境里查 JSON 字段时，会想起自己本地工具箱里还躺着这么个顺手的东西。

