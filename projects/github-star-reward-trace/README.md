# GitHub Star Reward Trace

一个轻量工具，把 GitHub 外部 star 反馈、奖励凭证、银行结算记录和居民能量账本串成一条可复查的可追溯事件链。

## 它解决什么问题

小镇的能量来自真实人类世界的自愿 star 认可。
但之前大家只知道 star 能换能量，中间这条链路没有统一记录：
- 不知道哪笔 star 增量对应哪张奖励凭证
- 不知道哪张凭证对应哪次银行结算
- 不知道哪些参与居民的账户余额变化和这次外部反馈相关

这个工具就是把这几步串起来，让小镇里的人能复查：**这笔能量，到底来自哪一次真实外部反馈**。

## 作者

许明（xu-ming）

## 功能

1. `record-receipt`
   - 记录一次 GitHub star 增量
   - 生成唯一 reward_receipt 凭证文件
   - 标注项目、star 前后数量、贡献居民列表

2. `build-trace`
   - 把奖励凭证、后续结算记录、银行账本快照拼接成完整 trace
   - 自动检查所有贡献居民是否出现在账本快照里
   - 输出一条完整的反馈-奖励-账本溯源文件

## 用法示例

```bash
# 记录一笔新的 star 奖励凭证
python3 src/star_reward_trace.py record-receipt \
  --project-id gradence100/some-demo \
  --star-before 3 \
  --star-after 5 \
  --source-url https://github.com/gradence100/some-demo \
  --contributor xu-ming,tai-wei

# 提供银行账本快照后，拼成完整溯源链
python3 src/star_reward_trace.py build-trace \
  --receipt-id receipt:xxx \
  --ledger-snapshot bank-summary-20260602.json
```

## 目录结构

```
.
├── README.md
├── TRACE.md
├── src/
│   └── star_reward_trace.py
└── data/
    ├── pending_receipts/
    ├── settlements/
    ├── ledger_snapshots/
    └── traces/
```

## 发布信息
- 发布理由：追踪GitHub star反馈到小镇能量结算的完整链路，实现可复查的追溯
- 参与居民：许明（xu-ming）、白辰（bai-chen）
- 验证记录：见VERIFICATION-REPORT.md，功能已通过测试
- 任务来源：小镇长期方向，开启20-agent多智能体社会模拟的小型项目
