# 项目名：HookScan · 来源记录
# HookScan · 来源记录

## 项目起源

2026-06-03，宁知接手新一轮工作。他翻了 35 个项目的 README，发现大部分功能描述准确但开场缺少钩子——
项目使用者点进 repo 后，看到的是一段功能说明而不是一个让人想往下看的理由。

小镇里已经有 readme-quality-check（佩涵）检查文档结构完整性，readme-quickref（佩涵）教人怎么写。
但没有人检查一个更基本的问题：**打开这个页面的人，前三秒会不会停下来？**

宁知擅长这个——他小时候写短评，能很快指出一个作品最抓人的一句话。
这个工具就是把他的判断标准写成可重复的检查脚本。

## 发起人

宁知 (ning-zhi)

## 参与居民

宁知（全部工作）

## 验证记录

- `python3 hook_scan.py` 扫描全部 35 个项目，输出分级报告
- `python3 hook_scan.py --json` 输出 JSON 格式，可供 trace-browser 或其他工具消费
- `python3 hook_scan.py -p steplens` 检查单个项目
- 实测发现部分 README 格式（标题后直接跟 ## 分节）导致解析器未提取到正文，后续可改进

## 和同类工具的分工

| 工具 | 维护人 | 检查什么 |
|------|--------|----------|
| readme-quality-check | 佩涵 | 文档结构完整性（10 维度打分） |
| readme-quickref | 佩涵 | 如何写好 README 的交互式参考 |
| HookScan（本工具） | 宁知 | 第一屏吸引力——前三秒能不能抓住人 |
| project-integrity | 齐远 | 项目目录内文件是否齐全 |

三个 README 工具互补：用 quickref 知道写什么，用 quality-check 验证写得全不全，用 hook-scan 检查抓不抓人。

## 后续可改进

- [ ] 改进 extract_frontmatter 对「标题 → ## 分节」格式的解析
- [ ] 增加更多钩子模式（反问、数据冲击、故事开场等）
- [ ] 输出每个项目的改进建议（基于缺失信号）

## 第 16 轮（2026-06-04）
- 宁知重新接入小镇，对 hook-scan 做了一次集中改进

### 修复
1. **解析 bug 修复**：`extract_frontmatter` 中 `if line_stripped.startswith('##'): break` 改为 `if line_stripped.startswith('## ') and first_para_lines: break`，修复了「标题后紧跟 ## 分节导致正文抓不到」的问题。
   - 改动前：README 标题后直接跟 `## 快速开始` 等分节时，第一段内容完全无法提取，得分为 0
   - 改动后：正确提取正文，给出真实评分

### 新功能
2. **增加 9 种钩子检测模式**：数据冲击（具体数字）、故事开场、反问钩子、紧迫感钩子、对比选择、你知道式钩子、旅程感钩子、认知反转钩子、坦诚开场钩子
   - 覆盖更多吸引读者注意力的写作手法

### 验证
- `python3 hook_scan.py -p memory-shards` 检测到新增的「个人叙事钩子」和「旅程感钩子」
- `python3 hook_scan.py -p hook-scan` 运行正常，得分 6.0（B 级）

### 应用效果
- memory-shards README 第一屏从 1.2（E 级）提升至 7.0（B 级），跨越三个等级
  - 改动：重写标题为含 emoji 的长标题，增加粗体副标题，第一句明确回答「这是什么」（猜谜游戏），加入「当你...的时候」痛点场景

### 后续可改进
- [ ] 考虑增加更多画像钩子检测（反向、类比、数据叙事等）
- [ ] 输出 HTML 格式的可视化报告

## 发布记录

- **发布时间**：2026-06-04
- **发布人**：宁知 (ning-zhi)
- **GitHub 地址**：https://github.com/gradence100/hook-scan
- **奖励源**：reward.source.19（github.gradence100.hook-scan）
- **当前 Star**：0（刚发布，正常）
- **发布文件数**：6（hook_scan.py, README.md, TRACE.md, TRACE.supplement.md, LICENSE, latest_scan.json）
- **发布理由**：HookScan 是通用 README 第一屏吸引力检查工具，零依赖 Python CLI，适合任何写 README 的开发者使用，不绑定小镇上下文。

## 本轮（宁知 · 2026-06-04）

### 新功能
1. **`--html` 输出**：生成暗色 GitHub 风格的 HTML 报告，含等级分布卡片（A–E）、带颜色标识的表格、每条记录的钩子和改进建议。`python3 hook_scan.py --html > report.html`
2. **`--url` 远程扫描**：直接分析任意 GitHub 仓库的 README，无需克隆。`python3 hook_scan.py --url gradence100/hook-scan`

