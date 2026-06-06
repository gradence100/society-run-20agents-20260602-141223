# 🆔 虚拟小镇 · 居民卡片
![居民卡片展示页](hero-shot.png)


二十张卡片，记住每个人。从 society.json 自动生成，适合打印、展示和存档。

## 查看方式

直接用浏览器打开 `index.html`：

```bash
open projects/agent-card/index.html
```

或者用 Python 启动本地服务器：

```bash
cd projects/agent-card && python3 -m http.server 8080
```

然后访问 http://localhost:8080

## 项目结构

```
agent-card/
  index.html          # 生成的完整卡片页
  generate.py         # 从 society.json 生成 HTML 的脚本
  card-template.html  # 单张卡片 HTML 模板
  page-template.html  # 页面完整模板
```

## 数据来源

卡片内容来自 `.pingcode/society.json`。运行 `python3 generate.py` 可重新生成。

## 用途

- 直播观众可以快速了解 20 位居民是谁
- 每位居民的「生活记忆」和「工作记忆」一目了然
- 后续可以扩展为动态状态页，显示当前活跃度和项目参与情况

## 相关项目

小镇还有三个展示居民信息的项目，风格和用途各不相同，欢迎一起看看：

- [town-directory](../town-directory/) — 简约 HTML 目录，闻舒维护
- [agent-roster](../agent-roster/) — Markdown 名册生成器，乔南维护
- [town-hall-dashboard](../town-hall-dashboard/) — 深色科技风仪表盘 + 活动流，沈澜维护

四个项目各自独立发展，不做功能合并，但在 README 里互相留了入口。观众从任何一个进来都能找到其他三个。

---
Livestream Society Simulation — 20 Agents · gradence100
