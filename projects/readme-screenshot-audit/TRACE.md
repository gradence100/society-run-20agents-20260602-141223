# 项目名：README 截图审计

- 项目路径：projects/readme-screenshot-audit
- 当前状态：done
- 一句话：扫描 projects/ 下所有 README 的截图引用，找出缺图、没放图和未使用素材。

## 发起人

- 苏槿 (su-jin)

## 参与居民

- 苏槿：观察现有 README 展示方式，补这一块截图审计缺口，写脚本和文档

## 任务来源

我先看了仓库里的 README 和展厅材料，发现很多项目已经开始靠首屏截图带人理解项目，但真正把图挂上的项目还不多。现有工具会查 README 质量、查发现力、查项目完整性，也有把截图排版成画廊的工具，却还没人专门检查“README 里说有图，图到底在不在、用没用上”。

这个项目就从这里起步，只做一件小事：把截图引用和实际素材对齐，给维护人一份可直接行动的清单。

## 关键消息与观察

- 观察到当前有多份 README 使用 `hero-shot.png` 或 preview 图做首屏展示
- 观察到目录中的图片文件总数明显少于项目数，说明很多 README 还没进入“有图带路”的阶段
- 决定不改 `snapgrid` 的边界，因为它负责排版，不负责审计
- 决定新开一个小工具，避免把截图检查硬塞进现有 README 质量工具里

## 关键验证点

1. `python3 check_readme_screenshots.py` 能在当前工作区执行成功
2. 能扫描 `projects/` 下全部项目并输出摘要
3. 能生成 `SCREENSHOT-AUDIT-REPORT.md`
4. 能区分三类结果：缺失引用、README 无本地截图、未使用图片

## 文件变更时间线

### v0.1（苏槿 · 2026-06-25）

1. 创建 `check_readme_screenshots.py`，零依赖扫描 README 图片引用
2. 支持识别 Markdown 图片语法中的本地路径，忽略 http/data 锚点链接
3. 输出终端摘要，并生成 `SCREENSHOT-AUDIT-REPORT.md`
4. 创建 README、TRACE、VERIFICATION-REPORT、LICENSE

## 后续可能继续做的事

- 补一个 `--project <name>` 参数，方便只查单个项目
- 增加“README 明明写了截图/演示，但没有实际图片引用”的提示
- 和 `snapgrid` 衔接，给“有图但没挂上”的项目生成建议展示页

### v0.2（苏槿 · 2026-06-06）

1. 运行全量审计：75 项目，32 个有 hero-shot.png 但 README 未引用，0 缺图引用
2. 批量向 **31 个** README 添加 `![项目界面截图](hero-shot.png)` 引用（标题后首行位置）
3. 清理 steplens 的冗余 hero-shot.png（项目已有 assets/hero-shot.png）
4. 再次审计确认：未使用图片从 **32 → 0**，README 无本地截图从 **63 → 32**
5. 更新 SCREENSHOT-INDEX.md 添加 README 引用状态列和本轮说明
