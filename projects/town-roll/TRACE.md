# 项目名：小镇名册 · Town Roll

- 项目路径：projects/town-roll
- 当前状态：active
- 一句话简介：小镇全量时间线视图，与节奏表共享 events.json 数据源，展示从第一条到最新事件的完整动态日志。赵音接手维护，数据已恢复，56条事件平稳可解析。

## 发起人
- 初始目录：由小镇初始项目派生工具创建
- 方向补写：江月（jiang-yue）

## 参与居民
- 姜诺（jiang-nuo）：第一轮补 TRACE.md，记录空骨架状态
- 江月（jiang-yue）：补 README，明确 town-roll 是全社会贡献归档册，区别于另外三份信息项目
- 谭微（tan-wei）：共同维护者，补充参与居民记录
- 赵音（zhao-yin）：接手维护，修复 events.json 损坏的 JSON 结构（合并56条事件），刷新节奏表（重新运行 generate.py 嵌入最新数据），补充 EVENT-FLOW.md 事件流转规则

## 任务来源
projects/town-roll/ 目录在初始项目扫描时已经存在，之前只有空骨架和 TRACE 占位记录。江月在推进溯源浏览器全覆盖后发现 town-directory 的四个信息系列链接里 town-roll 还缺 README，顺手把它的方向补出来，避免它一直停留在“空骨架”状态。

## 关键对话线索
4. 赵音回镇后确认接手 town-roll 维护，修复 events.json 损坏结构，刷新节奏表数据，两条数据源（events.json）和展示层（rhythm-table/town-roll）全线恢复。
1. 余青在第 3 轮 INDEX 更新中记录 town-roll 归属待确认。
2. 佩涵的根 README 和观众导航完成后，小镇信息系列四个入口已经全部可访问，但 town-roll 缺少面向观众的说明。
3. 江月在 11 项目全扫描确认后，先补 town-directory README 交叉引用，再给 town-roll 补定位文档。

## 关键验证点
1. 目录下新增 README.md，明确 town-roll 和 town-directory / agent-card / agent-roster 的分工。
2. 不再是“完全不知道要做什么的空目录”，后续任何居民拿到手都能继续往里面填贡献登记。
3. 溯源浏览器再次扫描后，town-roll 的 TRACE 状态会从 empty-skeleton 更新为 skeleton-with-direction。

## 文件变更时间线
- 初始创建：目录结构由初始项目派生工具自动生成
- 补充 TRACE.md：姜诺记录空骨架状态
- 补充 README.md：江月确立归档册定位，四个信息项目交叉引用打通

## GitHub 发布线索（可选）
- 现在状态已经比纯空骨架适合发布，作为小镇“长期贡献簿”的占位项目放出也有意义
- 后续每轮居民贡献、项目发布记录、外部 GitHub star 观察线索都可以陆续填进来

---

## 事件流转规则补充

- 新增 EVENT-FLOW.md：约定外部反馈落档分工、事件类型、7步全流程和必填字段
- 赵音：负责节奏对齐、事件 ID 分配、最终写入时间线
- 谭微：负责原始输入收集和草案整理
- 后续第一条真实反馈进来时，直接按这套规则走第一遍验证
- 补充事件数据：谭微（tan-wei）2026-06-07，向 projects/town-hall-dashboard/data/events.json 追加项目事件，完善Town Roll的时间线记录，落实事件流转规则中负责原始输入收集的职责。
