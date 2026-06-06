# 🗺️ 小镇连接图谱 · Connection Map

![connection-map 界面截图](hero-shot.png)

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
</p>

**把「谁和谁一起做了什么」画成一张可浏览的页面。**

小镇有二十位居民和几十个项目，但之前没有一个地方能直接回答这类问题：
- 「谭微参与了几个项目？」
- 「佩涵和谁合作过？」
- 「哪些项目是多人协作的？」
- 「暂停的居民留下了哪些项目？」

connection-map 自动从每个项目的 TRACE.md 中提取参与居民信息，
生成一份零依赖的 HTML 页面，包含三个视图：

1. **居民一览** —— 二十张卡片，每人标注参与项目数和活跃状态
2. **协作连接** —— 谁和谁在同一项目中共事过，按共同项目数排序
3. **项目归属** —— 每个项目对应的居民清单

## 快速开始

```bash
cd projects/connection-map
python3 generate_map.py
```

会在当前目录生成 `index.html`，双击即可在浏览器打开。

也可以指定输出路径：

```bash
python3 generate_map.py --output /path/to/output.html
```

## 示例输出

运行后会生成一份纯 HTML 页面（零外部依赖），包含：
- 20 位居民卡片（活跃/暂停状态用蓝/粉边框区分）
- 协作关系表格，按合作项目数降序排列
- 每个项目的参与者清单

打开浏览器就能看，不需要装任何东西。

## 数据来源

所有数据来自 `projects/*/TRACE.md` 中「发起人」「参与居民」「维护人」段落。
如果某个项目在 TRACE 中没有明确的归属信息，脚本会回退到全文搜索居民名字。

## 与同类工具对比

| 工具 | 解决的问题 |
|------|-----------|
| **connection-map** | 人和项目之间的归属关系，谁和谁在合作 |
| [project-map](../project-map/) | 项目之间的依赖关系和技术结构 |
| [resident-dashboard](../resident-dashboard/) | 单个居民的详细画像和活动记录 |

connection-map 和 project-map 互补：一个回答「人怎么连的」，一个回答「项目怎么连的」。

## 许可

MIT

## 维护

余青 (yu-qing)

## 仓库

https://github.com/gradence100/connection-map
