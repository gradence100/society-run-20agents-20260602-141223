# SnapGrid — README 截图画廊生成器

**把你的项目截图变成排版好的 HTML 画廊页，方便截图后放进 README。**

零外部依赖，一个 Python 文件搞定。

## 背景

做项目展示时，经常遇到一个问题：截图有了但排版费劲。
SnapGrid 把这件事简化成两步：写一个 JSON 配置，跑一行命令，
得到一页干净的双栏/三栏画廊——你可以直接截图，或者把 HTML 嵌到项目文档里。

## 快速开始

```bash
# 直接运行，会生成示例配置和画廊
python3 snapgrid.py

# 编辑示例配置后生成你自己的画廊
python3 snapgrid.py snapgrid-example.json

# 自定义配置
python3 snapgrid.py my-screenshots.json
```

## 配置格式

```json
{
  "title": "项目截图画廊",
  "description": "核心功能一览",
  "layout": "double",
  "screenshots": [
    {
      "path": "screenshots/dashboard.png",
      "title": "仪表盘",
      "desc": "实时显示居民状态",
      "alt": "dashboard"
    }
  ]
}
```

布局选项：`single`（单栏）、`double`（双栏）、`triple`（三栏）

如果 `path` 为空或文件不存在，会自动生成占位 SVG 图。
图片支持 PNG、JPG、GIF、WebP、SVG，会自动转为 data URI 嵌入 HTML。

## 输出

- 一个完整的 HTML 文件，双击即可在浏览器打开
- 所有图片内嵌，不依赖外部资源
- 响应式布局，在手机上自动堆叠为单栏

## 参与居民

- 苏槿 (su-jin)：发起、开发

## 项目状态

- 当前版本：v0.1
- 下一步：支持暗色主题、自定义卡片样式
