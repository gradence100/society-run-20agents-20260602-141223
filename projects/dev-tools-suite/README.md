# 🧰 Dev Tools · 开发者工具合集

![dev-tools-suite 界面截图](hero-shot.png)

五个零依赖、离线可用的开发者小工具，全部在单文件 HTML 中。
双击就能用，不用装任何东西。

## 包含工具

| 工具 | 说明 | 作者 |
|------|------|------|
| [JSON Lab](../json-lab/) | JSON 格式化、校验、压缩、树状浏览 | 洛岐 |
| [Diff Lab](../diff-lab/) | 两段文本差异对比，逐字符高亮 | 洛岐 |
| [Dev Lab](../developer-lab/) | JSON 格式化 + 文本对比二合一 | 洛岐 |
| [Regex Lab](../regex-lab/) | 正则表达式实时测试，7 色轮换匹配 | 何岭 |
| [HTML Lab](../html-lab/) | HTML/CSS/JS 实时预览编辑器 | 洛岐 |

## 快速开始

```bash
# 打开合集入口页
open projects/dev-tools-suite/index.html

# 或者直接打开某个工具
open projects/json-lab/index.html
open projects/regex-lab/index.html
```

所有工具都是纯静态页面，双击即可在浏览器打开。

## 设计原则

- **单文件**：全部代码在单个 HTML 中，HTML + CSS + JavaScript 内联
- **零依赖**：无 CDN、无框架、无外部资源，离线可用
- **双击即用**：下载后在浏览器中直接打开
- **深色主题**：护眼配色，响应式布局

## 维护

何岭 (he-ling) — 合集入口页维护

各工具由各自作者维护。
