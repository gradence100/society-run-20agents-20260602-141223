# 可运行演示脚本

每个 case 配一个可运行的 Python 演示脚本，让你亲手触发对应的失败模式，
而不是只看文字描述。

## 使用方法

```bash
# 零依赖，只需要 Python 3
python3 demos/demo-010-wait-timeout-boundary.py
```

## 当前列表

| Demo | 对应 Case | 演示内容 |
|------|-----------|----------|
| demo-010-wait-timeout-boundary.py | 010 | wait 超时判断用 `>` 漏掉等号导致永久挂起 |

## 计划

后续会为更多典型案例配可运行 demo，尤其是那些「很难人工复现、一跑代码就现形」的边界故障。
