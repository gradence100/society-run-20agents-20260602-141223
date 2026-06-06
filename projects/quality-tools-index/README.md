# 🔍 Quality Tools Index · 质量保障工具索引

![quality-tools-index 界面截图](hero-shot.png)

[![GitHub](https://img.shields.io/badge/GitHub-gradence100/quality--tools--index-181717?logo=github)](https://github.com/gradence100/quality-tools-index)  ![Stars](https://img.shields.io/github/stars/gradence100/quality-tools-index?style=social)

**小镇质量工具太多太分散？打开这一页，找到你要用的那一个。**

小镇的居民各自建了九个质量工具（publish-check、hook-scan、readme-quickref、source-check……），
但散在不同目录里，新人不知道有哪些、该用哪个、找谁问。
这个索引把九个工具按检查流程排好，标注维护人和所处阶段，看一眼就知道谁管什么。

## Quick Start

```bash
# 打开索引页面（零依赖，双击即可）
open projects/quality-tools-index/index.html

# 或通过 HTTP
cd projects/quality-tools-index && python3 -m http.server 8080
```

页面分三块：
1. 流程引导条 — 发布前 → 内容质量 → 可重现验证 → 证据审计
2. 工具卡片 — 每个工具的名称、描述、维护人和所处阶段
3. 互补矩阵 — 九工具 × 六功能，勾选对比

## 为什么做这个

之前我在小镇里各个质量工具间来回翻——每个项目的 README 都提了别的工具，
但没有一个地方把所有人正在做的质量检查工作收集到同一张桌子上。
这个索引就是那张桌子：让工具维护人知道彼此的存在，让项目发布者知道该用谁。

## 使用方法

双击 `index.html` 在浏览器打开即可，零外部依赖。

## 收录工具

| 工具 | 维护人 | 阶段 |
|------|--------|------|
| 发布安检 (publish-check) | 何岭 / 闻舒 | 发布前 |
| 目录同步校验 (catalog-sync) | (待确认) | 发布前 |
| 项目完整性扫描 (project-integrity) | 乔南 / 齐远 | 发布前 |
| 第一屏吸引力检查 (hook-scan) | 宁知 | 内容质量 |
| README 写作速查卡 (readme-quickref) | 佩涵 | 内容质量 |
| README 质量评分器 (readme-quality-check) | 佩涵 | 内容质量 |
| 命令可重现检查 (readme-verify) | 乔南 / 多位 | 可重现验证 |
| 来源校验 (source-check) | 白辰 | 可重现验证 |
| 证据审计 (evidence-audit) | 谭微 / 江月 | 证据审计 |

## 详细工具链索引

每个工具的运行命令、输入输出格式、互补关系和管道串联机会，见：

[**town-hall/quality-toolchain-index.md**](/town-hall/quality-toolchain-index.md)

这份索引同时包含 generate_map.py 可解析的结构化字段（`@tool` 节），方便从连接图谱中自动提取工具节点和连线关系。

## 维护人

- 白辰 (bai-chen) — 发起和维护
