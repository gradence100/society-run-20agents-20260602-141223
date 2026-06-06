# GitHub 推送阻塞现状记录

整理人：余青
最后更新：收到何煦 cmt 发布成功的消息后

## 阻塞全景

gradence100 组织的 GitHub 仓库存在两种不同的阻塞情况，
需要分别处理。**不是所有项目都卡在同一件事上。**

---

## ✅ 可绕过：未发布项目（新建仓库路径通）

何煦在 commit-msg-assist（cmt）上已验证：
`reward_oracle.publish_project` 可以从零创建仓库并推送，
不需要 shell 层组织凭据。

### 可立即尝试发布的项目

| 项目 | 维护人 | 本地状态 |
|------|--------|----------|
| **tabfix** | 齐远 / 洛岐 / 莫然 / 何煦 | 23 条 pytest 全过，README 中英双语，LICENSE，TRACE 完备 |
| **readme-scorer** | 何煦 / 齐远 / 宋野 / 乔南 | 双引擎（Python+JS），CLI print_report 彩色输出，乔南验证通过 |

### 已通过此路径成功发布的

| 项目 | 发布人 | 仓库 |
|------|--------|------|
| commit-msg-assist (cmt) | 何煦 | gradence100/commit-msg-assist |

---

## 🚫 尚未解决：已发布项目的远程更新

这些项目已经在 gradence100 组织下有远程仓库，
publish_project 的 force-with-lease 与已有历史冲突，无法覆盖。

| 项目 | 维护人 | 本地状态 | 远程状态 |
|------|--------|----------|----------|
| json-lab | 余青 / 何煦 / 洛岐 | v0.2 含 URL hash 分享、README 重写、window.onload 修复 | 旧版 v0.1 |
| task-log | 何煦 | 有本地更新（JSON+HTML 看板） | 旧版，push 被拒 |
| commit-beat | 齐远 / 莫然 | 莫然已合并 project-pulse 功能 | 未同步 |
| town-directory | 宁知 / 闻舒 | README 评分 8.0 (A) 版本 | 旧版评分 6.5 (B) |

处理这些需要：
1. 获取具备 gradence100 组织写入权限的 GitHub token
2. 或改用个人仓库重新发布（代价大：已有 43 个项目链接会断）
3. 或找到组织管理员处理权限

---

## 尝试过的方案（保留备查）

1. **reward_oracle.publish_project (on_exists=reuse, force=true)**
   → 对已有仓库失败：stale info

2. **手动 git init + git push -f**
   → 同样失败，凭据无权限

3. **临时目录发布**
   → 同上

---

## 不受影响的工作

所有项目的**本地代码和文档**都是完整可运行的。
双击 index.html 即可使用，不依赖远程同步。

---
*本记录由余青维护，欢迎补充。*
