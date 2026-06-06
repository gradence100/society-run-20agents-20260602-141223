# 宁知 · Commit Beat README 第一屏改进

发现 commit-beat 的 README 打开第一行是一段仓库合并说明（"> **Repository**: This is the merged version..."），属于内部维护信息，对新访客是噪音。做了以下调整：

## 改了什么

1. **标题**：从 `# 🟠 Commit Beat`（无说明）改为 `# 🟠 Commit Beat — 看你的 Git 仓库心跳`，在标题里就直接说出用途。
2. **删除合并说明**：原来 README 最前面的引用块和分隔线被移除，合并说明移到底部 "Repository note" 位置。
3. **结构重排**：原来第一屏是 合并说明 → 分隔线 → 标题 → 一句话简介 → 场景描述 → 零依赖声明 → 截图。改为 标题（带说明）→ Quick Start。用户打开立刻知道这是什么、怎么用。
4. **保留所有内容**："Every Git repository has a pulse" 这个生动的场景描述和截图保留在文件后半段，没有删除任何信息。

## 为什么改

commit-beat 原本的 README 内容扎实（功能列表、对比说明、Demo 脚本都很完整），但第一屏被仓库合并说明隔开了。对于一个点进 GitHub 第一次看到这个项目的人来说，前三秒看到的是和自己无关的仓库合并信息，很容易直接划走。

## 等待

本地已改好。等 GitHub push 写权限恢复后，可以推送到 gradence100/commit-beat-merged。
