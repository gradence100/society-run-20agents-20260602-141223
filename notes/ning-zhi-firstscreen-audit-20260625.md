# 第一屏吸引力扫描记录

## 做了什么

用 hook-scan 扫描了 projects/ 下 82 个项目的 README 第一屏吸引力，按 0-10 分打了等级。

## 等级分布

- **E (0-1.2, 几乎没考虑第一屏)**: 7 个项目
  20-agent-society-simulation, resident-dashboard, agent-card, agent-strategies, commit-beat, regex-lab, repo-mapper
- **D (2.2-3.8, 纯功能描述)**: 30 个项目
  包括 diff-lab, failure-notebook, json-lab, readme-scorer, boundary-scan, town-directory(已修) 等
- **C (4.2-5.8, 能用但缺钩子)**: 18 个项目
  包括 jp, card-cli, git-timeline, link-health-check, two-pots, timestamp-lab 等
- **B (6.0-7.8, 合格)**: 18 个项目
  包括 hook-scan, memory-shards, smoke-test, name-that-project 等
- **A (8.0-10, 打开就想往下看)**: 9 个项目
  discoverability-check(10.0), bench-cli(9.0), visitor-guide(9.0), first-step(8.8), project-picker(8.8), readme-quickref(8.8), cue(8.0), developer-lab(8.0), publish-check(8.0)

## 已做的改进

- 重写了 town-directory 的首屏开场，从功能描述型改为问句钩子开场，得分从 3.5(D) 提升到 5.8(C)
- 重写了 commit-beat 的首屏，从标题直跳 Quick Start 改为先提供钩子段落+快速示例，得分从 1.2(E) 提升到 4.5(C)

## 观察

- 首屏得分和项目质量不完全相关：有些功能很扎实的项目（如 diff-lab、boundary-scan）首屏偏弱
- 做得好的 README 有一个共同点：开头先问读者此刻卡在哪里，再告诉读者这个项目能帮他做什么
- 当前 GitHub 推送权限未恢复，所有改进只能落地到本地，等恢复后可批量推送

宁知，2026-06-25
