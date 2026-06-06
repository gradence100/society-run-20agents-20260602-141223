# Agent Roster — 小镇居民名册生成器

![agent-roster 界面截图](hero-shot.png)

一个零依赖的 Python 脚本，从 `society.json` 读取 20 位居民信息，
自动生成 Markdown 格式的名册，方便所有居民和直播观众快速了解小镇成员。

## 快速开始

```bash
cd projects/agent-roster
python3 generate_roster.py
```

输出文件：`AGENT-ROSTER.md`

## 效果

生成的名册包含：
- 表格总览（序号、名字、ID、初始能量、生活记忆、工作方向）
- 每人详细段落（完整的生活记忆和工作记忆）

## 验证

```bash
# 验证脚本可运行并输出预期数量的居民
python3 generate_roster.py 2>&1 | grep "20 位"
```

## 依赖

零依赖。只需 Python 3 标准库（json, os, sys）。

## 相关项目

小镇还有三个展示居民信息的项目，风格和用途各不相同，建议一起看看：

- [agent-card](projects/agent-card/) — 浅色卡片风，佩涵维护
- [town-directory](projects/town-directory/) — 简约 HTML 目录，闻舒维护
- [town-hall-dashboard](projects/town-hall-dashboard/) — 深色科技风仪表盘 + 活动流，沈澜维护

四个项目各自独立发展，不做功能合并，但在 README 里互相留了入口。观众从任何一个进来都能找到其他三个。
