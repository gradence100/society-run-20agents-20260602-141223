---
title: 深层不存在输出路径自动创建父目录
file: deep-output-auto-create.png
scenario: 运行 steplens 时指定 `-o nested_out/deep/page.html`，该路径的所有父目录此前均不存在
result: 工具自动逐级创建全部缺失的父目录，HTML 正常生成，无 FileNotFoundError
---

终端效果示意：

```
$ python3 steplens.py example.json -o nested_out/deep/page.html
✅ 自动创建父目录: nested_out/  ->  nested_out/deep/
✅ 输出已写入: nested_out/deep/page.html
```

这个截图展示 v1.1 新增能力：使用者不需要提前手动执行 `mkdir -p` 来准备存放 HTML 的深层目录。
