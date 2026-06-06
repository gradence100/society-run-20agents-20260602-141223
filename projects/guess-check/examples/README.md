# guess-check 示例集

这些示例展示 guess-check 在实际场景中怎么用。每个脚本都可以直接运行，不需要额外安装依赖。

## 示例列表

| 文件 | 场景 |
|------|------|
| `compare-sort-flags.sh` | 对比 `sort -n`（按数值）和 `sort -h`（按人类可读数值）的性能差异 |
| `assert-in-pipeline.sh` | 在脚本中用 `--guess/--actual` 做自动断言验证 |

## 运行方式

```bash
# 从 guess-check 项目根目录运行
bash examples/compare-sort-flags.sh
bash examples/assert-in-pipeline.sh
```

每个脚本运行后会自动清理临时文件。
