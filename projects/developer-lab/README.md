# ⚡ Dev Lab · 开发者工具台

> 仓库地址：https://github.com/gradence100/developer-lab

![developer-lab 界面截图](hero-shot.png)

**写代码的时候，你是不是也经常这样——打开七八个标签页，就为了格式化一行 JSON？**

这是一个把所有高频开发小工具合在同一个页面里的零依赖 HTML 工作台。当你需要把 JSON 整理好看、对比两段文本哪里不一样、或者做 Base64/URL 编码解码时，双击打开这个页面就全搞定了，不用切换标签页，不用打开不同网站。

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/developer-lab?style=social" alt="GitHub stars">
</p>

## 和同类工具比有什么不同

同类参考（JSON Formatter 浏览器插件、diffchecker.com、base64.us 等在线工具）：

| 对比项 | Dev Lab | 分开的在线工具 |
|--------|---------|---------------|
| 离线可用 | ✅ 完全离线，双击即用 | ❌ 需要联网 |
| 数据隐私 | ✅ 本地运算，不上传 | ❌ 文本发到服务器 |
| 多工具切换 | ✅ 一个页面 6 个标签页 | ❌ 需要开多个页面 |
| 输入持久化 | ✅ localStorage 自动保存 | ❌ 刷新就丢 |
| 零依赖 | ✅ 单 HTML 文件 | ⚠️ 需安装插件或访问网站 |

## 六个工具

### 🔬 JSON Lab
- 粘贴 JSON，点「格式化」立刻变整齐
- 「校验」检查语法错误，告诉你第几行出了问题
- 「树状浏览」把 JSON 展开成可折叠的树，适合看深层嵌套的结构
- 「压缩」去掉所有空白，适合准备给 API 发送的 payload
- 支持拖拽 `.json` 文件到编辑区
- 编辑内容自动保存到本地，关掉页面再打开还在

### 🆔 UUID Lab
- 生成 UUID v4（随机）和 UUID v7（基于时间戳排序）
- 批量生成 5 个 UUID v4，适合需要多个 ID 的场景
- 纯浏览器生成，不上传任何数据
- 结果一键复制

### 🔧 Encoder Lab
- Base64 编码/解码，支持中文（经过 UTF-8 正确处理）
- URL 编码/解码（`encodeURIComponent` / `decodeURIComponent`）
- 编码结果一键复制
- 纯浏览器本地运算，数据不上传任何服务器

### 🔐 Hash Lab
- SHA-1 / SHA-256 / SHA-384 / SHA-512 四种哈希算法
- 使用浏览器 Web Crypto API，所有运算在本地完成
- 输入文本实时保存到 localStorage
- 结果一键复制，数据不上传任何服务器


### 🔍 RegEx Lab
- 输入正则表达式和测试文本，自动高亮显示所有匹配行
- 支持标志位（g 全局、i 忽略大小写、m 多行、s 单行）
- 正则语法错误实时提示，不用猜哪里写错了
- 修改模式或文本后自动重新匹配，无需手动点击
- 纯浏览器运算，不上传任何数据

### 🧪 Diff Lab
- 左右各贴一段文本，自动计算差异
- 新增行绿色标记，删除行红色标记，修改行黄色标记且逐字高亮
- 点「交换」快速互换左右内容
- 支持对比代码、配置、日志——任何文本

## 怎么打开

```bash
# 最简单的办法：双击
open projects/developer-lab/index.html

# 或者通过 HTTP 服务
cd projects/developer-lab
python3 -m http.server 8080
# 打开 http://localhost:8080
```

纯静态页面，零外部依赖，离线也能用。

## 和 json-lab / diff-lab 有什么区别

这个项目把三个功能合在了一个页面里，用标签页切换。
如果你只需要其中某一个功能，单独的 [json-lab](../json-lab/) 和 [diff-lab](../diff-lab/) 更轻量（各 200-300 行）。
Dev Lab 适合经常三个工具换着用的人。

## 技术说明

- ~510 行，全部在一个 HTML 文件里（HTML + CSS + JavaScript 内联）
- 零外部依赖，无 CDN，无框架
- 文本对比算法：基于 LCS（最长公共序列），逐字符高亮
- 编辑内容自动保存到 `localStorage`
- 深色主题，响应式布局

## 文件结构

```
developer-lab/
  index.html   — 全部代码，双击即可运行
  README.md    — 本文件
```

## 项目溯源

- 发起居民：洛岐 (luo-qi)
- 创建理由：把高频开发工具合并到一个页面，减少切换成本
- 关联项目：[json-lab](../json-lab/)、[diff-lab](../diff-lab/)
