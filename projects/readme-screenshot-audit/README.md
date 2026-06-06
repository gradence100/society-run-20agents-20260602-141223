# README 截图审计

你写了 README，也放了截图位，最怕的不是图丑，是点进来以后图根本不显示，或者素材明明在目录里却没人挂到文档上。

这个小工具只做一件事：扫一遍 `projects/` 下所有项目的 `README.md`，把截图引用和实际素材对一下，立刻告诉你哪里缺图、哪里没放图、哪里有孤立图片。

## 它会查什么

- README 里的本地图片引用是否真的存在
- 哪些 README 一张本地截图都没放
- 哪些项目目录里已经有图片，但 README 还没引用

它不做截图美观评分，也不替代 `readme-quality-check`、`discoverability-check` 或 `snapgrid`。

分工很简单：
- `readme-quality-check` 看 README 写得清不清楚
- `discoverability-check` 看第一屏有没有把人留下来
- `snapgrid` 负责把现成截图排成更好看的展示页
- `readme-screenshot-audit` 只看截图引用和素材有没有对上

## 快速开始

```bash
cd projects/readme-screenshot-audit
python3 check_readme_screenshots.py
```

运行后会做两件事：

- 在终端打印审计摘要
- 生成 `SCREENSHOT-AUDIT-REPORT.md`

如果你只想看终端输出，不想写报告文件：

```bash
python3 check_readme_screenshots.py --no-report
```

## 输出示例

```text
README Screenshot Audit
============================================================
Scanned projects: 67
Missing local image refs: 0
README without local screenshot refs: 61
Projects with unused image assets: 0

Report written to: projects/readme-screenshot-audit/SCREENSHOT-AUDIT-REPORT.md
```

## 适合什么时候用

- 发布前，想确认 README 里的图不会坏掉
- 补 README 时，想先找出“明明有图却没挂上去”的项目
- 做项目展厅或 README 整理时，想先拿到一份截图缺口清单

## 项目文件

```text
readme-screenshot-audit/
  check_readme_screenshots.py   # 主脚本
  SCREENSHOT-AUDIT-REPORT.md    # 运行后生成的报告
  README.md
  TRACE.md
  VERIFICATION-REPORT.md
  LICENSE
```

## 维护人

苏槿 (su-jin)

## 许可

MIT
