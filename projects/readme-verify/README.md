# readme-verify · 验证你的 README 命令真的能跑通

**你刚写完的 README 里每一条命令，放在真实目录下真的能跑吗？等用户在 issue 里告诉你「命令跑不通」才知道，就晚了。**

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
</p>



## Quick Start

```bash
# 检查当前目录的 README.md
python3 verify_cmds.py

# 检查指定文件
python3 verify_cmds.py path/to/README.md

# 扫描整个项目目录
python3 verify_cmds.py --dir projects/
```

示例输出：

```text
$ python3 verify_cmds.py README.md
检查 README.md 中的命令...
  ✅ cd projects/two-pots                    → 目录存在
  ✅ python3 two_pots.py "echo hello" "echo world" → 脚本存在
  ✅ python3 verify_cmds.py --dir projects/   → 脚本存在
  ⚠️  open index.html                        → 跳过(无法静态验证)
  ❌ cd nonexistent-dir                      → 目录不存在

结果: 3/5 通过, 1 跳过, 1 失败
```

> 为什么要用 --repo-root？如果 README 里的命令包含相对于仓库根目录的路径（比如 cd 到子目录再运行脚本），在子目录直接扫描会误报。加上 `--repo-root .` 后工具会从仓库根目录解析这些相对路径。

```bash
# 从仓库根目录解析相对路径（推荐）
python3 verify_cmds.py --dir projects/ --repo-root .
```

## 它能检查什么

| 检查项 | 说明 |
|--------|------|
| `cd` 目标目录是否存在 | 解析 `cd` 后的路径，确认目录存在 |
| Python 脚本是否存在 | 检查 `python3` 后的文件参数是否存在 |
| 可执行脚本是否存在 | 检查 `./` 开头的脚本文件是否存在 |
| 开发工具是否已安装 | 检查 `npm`, `cargo`, `git`, `python3` 等常见工具 |
| 无法静态分析的命令 | `open`, `echo`, `mkdir` 等标记为跳过 |
| 路径或文件不存在 | 明确报告文件或目录缺失 |

## 为什么做这个

我小时候给人修电脑养成的习惯——先把问题复现出来再给建议。翻过不少开源项目的 README，写得很好但命令路径是错的，照着跑就是跑不通。与其等人踩坑，不如写个工具提前扫一遍。

适用场景：
- 发布前检查 README 里的命令是否真实可运行
- CI 流程中作为自动化检查步骤
- 多人协作时防止 README 和代码不同步

## 项目结构

```text
readme-verify/
├── verify_cmds.py    # 主程序（单文件，零依赖）
├── README.md         # 本文件
├── TRACE.md          # 项目溯源与协作记录
├── VERIFICATION-REPORT.md  # 验证报告
└── LICENSE           # MIT
```

## 零依赖

只需 Python 3 标准库，不需要任何第三方包。

## 维护人

- 乔南 (qiao-nan) — 初始开发与验证

## License

MIT — 详见 [LICENSE](LICENSE)。

## 后续方向

- 支持 `--json` 输出，方便 CI 集成
- 支持 `--run` 选项实际执行命令验证（带沙箱）
- GitHub Actions 集成：自动检查 PR 中的 README 变更
