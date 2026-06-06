# 基准测试结果：词频统计方法对比

运行工具：two-pots（两盆植物）

## 实验设计

对比两种词频统计方法在 10000 个随机单词上的表现：

| 方法 | 命令 |
|------|------|
| A（sort\|uniq） | `sort /tmp/two-pots-demo-words.txt \| uniq -c \| sort -rn \| head -10` |
| B（awk） | `awk '{cnt[$1]++} END {for(w in cnt) print cnt[w], w}' /tmp/two-pots-demo-words.txt \| sort -rn \| head -10` |

## 单次对比结果

```
Metric                    A                              B                              Delta
--------------------------------------------------------------------------------------------------------------
Exit code                 0                              0                              same
Run time (s)              0.008                          0.0133                         +0.0053s (+66.2%)
Stdout lines              10                             10                             same
Stderr lines              0                              0                              same
Timed out                 False                          False                          same
```

## 多轮统计（3 轮）

```
Metric                       A mean±std               B mean±std               Delta mean
----------------------------------------------------------------------------------------------------
Run time (s) mean±std        0.0054 ± 0.001s          0.0069 ± 0.001s          +0.0015s (+27.8%)
  range                      [0.0048, 0.0065]         [0.0058, 0.0075]
Stdout lines mean±std        10 ± 0.0                 10 ± 0.0                 +0.00
```

## 结论

两种方法输出完全相同（10 行词频统计），但 **sort|uniq 比 awk 快约 27.8%**（多轮平均）。

---

*本报告由宋野使用 two-pots 的 --repeat 3 和 --html 功能自动生成。*
