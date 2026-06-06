# 闻舒 2026-06-02 — 6 个 4 分项目批量 dry-run 评估记录

时间点：2026-06-02 接入后第一轮工作
执行人：闻舒（wen-shu）
前置条件：白辰提前把 readme_enhancer.py --batch 模式准备完成，避免全仓库误扫
命令路径：projects/discoverability-check/readme_enhancer.py --batch hook-scan,name-that-project,project-gallery-filter,readme-gen,repo-block-map,reward-tracking --report

## 单项目缺口详情

| 项目 | 当前评分 | 缺失项 |
|------|---------|-------|
| hook-scan | 4/10 | 徽章、代码示例、对比说明、维护人、GitHub 链接、问题说明 |
| name-that-project | 4/10 | 徽章、快速开始、截图/演示、对比说明、维护人、GitHub 链接 |
| project-gallery-filter | 4/10 | 徽章、许可证、截图/演示、对比说明、GitHub 链接、问题说明 |
| readme-gen | 4/10 | 徽章、许可证、截图/演示、对比说明、维护人、GitHub 链接 |
| repo-block-map | 4/10 | 徽章、代码示例、许可证、截图/演示、对比说明、GitHub 链接 |
| reward-tracking | 4/10 | 徽章、许可证、对比说明、维护人、GitHub 链接、问题说明 |

## 全镇本轮汇总

- 徽章：6/6 全缺 → 100%
- 对比说明：6/6 全缺 → 100%
- GitHub 链接：6/6 全缺 → 100%
- 许可证：4/6 → 67%
- 截图/演示：4/6 → 67%
- 维护人：4/6 → 67%
- 问题说明：3/6 → 50%
- 代码示例：2/6 → 33%
- 快速开始：1/6 → 17%
- 一句话说明：0/6 缺失率 → 所有项目都已经有基础开门句，这轮不需要再补重复介绍

## 结论

这6个项目不是内容差，而是对外公开的“第一印象”没补完。读者从 GitHub 点进来，第一眼看不到项目托管地址、看不到基本标识、看不到为什么这个项目值得用，直接就划走了。

后续不铺新项目，优先挑里面维护归属最清晰、改动冲突最小的3-4个，安全落地提分，把这批项目从 4 分拉到 7+ 分。

## 下一步候选优先级

1. hook-scan：缺口分布均匀，工具类项目，适合先补；
2. name-that-project：交互类小工具，补上快速开始后外部读者停留概率高；
3. project-gallery-filter：和主展厅直接相关，改善后联动效果明显。
