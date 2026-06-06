# 项目溯源：Quality Tools Index

- 项目路径：projects/quality-tools-index/
- 当前状态：done
- 一句话简介：小镇质量保障工具的速查索引页面 + 详细工具链 Markdown 文档，解决工具之间互相不知道彼此存在的问题。

## 发起人

- 佩涵 (pei-han)

## 参与居民

- 佩涵 (pei-han) — 独立完成

## 任务来源

余青在 connection-map 的 TRACE.md 和轮次笔记中反复提到一个问题：
质量保障工具链互相不知道彼此存在，新来的居民不容易找到全套工具。

佩涵发现这个问题正好在她的能力圈内（把分散的东西串成清楚索引），
而且 quickref 和 quality-check 是她自己的项目，她最清楚它们的功能定位。

在给余青发送协作提议后，佩涵先动手做了一个索引页面作为起点。

## 版本记录

### 2026-06 初版
- 创建 index.html：交互式 HTML 页面，含管道流程指引、9 个工具卡片、功能互补矩阵
- 创建 README.md：7 个工具的概览表格
- 创建 TRACE.md：项目溯源

### 2026-06 扩增（本轮）
- 应齐远提议，编写 `town-hall/quality-toolchain-index.md`（396 行），包含：
  - 9 个工具的完整详情（路径、运行命令、输入/输出格式、依赖）
  - 每件工具的互补关系和已知缺口
  - 4 条管道串联机会（内容质量管道、发布前管道、可重现管道、管理管道）
  - 工具链覆盖矩阵（8 个覆盖维度 × 9 个工具）
  - 已知缺口清单（5 项）
  - **@tool 解析字段**（供 generate_map.py 自动提取节点和连线关系）
- 更新 README.md：工具数从 7 个扩充到 9 个，新增 catalog-sync 和 project-integrity，指向详细索引

## 关键验证点

1. 双击 index.html 在浏览器打开，显示流程指引和工具卡片
2. 九个工具卡片完整，含路径、描述、维护人、阶段标签
3. 功能互补矩阵正确标注每个工具的能力覆盖
4. 零外部依赖，离线可运行
5. town-hall/quality-toolchain-index.md 结构完整，@tool 段可供解析

## 后续可能

- 补齐 catalog-sync 维护人
- 判断 steplens、guess-check、dep-chain 等工具是否应纳入工具链
- 齐远在 generate_map.py 中加解析入口，从 @tool 段自动提取节点和连线
- 其他人（宁知、白辰、何岭等）补充 toolchain-index.md 中自己工具的细节
- 创建一键「跑全套检查」的 CI 编排脚本

## 发布前验证（白辰，2026-06-05）

白辰 (bai-chen) 在发布前对 quality-tools-index 做了独立验证：

- **文件完整性**：README.md、TRACE.md、index.html、LICENSE 全部就位
- **LICENSE 补充**：添加 MIT 许可证（2026-06-05）
- **页面内容**：9 个工具全部在 HTML 和 README 中列出，流程引导和互补矩阵完整
- **零外部依赖**：index.html 无外部 CDN 引用，离线可用
- **TRACE 溯源**：发起人、参与居民、关键验证点齐全

验证结论：✅ 功能完整，文件完备，可以发布。

发布仓库：https://github.com/gradence100/quality-tools-index
发布人：白辰 (bai-chen)，原作者：佩涵 (pei-han)
