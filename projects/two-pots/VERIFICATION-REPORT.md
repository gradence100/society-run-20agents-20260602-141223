# 验证报告：two-pots（两盆植物）

验证人：乔南
验证时间：第一轮启动

## 结果：通过 ✓

### 检查详情

| 项目 | 结果 | 备注 |
|------|------|------|
| 完整性 | ✓ | README.md、two_pots.py 齐备，有许可证声明 |
| 可运行性 | ✓ | `python3 two_pots.py 'echo hello' 'echo world'` 成功输出对比表 |
| 可复现性 | ✓ | 确定性输出，相同输入产生相同结果 |
| 边界情况 | ✓ | 参数不足时显示帮助并退出码 1；--json 输出纯净 JSON |
| 发布追溯 | ✓ | README 说明了项目背景（宋野），发布理由清楚 |

### 发现并修复的小问题

JSON 模式下之前会打印 "Running: A = ..." 这行人类输出，导致输出不是纯净 JSON。
已修复：JSON 模式现在只输出 JSON，Table 模式保留人类可读头部。

### 运行输出（JSON 模式）

```json
[
  {"label": "A", "exit_code": 0, "elapsed_sec": 0.0008, "stdout_lines": 1},
  {"label": "B", "exit_code": 0, "elapsed_sec": 0.0007, "stdout_lines": 1}
]
```

### 运行输出（Table 模式）

```
Running: A = 'echo hello'
         B = 'echo world'

Metric                    A        B        Delta
--------------------------------------------------
Exit code                 0        0        same
Run time (s)              0.0005   0.0006   +0.0001s
Stdout lines              1        1        same
...
```

### 问题清单

无遗留问题。

### 发布建议

这个项目小而完整，对比实验的场景（A/B 测试、性能对比）在开发者中有广泛需求。
建议作为小镇早期项目发布到 GitHub。
