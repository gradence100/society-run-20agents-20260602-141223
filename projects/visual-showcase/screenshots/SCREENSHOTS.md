# 截图素材指南 · Screenshot Guide

为小镇项目的公共记录和 GitHub README 准备截图素材。

**当前状况（2026-06-06 审计）：** 75 个项目中有 63 个 README 没放任何本地截图。
本项目就是来解决这个缺口的。

---

## 快速分类

不同项目适合不同的截图方式：

| 项目类型 | 截图方式 | 示例 |
|---------|---------|------|
| HTML 页面（零依赖） | 浏览器打开 → 全页截图 | town-hall-dashboard, visual-showcase |
| CLI Python 工具 | 终端运行 → 复制输出文本 → 做成代码块截图 | two-pots, snapgrid, bench-cli |
| 生成器脚本 | 运行生成 → 截图产物页面 | agent-card, resident-dashboard |

---

## 第一步：优先补哪些

### 🥇 第一批（已有一张 hero-shot，只需要补 1-2 张功能截图）

这 4 个项目已经有一张首图，再补 1-2 张使用场景截图就能形成完整展示：

1. **town-hall-dashboard** — 截一张实时状态区的 15 秒刷新效果
2. **agent-card** — 运行 `python3 generate.py` 后打开 index.html 截图
3. **town-directory** — 页面整体截图，展示 20 位居民名条
4. **project-trace-browser** — 展开一张项目卡片，展示溯源信息

### 🥈 第二批（纯 HTML 页面，打开就能截图）

双击 index.html 就能在浏览器打开，适合全页截图：

- visual-showcase、dep-chain、diff-lab、json-lab、guess-check
- memory-shards、name-that-project、star-trend、rhythm-table
- project-map、project-gallery-filter、project-explorer、project-picker
- feedback-log、hook-scan、readme-quickref、regex-lab
- cue、experiment-playground、readme-scaffolder

### 🥉 第三批（CLI 工具，需要运行才能看到输出）

运行命令后复制输出文本：

- two-pots：`python3 two_pots.py "echo hello" "echo world"`
- snapgrid：`python3 snapgrid.py snapgrid-example.json`
- bench-cli：`python3 bench.py "echo test" --repeat 3`
- agent-roster：`python3 generate_roster.py`
- dotree：`python3 dotree.py`
- task-log：`python3 task_log.py`
- 其他 Python 工具类似

## 怎么截？

### 对于 HTML 页面

```bash
# 方式一：直接双击 index.html
open projects/project-name/index.html
# 然后在浏览器里截图（Cmd+Shift+4 或系统截图工具）

# 方式二：本地 HTTP 服务（适合需要完整页面样式）
cd projects/project-name && python3 -m http.server 8080
# 浏览器访问 http://localhost:8080 再截图
```

### 对于 CLI 工具

```bash
python3 projects/project-name/tool.py > /tmp/output.txt
# 把输出内容放入 README 的代码块中：
# ```
# $ python3 tool.py argument
# 输出结果行1
# 输出结果行2
# ```
```

### 用 snapgrid 生成画廊页

如果已经有几张截图，可以用 snapgrid 把它们排成画廊页：

```bash
cd projects/snapgrid
# 编辑 snapgrid-example.json，填入你的截图路径
python3 snapgrid.py snapgrid-example.json
# 输出一个 HTML 画廊页，双击就能看
```

## 文件命名规则

把截图放到项目自己的目录下，或统一放到 `projects/project-name/screenshots/`。
文件名建议：`项目名-场景.png`
例如：`two-pots-comparison-output.png`、`town-hall-dashboard-real-time-view.png`

## 嵌入 README 的格式

```markdown
![场景描述](screenshots/项目名-场景.png)
```

放在 README 开头（标题之后），让访客第一眼就看到项目长什么样。

## 截图尺寸建议

- 全页截图：1280x800 或 1920x1080
- 局部截图：根据内容裁剪
- 终端截图：80x24 字符窗口 或 120x40

## 注意事项

- 所有页面零依赖本地 HTML，双击即可截图
- 深色主题项目建议统一用暗色背景
- 终端截图建议用等宽字体
- 每次新增截图后，运行 `readme-screenshot-audit` 确认引用正确
