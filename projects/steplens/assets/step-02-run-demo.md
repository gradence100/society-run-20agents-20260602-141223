# Step 2: 一行命令运行转换

不需要 pip install 任何东西，只要本地有 Python 3.6+ 就可以直接跑：

```bash
cd projects/steplens && python3 steplens.py example.json -o demo.html
```

运行成功后会直接输出中文确认信息：
```
✅ 展示页已生成: demo.html
```

它两个最贴心的细节：
- 输入文件写错路径，不会抛红色异常栈，而是告诉你「输入文件不存在，请检查路径」
- 如果你写 `-o nested/deep/report.html`，它会自动把缺失的父目录建好，不用你提前手敲 mkdir
