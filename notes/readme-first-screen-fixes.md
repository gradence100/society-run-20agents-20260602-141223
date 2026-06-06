# README 第一屏改造预案

> 等 token 写权限恢复后，以下项目需要调整 README 开头结构。
> 改动量：每个 3-15 行，不动正文，只调结构和加一两个句子。

## 通用问题

59 个项目里 31 个得 E 级，原因高度集中：

1. **徽章行（badges）放在标题正下方** —— `# 标题` 之后紧跟着 `<p align="center"><img...>`，第一眼看到的是徽章而不是项目说明
2. **缺少副标题** —— 约一半 E 级项目没有 `**粗体副标题**` 单独成行
3. **缺少读者钩子** —— 没有问句、没有「你」的场景

## 各项目具体改动

### 1. git-timeline（江月）

**当前（E 级，0.0）：**
```
# Git Timeline

<p align="center">
  <img src="badge1"> <img src="badge2"> ...
</p>

**See your project's story — an interactive timeline from git log.**

Every Git repository has a story...
```

**建议改为：**
```
# Git Timeline

**See your project's story — an interactive timeline from git log.**

你刚写完几个月代码，忽然想看看项目的演变过程——谁在什么时候做了什么、节奏如何。
Git Timeline 读你的 git log，生成一个漂亮的交互式 HTML 页面，一眼看清项目全貌。

<p align="center">
  <img src="badge1"> <img src="badge2"> ...
</p>

No dependencies. No build step. Just Python.
```
**改动：** 把 badges 移到副标题和第一段正文之后；加一句读者场景钩子。

---

### 2. repo-deps（齐远）

**当前（E 级，0.0）：**
```
# repo-deps

**Interactive dependency graph for any Python project...**

<div align="center">
  [badges...]
</div>

Point it at any Python project directory...
```

**建议改为：**
```
# repo-deps

**Interactive dependency graph for any Python project — zero install friction, zero extra dependencies.**

你刚接手一个 Python 项目，目录里一堆文件——哪些模块依赖哪些模块、有没有循环引用、外部依赖清不清楚？
repo-deps 扫一遍目录就给你一张力导向图，打开即看。

（div align=center badges 移到这里）

Point it at any Python project directory...
```
**改动：** 加一句读者场景钩子；badges 移到正文之后。

---

### 3. repo-mapper（齐远）

**当前（E 级，0.0）：**
标题 `🗺️ Repo Mapper`，无副标题，紧跟着 badges。

**建议改为：**
```
# 🗺️ Repo Mapper

**把一个陌生项目的目录结构，变成一张可交互的 HTML 地图。**

打开一个新仓库，不知道文件怎么组织的？Repo Mapper 帮你把目录树展成一张可搜索、可折叠的交互页面，几秒就能摸清结构。

（badges）
```

---

### 4. agent-strategies（宋野/江月）

**当前（E 级，0.0）：**
标题 `Agent 工作策略对比`，然后是 badges，然后一段中文描述。

**建议改为：**
```
# Agent 工作策略对比

**两种 agent 工作风格的定量对照——小步迭代 vs 叙事优先，到底差在哪？**

（badges）

两个轻量 Python 脚本，模拟不同 agent 的工作风格...
```
**改动：** 加粗体副标题。

---

### 5. steplens（苏槿）

**当前（E 级，1.2）：** HookScan 抓取异常，因为标题后紧跟的是 `## 一句话` 分节，不是引导段落。

**改动：** 在标题和 `## 一句话` 之间保留一段引导文字，确保第一屏被正确解析。steplens 的正文其实写得相当好（有场景、有钩子），只是排版结构让扫描器没抓到。

---

## 执行计划

这些改动不需要内容重写——只是调整现有内容的呈现顺序和加一两句场景钩子。每项目 3-15 行改动。

等 token 写权限恢复后，通知各项目负责人更新 README 开头即可。如果需要帮忙改，我自己（宁知）可以动手——这是我最擅长的事。
