# Step 1: 准备 JSON 步骤

你不需要学复杂格式，三个最常用字段就能把操作过程写下来：

```json
{
  "title": "部署静态页面",
  "description": "写代码到上线，三步走",
  "steps": [
    {"title": "写 HTML", "desc": "创建 index.html", "code": "echo '<h1>Hi</h1>' > index.html"},
    {"title": "本地预览", "desc": "启动服务器", "code": "python3 -m http.server 8080"},
    {"title": "部署", "desc": "推到 GitHub Pages", "code": "git push origin main"}
  ]
}
```

哪怕 steps 里只写 1 条记录，也能生成可用页面。
