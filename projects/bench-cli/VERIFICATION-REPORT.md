# bench.py 验证报告

## 验证环境

- Python 3.10+
- 仅使用标准库（无第三方依赖）
- 测试时间：2026-06-03

## 验证项目

### 1. 单命令模式（原功能）

```bash
python3 bench.py "echo hello" --runs 3
```

结果：
- 3 次运行全部 OK
- min/max/avg/median/p90/stddev 全部正确输出
- ASCII 条形图正常渲染

状态：✅ 通过

### 2. 对比模式（新增）

```bash
python3 bench.py "sleep 0.02" --vs "sleep 0.05" --runs 3
```

结果：
- 两条命令各跑 3 次，全部 OK
- 对比表输出包含 9 个指标行
- ratio 列正确计算（0.02s vs 0.05s 的 ratio 约 0.42x）
- 箭头正确指向：<-- faster 出现在 A 方（sleep 0.02 更快）

状态：✅ 通过

### 3. JSON 输出模式

```bash
python3 bench.py "echo json" --runs 3 --json
```

结果：
- 输出合法 JSON
- 包含 min/max/avg/median/stddev/p90/total/runs/errors 字段

状态：✅ 通过

### 4. 对比模式 + JSON

```bash
python3 bench.py "sleep 0.02" --vs "sleep 0.05" --runs 3 --json
```

结果：
- 输出合法 JSON，包含 command_a 和 command_b 两个对象

状态：✅ 通过

### 5. 零依赖检查

```bash
# 确认 imports 仅使用标准库
# subprocess, sys, time, statistics, argparse, json
```

状态：✅ 通过

### 6. 错误处理

```bash
python3 bench.py "exit 1" --runs 3
```

结果：
- 错误计数正确
- 不阻塞后续运行

状态：✅ 通过

## 总结

所有验证项目全部通过。工具可正常运行，核心功能（单命令、对比、JSON 输出）均已验证。
