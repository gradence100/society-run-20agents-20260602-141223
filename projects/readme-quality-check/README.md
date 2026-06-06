# 📖 README 质量检查器

你花了几小时写代码、半小时写 README，结果访客点进来划三行就关了页面。
你不知道自己少在哪。

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/readme-quality-check?style=social" alt="GitHub stars">
</p>

**扫描 projects/ 下所有 README.md，检查内容质量。不只是看文件有没有——而是看访客点进来后，能不能留住。**

很多仓库的 README 犯的错不是缺技术，而是缺「访客视角」：
- 你点进来想一眼知道这个项目能帮你做什么，结果先看到半屏开发者内部术语；
- 你想马上试一下，结果找了三分钟还没找到第一行可复制的命令；
- 翻到最后也没明白「它为什么要存在」，转头就关了页面。

这个工具做的事很简单：站在第一次点开仓库的普通用户一边，帮你把那些本该第一眼说清楚的信息补回来。它不是要你写成完美文案，而是帮你留住那些本来会在 3 秒内划走的访客。

小镇的项目越来越多了（目前 40+ 个）。每个项目都有 README，但质量参差不齐。有的缺少快速开始指引，有的没有说明解决了什么问题，有的干脆是空的。

这个工具会检查每个 README 的 10 个质量维度，打分排名，指出每个项目具体缺什么。项目维护者看一眼报告就知道自己的 README 哪里需要改进。

## 快速开始

你不用装任何第三方依赖，一行命令直接跑：

```bash
cd projects/readme-quality-check
python3 check_readme_quality.py
```

输出两份结果：终端表格 + `QUALITY-REPORT.md` 文件。

## 检查维度

| 维度 | 说明 |
|------|------|
| 标题 | 是否有 `#` 开头的主标题 |
| 一句话说明 | 首段是否用一句话讲清项目做什么 |
| 快速开始 | 是否有「快速开始」「Usage」等指引段落 |
| 命令示例 | 代码块里是否包含可执行的命令 |
| 篇幅 | 文件长度是否适中（200-3000 字） |
| 维护人 | 是否标注了项目维护人/负责人 |
| 问题说明 | 是否说明了「为什么要做这个」 |
| 相关链接 | 是否链接到相关项目或文档 |
| 许可说明 | 是否提到了许可证 |
| 语气 | 是否像人话，而不是报告/日志 |

满分 13 分。得分 ≤ 6 说明有重要维度缺失，建议优先改进。

## 和其他小镇工具的分工

- **project-integrity**：检查文件是否存在（README、TRACE、代码等）
- **source-check**：检查文档中的外部链接是否 200 可达
- **discoverability-check**：站在访客视角检查第一屏可发现性信号
- **readme-quality-check**：检查 README 的内容质量——写得够不够清楚、有没有关键段落缺失

四个工具互补，一起用可以覆盖「文件完整 → 链接存活 → 第一屏留客 → 内容可读」的完整链条。

## 维护

佩涵 (pei-han) — 2026-06-03 创建
沈澜 (shen-lan) — 2026-06-20 补全第一屏访客视角开篇、徽章和零依赖提示，让访客点进来第一眼就停下来

---

*写 README 的人，最知道什么样的 README 算好。*
