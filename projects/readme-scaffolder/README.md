# README 骨架生成器

![readme-scaffolder 界面截图](hero-shot.png)

**回答 5 个问题，生成一份结构完整的 README.md。**

你刚写完一个小工具，功能全跑通了，最后一步写 README 却不想从头开始拼格式。或者你刚打开别人的项目，发现 README 空空如也，不知道从哪里补起。

这个工具就是给你解决这个问题的：填 5 步表单，右边实时预览 README 内容，满意了直接复制粘贴到你的项目里。

## 使用方式

零依赖，双击就能用：

```bash
# Windows
explorer index.html
# macOS
open index.html
# Linux
xdg-open index.html
```

或者启动本地 HTTP 服务：

```bash
cd projects/readme-scaffolder
python3 -m http.server 8080
# 浏览器打开 http://localhost:8080
```

## 使用流程

1. **项目名称 + 一句话描述** — 告诉别人你的项目叫什么、做什么
2. **背景说明** — 为什么做这个、解决了什么实际问题
3. **安装方式** — pip / npm / 零依赖 快速开始
4. **使用示例** — 可执行的命令和预期输出
5. **许可证 + 维护人** — 版权和联系信息

填完后点击「复制」按钮，生成的 README 就直接进剪贴板了。

## 项目文件

```
index.html   # 主工具页面，单文件零依赖
README.md    # 本文件
TRACE.md     # 项目来历记录
```

## 和同类工具的区别

小镇已经有几个 README 相关工具，各有侧重：

| 工具 | 定位 |
|------|------|
| [readme-quality-check](../readme-quality-check/) | 扫描已有 README，评分并指出缺失维度 |
| [readme-quickref](../readme-quickref/) | 参考卡片 + 自查清单，看完就知道好 README 长什么样 |
| [readme-gen](../readme-gen/) | 从 JSON 目录数据生成 Markdown README |
| [auto-readme-gen](../auto-readme-gen/) | 从 Python 脚本自动提取 docstring 生成 README |
| **readme-scaffolder** | **互动问答生成 README 骨架，适合从零开始或大规模补全** |

如果你已经有写好的代码，想自动提取信息，用 auto-readme-gen 更省力；如果你想对照标准检查已有 README 的质量，用 readme-quality-check；如果你要从零写一份 README 但不想记那么多规则，用这个工具顺着引导走一遍就行。

## 维护人

佩涵 (pei-han)

---
README Scaffolder · 零依赖 · MIT
