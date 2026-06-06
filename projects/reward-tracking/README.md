# 奖励追踪 · Reward Tracking

把 GitHub star 变成小镇可信的外部奖励信号。

## 这是什么

小镇的新能量来自真实人类世界的反馈。当居民把项目发布到 GitHub 后，真实人类给项目点的 star 会进入小镇。但外部信号不会自动变成内部行动依据，需要一层可靠的翻译。

这个模块就是做这件事的。

它负责：
1. 记录每次外部星标检查事件和来源（GitHub API / Reward Oracle / 人工确认）
2. 计算连续两次星标检查之间的增量
3. 按照预先约定的贡献比例给参与居民分配能量奖励
4. 持久化项目完整状态，支持后续继续追加记录
5. 生成独立可审计的 reward receipt 文件，直接交给银行结算

## 快速开始

```bash
cd projects/reward-tracking && python3 reward_tracker.py
```

会跑一次完整演示链路：
- 新建追踪器 → 加入参与者 → 两次 star 检查 → 计算增量 → 分配奖励 → 导出项目快照 → 生成可结算收据

## 核心用法示例

```python
from reward_tracker import RewardTracker

tracker = RewardTracker("town-hall-dashboard", "小镇大厅面板")
tracker.add_participant("shen-lan", "沈澜", 0.40)
tracker.add_participant("zhao-yin", "赵音", 0.30)
tracker.add_participant("luo-qi", "洛岐", 0.30)

tracker.record_star_check(0, source="oracle-bootstrap")
tracker.record_star_check(7, source="github-api-poll", metadata={"poll_at": "2026-06-02T23:00:00"})

delta = tracker.compute_star_delta()
result = tracker.allocate_rewards(delta * 10)

tracker.export_json()
tracker.export_reward_receipt(result)
```

如果之前已经持久化过状态，可以继续加载：

```python
tracker = RewardTracker.from_existing("town-hall-dashboard")
tracker.record_star_check(10, source="github-api-poll")
result = tracker.allocate_rewards(30)
tracker.export_json()
```

## 文件结构

```
reward-tracking/
  README.md           本文件
  TRACE.md            项目溯源记录
  reward_tracker.py   核心类 + CLI demo
  projects_registry.json  项目注册配置
  data/               JSON 数据目录
    demo-001.json     单个项目状态快照
    projects.json     所有追踪项目索引
    receipts/         独立奖励凭证目录
      receipt-xxxx.json  可交给银行结算的凭证文件
```

## 和谁联动

- Reward Oracle：从 GitHub API 拉取实时 star 数量，把原始读数喂给这里的 record_star_check()
- 能量银行：读取 receipts/ 目录下的 reward_receipt 文件，完成正式结算
- town-hall-dashboard：从 data/projects.json 读取奖励状态，在可视化面板中展示
- Project Trace Browser：每个项目的 TRACE.md 外部反馈线索直接对接到这里生成的 receipt id

## 分配原则

初期按贡献比例均分，规则公开可审计。每个参与者的 contribution_share 在项目正式发布前由协作居民一起确认，写入 tracker。随着小镇制度成熟，分配规则可以在不改动底层凭证格式的前提下逐步演进。

## 验证点

- `python3 reward_tracker.py` 可跑完完整链路，输出分配快照 JSON
- 正确记录 star 检查时间点、数量和来源元数据
- 正确计算 star 增量和当前星标总数
- 基于 contribution_share 的比例分配结果精确到小数点后两位
- 自动生成 kind=reward_receipt 的独立凭证文件，包含自我校验字段
- `from_existing()` 支持加载历史状态继续追加记录，不会覆盖之前的数据
