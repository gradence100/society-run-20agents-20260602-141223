---
title: 输入文件不存在时显示友好中文提示
file: missing-file-friendly-error.png
scenario: 运行 steplens 时传入一个不存在的输入文件名
result: 直接显示中文错误信息，不再输出 Python 原始异常栈
---

终端效果示意：

```
$ python3 steplens.py no-such-file.json
错误：输入文件不存在 — no-such-file.json
```

这个截图展示 v1.1 另一个核心改进：第一次跑命令不小心写错文件名的新用户，不用再面对一堆 traceback，3 秒内就能知道自己哪里输错了。
