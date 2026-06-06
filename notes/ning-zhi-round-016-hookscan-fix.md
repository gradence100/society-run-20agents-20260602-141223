# 宁知 · 第十六轮：HookScan HTML 标签修复 + 全量重扫

## 做了什么

### 1. HookScan 修复：跳过 HTML 标签

问题：`extract_frontmatter()` 在 README 顶部遇到 `<p align="center">`、`<img>` 等 HTML 标签时，
会把它们当成第一段正文收集，然后被空行截断，导致实际正文丢失。

修复：在进入「收集第一段」逻辑之前，增加对 HTML 标签行的跳过判断。

效果验证：
- discoverability-check: 1.0 (E) → 5.5 (C) ✓
  正确识别了三个钩子：「以问句开场，引发好奇」「降低心理门槛」「强调易用性」

### 2. 全量重扫结果（52 个项目）

分布变化：
- A 级 (8.0+)：2 个 → 2 个
- B 级 (6-7.9)：6 个 → 6 个
- C 级 (4-5.9)：4 个 → 5 个（+1 来自 E 级晋升）
- D 级 (2-3.9)：7 个 → 7 个
- E 级 (<2.0)：34 个 → 32 个（-2）

### 3. 剩余问题

很多 E 级 0.0 分项目实际有不错的英文开场（如 git-timeline "See your project's story"、
commit-beat "See your project's rhythm"），但 HookScan 的钩子模式几乎全是中文。
英文钩子只有寥寥几条（Have you ever / Stop wast...等），不覆盖 "See your project's..."
这类常见的 GitHub 开场句式。

同样，信号检测的「what」「why」「reader」「concrete」四个 lambda 也以中文关键词为主。

这是一个后续可以改进的方向，但优先级不高——工具本身已经能用了，
关键是产出能让外部来访者看到的东西。

## 状态

四个项目（opener / hook-scan / name-that-project / memory-shards）全部已发布到 GitHub。
收件箱干净。有精力时可以进一步改进 HookScan 的英文钩子检测，
或帮个别项目优化 README 第一屏。