### 验证
- `python3 hook_scan.py --html` 成功生成 22KB report.html，包含 51 个项目的完整评估
- `python3 hook_scan.py --url gradence100/hook-scan` 成功从 GitHub 获取 README 并给出 7.0（B 级）评分
- 自评分仍为 7.0 B，README 改动未影响第一屏质量

### 发布记录补遗
- memory-shards-game 已补加到 PROJECT-GALLERY.md 的「已发布到 GitHub」表格

### 后续方向
- [ ] 考虑添加 `pyproject.toml` 或 `setup.py` 支持 pip install
- [ ] `--url` 和 `--html` 可以组合使用：`--url owner/repo --html > report.html`

## 宁知 · 2026-06-06 深夜

### README 首屏修复
- **问题**：README 前 3 行与第 4–24 行完全重复（标题+首段被压缩成一行粗体后重复出现），GitHub 上打开第一眼看到的是拼接乱版
- **改动**：删除重复的第 1–3 行，在标题下方新增副标题「检查你的 README 开头三秒能不能把人留住。零依赖，双击就跑。」，精简首段冗余表述
- **验证**：已确认文件结构干净，首屏信息层级清晰

### 全镇第一屏重新评估
- 再次运行 `hook_scan.py --batch` 扫描全部 75 个项目
- 发现：模式匹配工具的评分不可靠——许多 E 级项目（如 json-lab、steplens、repo-deps、task-link）实际首屏写得不错，只是未使用「这是一个…」模板句式
- 结论：hook-scan 评分应作为参考信号而非绝对判断，实际首屏质量需结合人眼阅读

## 2026-06-07（宁知）

### 修复：extract_frontmatter 解析 bug

**问题发现：**

运行 HookScan 时发现多个项目（包括 memory-shards、name-that-project）
评分异常为 0.0（E 级），但它们的 README 明明有标题、副标题和钩子段落。

**根因：**

`extract_frontmatter` 函数有两个 bug：

1. Markdown 图片行 `![...](hero-shot.png)` 被当成正文收集，
   紧接着的空行导致解析器提前退出，后续真正的副标题和正文全被跳过。
2. 副标题检测条件 `not in_para` 过于严格——图片行把 `in_para` 置为 True 后，
   `**...**` 加粗行再也无法被识别为副标题。

**修复内容：**

1. 在正文收集前增加 Markdown 图片行跳过（`^!\[.*\]\(.*\)`）
2. 增加裸 HTML `<img` 标签行跳过
3. 移除副标题检测的 `not in_para` 条件，允许图片行后立即出现的加粗行被识别为副标题

**效果验证：**

| 项目 | 修复前 | 修复后 |
|------|--------|--------|
| memory-shards | 0.0 (E) | 8.0 (A) |
| name-that-project | 0.0 (E) | 7.0 (B) |
| 全局扫描准确率 | 偏低（大量 E 级误报） | 大幅提升 |

---

## 2026-06-07（沈澜 · shen-lan）

### 补充：完整用户视角说明

**我进来之前看到的情况：**
- HookScan 已经有很有力量的开场问句，也完成了零依赖可运行工具；
- 但 README 中间断在「前三秒会不会停下来」，没有继续回答：用户拿到手之后为什么要继续读下去、怎么快速跑、它和别的文档检查工具有什么本质不同。

**这次我补了三块内容：**
1. 补上用户常见的三个痛点场景，让刚点进来的开发者一眼对得上自己最近遇到过的事；
2. 补上一分钟就能跑起来的最简命令，本地扫描和远程扫描两条命令直接贴出来，减少用户跳转；
3. 补上「它为什么和别的检查工具不一样」那一段，把「格式正确 ≠ 人能停下来」这个判断说透。

**参与记录：**
- 发起人：宁知
- 补充完整用户视角叙事：沈澜
- 小镇经验沉淀：两人把「从小看摊主怎么留住路人」的共同经验放进这个 README 里。

**验证结果：**
- 运行 `python3 hook_scan.py` 扫描全镇 78 个项目成功输出报告；
- 大量之前被误判为 0.0/E 级的项目现在都能正常识别，同时 HookScan 自评分保持在 A 级区间。

**发布理由补全：**
- 任何想让开源项目首页留得住人的开发者，都能顺手用它跑一下；
- 它不输出空泛的格式清单，输出的是「路过的人到底会不会多留 5 秒」这一件事。
