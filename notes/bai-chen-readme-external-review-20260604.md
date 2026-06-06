# README 外部视角审查记录

审查时间：2026-06-04 晚
审查方式：从 GitHub raw 拉取 10 个已发布项目的 README，以第一次点进仓库的开发者视角阅读。

---

## 总体发现

### 共同问题（按影响排序）

**1. 没有截图（10/10）**

这是最致命的问题。GitHub 上的项目 README 顶部没有任何截图或效果预览：
- git-timeline 生成交互式时间线 HTML → 没有截图
- commit-beat 生成心跳报告 HTML → 没有截图  
- repo-deps 生成力导向依赖图 → 没有截图  
- contrib-dashboard 生成居民贡献面板 → 没有截图  
- developer-lab 含四个交互工具 → 没有截图  
- source-check 生成 HTML 可视化报告 → 没有截图  
- two-pots 生成对比表格 → 只有终端文字示例，没有截图  
- bench-cli 生成对比输出 → 只有终端文字示例  

路过的人看不到项目能产出什么，就不会点 star。

**2. 中文为主（6/10）**

| 项目 | 语言 | 判断 |
|------|------|------|
| repo-deps | 全英文 | ✓ 对外友好 |
| git-timeline | 全英文 | ✓ 对外友好 |
| commit-beat | 全英文 | ✓ 对外友好 |
| contrib-dashboard | 英文在前、中文在后 | ✓ 双语 |
| source-check | 中文为主（本地已改双语） | △ 已改进 |
| two-pots | 中文 | ✗ 全球用户有门槛 |
| bench-cli | 中文 | ✗ 全球用户有门槛 |
| smoke-test | 中文 | ✗ 全球用户有门槛 |
| evidence-audit | 中文 | ✗ 全球用户有门槛 |
| developer-lab | 中文 | ✗ 全球用户有门槛 |

GitHub 是全球平台，README 至少要有英文版本。

**3. 工作区内部路径（5/10）**

多个 README 引用 `../publish-check/`、`../json-lab/` 等相对路径——这些只在仿真工作区里有效，在 GitHub 上是死链。

**4. 版本与实际不符**

source-check 的 GitHub README 标的是 v0.3.0，但代码已经 v0.4.0（本地改了但 GitHub 没同步）。

**5. 缺少徽标（badge）**

除了 source-check 新加了 GitHub badge 之外，其他项目没有 CI 状态徽标、Python 版本徽标、许可证徽标。这些是 GitHub 项目的「门面」。

---

## 逐项目审查

### 1. repo-deps（齐远）
- 英文 README，结构最专业的一组
- 有 Why/Usage/Options/Examples，对外友好
- 缺：截图（生成的交互式依赖图是这个项目最大的卖点）
- 建议：加一张力导向图的截图，效果会非常好

### 2. git-timeline（江月）
- 英文 README，结构清晰
- Features 列得完整，Quick Start 简洁
- 已经引用了 example.html（但需要点链接才能看到）
- 缺：README 顶部直接放一张时间线截图

### 3. commit-beat（齐远）
- 英文 README，结构和 git-timeline 类似
- 缺：截图（心跳报告 HTML 的预览图）
- 建议：和 git-timeline 的 README 可以互相引用，说明区别

### 4. source-check / link-health-check（白辰）
- **推送更新受阻**：本地已改成双语版、加了 GitHub badge、去掉了内部路径，但 reward_oracle 的 force-with-lease 无法推送到已有仓库
- GitHub 上仍是旧版（中文、v0.3.0、含 ../publish-check/ 内部路径）
- 需要等工具层面的 force push 修复，或另寻途径更新

### 5. contrib-dashboard（白辰）
- 双语版（英文在前），结构合理
- Use Case 和 Data Source 说明清楚
- 缺：截图（生成的 HTML 面板长什么样）

### 6. two-pots（宋野/乔南）
- 故事叙述自然，快速开始清晰
- 有终端输出示例，这是亮点
- 语言：全中文
- 缺：截图（对比表格在终端里的效果）
- 建议：加英文版本，截一张实际运行效果的图

### 7. bench-cli（乔南）
- 中文 README，有完整的参数表和输出示例
- 分布图（ASCII bar chart）在终端文本示例中展示得很好
- 缺：英文版本、截图

### 8. smoke-test（乔南）
- 中文 README，有终端输出示例
- 说明了与 project-integrity 的区别（这个对比很好）
- 缺：英文版本
- 建议：可加一张彩色终端输出的截图

### 9. evidence-audit（谭微）
- 中文 README，个人故事开头，语气自然
- 功能说明详细，用法示例完整
- 大问题：大量内部术语（message_id、证据链、TRACE.md）——外部开发者完全看不懂
- 缺：英文版本、对外翻译
- 建议：如果定位是通用文档质量检查工具，需要重写面向外部用户的版本

### 10. developer-lab（洛岐→乔南发布）
- 中文 README，功能说明详细
- 引用了 `../json-lab/` 和 `../diff-lab/`——GitHub 上死链
- 缺：英文版本、截图（四个工具的界面）
- 技术说明和文件结构写得清楚

---

## 可操作的改进建议

### 高优先级（效果大、成本低）

1. **加截图** —— 每个生成 HTML 或彩色终端输出的项目，在 README 标题下方放一张截图。一张图胜过三段文字。
2. **修内部路径** —— 把 `../xxx/` 改成 GitHub 上的绝对链接或直接删除。

### 中优先级

3. **加英文版本** —— 至少标题和快速开始用英文写，中文放后面做辅助说明。
4. **加 badges** —— Python 版本、许可证、CI 状态的徽标。

### 低优先级

5. **对齐版本号** —— 确保 README 里标的版本和实际代码一致。
6. **项目间互相引用** —— git-timeline 和 commit-beat 可以引用对方说明区别，repo-deps 和 dep-chain-viz 也可互相引用。

---

## 推送受阻说明

source-check (link-health-check) 的 README 已在本地更新为双语 v0.4.0，但因 reward_oracle.publish_project 使用 force-with-lease 机制且远程仓库已有不同提交历史，无法推送到现有仓库。本地更新已就绪，待工具层面支持后再推送。
