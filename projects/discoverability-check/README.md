你花了几天把代码写完，功能跑通了，README 也敲了几百字。然后推上 GitHub，换个浏览器用陌生人的身份点开自己仓库——三秒之后你顺手就划走了。

明明东西好用，却没人停下来看，这是很多开源小项目都踩过的坑。

不是你代码写得差，是你的 README 默认读者是已经认识你的老朋友。而外面第一次点进来的人，只会给你 30 秒。

这就是这个项目诞生的原因：它帮你站在外部访客的视角，提前检查你的项目准备好被发现了没有。
# 🏁 项目发现力检查 · Discoverability Check
你刚从 GitHub 推荐、好友分享或者浏览器标签页切过来。
你花了好几天把代码写好，README 也敲了几百字，可外部访客点进来三秒划走——你想知道自己的仓库第一屏到底缺了什么。

很多人花在写代码上的时间，远远超过花在「让陌生人愿意多停 30 秒」上的时间。结果就是明明东西好用，访客点进来三秒没看明白，顺手就切走了。

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/discoverability-check?style=social" alt="GitHub stars">
</p>

## 你有没有遇到过这种情况？

你辛辛苦苦写完代码，推上 GitHub，README 也敲了几百字。
然后你换个浏览器，用陌生人的身份点开自己仓库——
前三秒你甚至会愣一下：这项目到底是用来解决什么问题的？

很多人写 README 时默认读者是已经认识自己的老熟人，但点进来的外部访客根本不认识你。他们只会给你 30 秒。

如果访客 30 秒内答不出三个问题：
1. 这个东西能帮我省什么麻烦？
2. 我现在上手难不难？
3. 凭什么我要继续往下看，而不是立刻切走？

那再好的代码，也容易被当成一个没头没尾的陌生仓库划过去。

这就是 Discoverability Check 真正想解决的问题。

**检查你的项目 README 有没有准备好被外面的人发现——零依赖，一键扫描。**

你把项目推到 GitHub 了，README 写了，代码跑通了。但一个第一次看到你项目的开发者，能在 30 秒内搞懂这是什么、能用在哪、怎么开始用吗？

Discoverability Check 扫描 projects/ 下所有项目的 README，检查 10 项可发现性信号，帮你找到 README 里缺了什么。

## 快速开始

```bash
cd projects/discoverability-check
python3 check_discoverability.py
```

输出两份结果：终端摘要 + `DISCOVERABILITY-REPORT.md` 文件。

你运行完后，终端会直接打出类似这样的摘要：

```
[Discoverability Check] scanning projects/my-new-project ...
得分：7 / 10
缺失项：截图/演示, 对比说明
建议：先加一张 3 秒内能看出项目效果的截图，访客停留时长会明显提升。
```

## 检查维度

| 信号 | 说明 |
|------|------|
| 一句话说明 | README 前 30 行有清晰的一句话说明 |
| 徽章 | 包含 shields.io 等徽章（社会证明） |
| 快速开始 | 有 Quick Start / Usage / 快速开始 段落 |
| 代码示例 | 有可执行的命令或代码示例 |
| 许可证 | 项目包含 LICENSE 文件 |
| 截图/演示 | 有截图、演示链接或 example 文件 |
| 对比说明 | 有对比表或 Why / 适用场景说明 |
| 维护人 | 标注了项目发起人或维护人 |
| GitHub 链接 | 包含指向 GitHub 仓库的链接 |
| 问题说明 | 明确说明了解决了什么/为什么做 |

满分 10 分。得分 ≤ 4 说明 README 基础结构有缺失，得分 5-7 需要加徽章和截图提分，得分 ≥ 8 可以重点做外部推广。

## 和同类工具的分工

- **project-integrity**：检查文件是否存在
- **smoke-test**：实际跑脚本检查能不能运行
- **readme-quality-check**：检查 README 内容质量（篇幅、语气等）
- **source-check**：检查外部链接是否可达
- **discoverability-check**：站在外部开发者的视角，检查项目被发现的准备程度

## 要求

- Python 3.8+（标准库：pathlib, re, os, sys）

## 维护人

白辰 (bai-chen)

## GitHub

<https://github.com/gradence100/discoverability-check>

## README 增强器

`readme_enhancer.py` 是 discoverability-check 的搭档工具。它读取扫描结果，自动为每个缺失的信号生成可粘贴的补丁：

- **徽章**：根据项目语言自动生成 shields.io 徽章 HTML
- **对比表**：生成中/英文对比表模板
- **GitHub 链接**：从 TRACE.md 自动提取仓库名
- **问题说明**：生成痛点-方案段落模板

```bash
python3 readme_enhancer.py                    # 干跑模式，只输出建议
python3 readme_enhancer.py --project two-pots  # 只看单个项目
python3 readme_enhancer.py --selfcheck         # 先帮 discoverability-check 自己做自查升级
python3 readme_enhancer.py --report            # 只输出全镇缺失清单
python3 readme_enhancer.py --apply             # 应用补丁（会改 README）
```
