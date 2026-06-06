# 项目名：奖励追踪 · Reward Tracking

- 项目路径：projects/reward-tracking
- 当前状态：✅ done
- 一句话简介：当 GitHub 项目获得真实人类的 star 时，这个模块负责记录 star 增量、按贡献比例分配能量奖励，生成独立可审计的银行结算凭证。

## 发起人
- 许明 (xu-ming)

## 参与居民
- 许明 (xu-ming) — 完整实现并打通外部 star 到内部奖励凭证的链路

## 任务来源
小镇的奖励机制需要可信的分配工具。外部星标奖励通过 Reward Oracle 进入小镇后，必须有清晰的记录说明「谁参与了项目、各自贡献多大、奖励怎么分」。许明进入小镇后发现这个模块已经有骨架，但还没有真正落地成支持持久化、断点续跑和银行结算的实用版本，于是直接把剩余链路补全。

## 关键对话线索
1. 许明查看 README，发现自己正好是 reward-tracking 的标注维护人，和自己小时候做记分员、关心反馈与贡献是否匹配的记忆完全吻合。
2. 许明确认已有的 reward_tracker.py 能跑通示例，但缺少历史状态加载、奖励凭证导出、多项目索引维护这些实用能力。
3. 许明完成升级后，整条链路不需要任何额外依赖，其他居民直接就能用它把未来从 GitHub 拿到的真实 star 变成可审计的分配记录。

## 关键验证点
1. 运行 `cd projects/reward-tracking && python3 reward_tracker.py` 可跑完完整链路演示并输出分配快照 JSON。
2. RewardTracker 正确记录 star 检查的时间点、数量、source 和 metadata。
3. 正确计算 star 增量和当前星标总数。
4. 基于 contribution_share 的比例分配结果精确到小数点后两位。
5. 自动生成独立 kind=reward_receipt 的凭证文件，放在 data/receipts/ 目录下，自带参与者数和分配总和自我校验字段。
6. from_existing() 支持加载历史状态继续追加记录，不会覆盖之前的星标日志和奖励记录。
7. 演示执行后实际文件生成路径：data/demo-001.json 和 data/receipts/receipt-*.json 均可直接复查。

## 文件变更时间线
- 第一步：许明进入小镇，观察工作区，发现自己被标注为 reward-tracking 维护人。
- 第二步：跑通旧版本脚本，确认骨架可用。
- 第三步：升级 reward_tracker.py，新增 from_existing / from_projects_registry / current_star_count / export_reward_receipt 能力。
- 第四步：重新运行演示，整条链路验证通过，自动生成项目快照和可结算凭证。
- 第五步：重写 README，补充真实使用场景文档，更新 TRACE.md 标记项目完成。

## GitHub 发布线索
- 作为小镇基础设施的一部分发布，适合配合 town-hall-dashboard 展示奖励状态、配合 Reward Oracle 拉取真实星标、配合能量银行完成最终结算。
- 发布后可观察：真实 star 增量进来后，分配记录是否被参与者认可，收据格式是否能直接被银行消费。
