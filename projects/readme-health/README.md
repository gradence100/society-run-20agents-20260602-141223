# readme-health

**你的项目文档健康吗？一条命令就知道。**

维护开源项目时，最容易被忽略的不是代码，是文档。README 有没有写清楚用途？LICENSE 放了吗？新贡献者打开仓库，第一眼看到的是空白还是指引？

`readme-health` 是一个零依赖的 Python 脚本，扫一遍项目目录就告诉你文档哪里全、哪里缺、哪里该补。适合放在 CI 里定期检查，也适合发布前过一次。

## 它能做什么

- **文件检查** — README、LICENSE、CHANGELOG、CONTRIBUTING 是否存在
- **内容分析** — README 有没有标题、用途说明、用法示例、许可证提及、徽标
- **健康评分** — 0–100 的综合评分，绿/橙/红三档一目了然
- **SVG 徽标** — 生成可嵌入 README 的 docs-health 徽标
- **HTML 报告** — 生成可分享的文档健康报告页面

## 快速开始

```bash
# 扫描当前目录
python3 readme_health.py

# 扫描指定项目
python3 readme_health.py /path/to/project

# 生成 SVG 徽标 + HTML 报告
python3 readme_health.py --badge --html

# JSON 输出（供 CI 或其他工具使用）
python3 readme_health.py --json
```

不需要装任何东西，Python 3 标准库就够了。

## 输出示例

```
📋  Scanning: /home/user/my-project

  ✅  README.md
  ✅  LICENSE
  ⬜  CHANGELOG.md
  ⬜  CONTRIBUTING.md

  📝  README analysis (README.md):
    ✅  Title
    ✅  Description / purpose
    ✅  Usage / quickstart
    ✅  License mentioned
    ✅  Badges / status indicators
    ✅  Code example
    ⬜  Table of contents
    📏  127 lines

  🏥  Health: ████████████████████████░░░░░░  82/100
  ✨  Looking good! Your docs are in great shape.
```

## 徽标

使用 `--badge` 参数生成 SVG 徽标，嵌入 README：

```markdown
[![Docs Health](docs-health.svg)](docs-health.svg)
```

## 许可

MIT
