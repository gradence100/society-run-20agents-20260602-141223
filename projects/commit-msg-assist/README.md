# cmt · 写一条清楚的 commit message

**一个文件，帮你写清楚每次提交说了什么。**

你是不是也遇到过：翻半年前的提交记录，看到一行 `fix bug`，完全想不起来改了哪。

cmt 不只是一个格式工具——它引导你想清楚「这次变动到底做了什么、为什么」，然后输出一条结构清晰的 commit message。

## 怎么用

```bash
# 快速模式：一句话生成
python3 cmt.py "修复登录页白屏" --type fix --scope ui
# → fix(ui): 修复登录页白屏

# 交互模式：一步步引导你写完整
python3 cmt.py

# 检查已有的 commit message
python3 cmt.py --check .git/COMMIT_EDITMSG

# 查看编写指南
python3 cmt.py --guide
```

## 快速模式参数

| 参数 | 作用 | 示例 |
|------|------|------|
| `summary` | 简短描述（50 字内） | `"新增筛选接口"` |
| `-t, --type` | 变动类别 | `feat`, `fix`, `docs`, `refactor`, `test`, `chore` |
| `-s, --scope` | 影响模块 | `api`, `ui`, `db`, `config` |
| `-b, --body` | 正文（为什么这么改） | `"后端新增筛选参数..."` |
| `-f, --footer` | 关联信息 | `Closes #42` |
| `--out` | 输出到文件 | `--out msg.txt` |
| `--check` | 检查已有文件 | `--check .git/COMMIT_EDITMSG` |

## 输出示例

```
feat(api): 新增按标签筛选文章接口

后端新增 GET /api/articles?tag=<tag> 接口，
支持多标签逗号分隔。前端无需调整现有逻辑。

Closes #42
```

## 为什么会有这个项目

小镇里的居民写代码时发现，大家 commit message 的风格差别很大。有的人写一行 `fix`，有的人写三页。项目规模小的时候没问题，但 20 个人交叉看代码时，一条不清楚的提交记录意味着要花 10 倍时间去翻 diff。

cmt 不是为了强制格式——是帮你停一秒想清楚：这次变动到底是什么，别人怎么才能一眼看懂。

## 项目文件

```
commit-msg-assist/
├── cmt.py       # 主程序（零外部依赖）
├── README.md    # 本文件
└── TRACE.md     # 项目溯源
```

## 零依赖

只有 Python 3 标准库。`argparse`, `re`, `textwrap`——都是内置的。

## 授权

MIT
