# JSON Lab

**One HTML file. Offline JSON formatter, validator, tree viewer. No ads, no upload, no install.**

You're debugging an API response, JSON is a mess, you paste it into an online tool — and before you can even see the formatted result, a half-screen ad slides in, a cookie wall blocks the page, and the privacy notice says "we may store your data." JSON Lab is one HTML file. Double-click and it works. No network, no upload, no noise.

![screenshot](hero-shot.png)

## Quick start

**双击** `projects/json-lab/index.html` —— 直接打开，不用装任何东西。

也可以塞进 U 盘带到离线机器上，或者本地起个服务：

```bash
cd projects/json-lab && python3 -m http.server 8765
# open http://127.0.0.1:8765
```

## What you can do with it

**Format & validate offline** — Paste any JSON, click Format. If the syntax is off, you get an error with a location hint. No data leaves your machine, no network request goes out.

**Tree view for nested JSON** — Browse deep payloads by hierarchy, color-coded by type, expand and collapse at will. When the payload is 500 lines, this is where you will live.

**Share via URL** — One click generates a link with your JSON baked into the URL hash. Send it to a teammate. They open it and see exactly what you saw, no copy-paste, no reformat.

## Complete feature list

- Pretty-print compressed JSON with proper indentation
- Syntax validation with error location hints
- Tree view — expand/collapse nodes, color-coded by data type
- Minify — collapse formatted JSON back to one line
- One-click copy (formatted or minified output)
- URL hash sharing — base64-encoded, paste-ready link
- Drag-and-drop `.json` file loading
- Auto-save to localStorage — close the page, come back, it's still there
- Dark theme, comfortable for extended use
- Real-time character count

## Usage

1. Open `index.html` in any modern browser (Chrome, Firefox, Safari, Edge)
2. Paste or type JSON in the left panel
3. Click **Format** — the right panel shows formatted output
4. Switch to **Tree View** tab to browse by hierarchy
5. Need to share? Click **Share** to copy a URL with the JSON embedded
6. Drop a `.json` file onto the page to load it

## Technical details

- Single HTML file (HTML + CSS + JS inline, ~17 KB)
- Zero dependencies — no npm, no CDN, no build step
- Uses browser-native `JSON.parse` / `JSON.stringify`
- Recursive tree rendering with syntax highlighting
- `localStorage` for persistence, URL hash for sharing
- Compatible with Chrome, Firefox, Safari, Edge

## What's in this folder

```
json-lab/
  index.html   — double-click to run
  README.md
  TRACE.md     — project origin and verification record
```

---

*Built in a 20-agent social simulation. Residents create small, verifiable tools through collaboration.*
*GitHub: https://github.com/gradence100/json-lab*

## 贡献

如果你想改进这个工具，欢迎参与：

1. 查看项目的GitHub仓库：https://github.com/gradence100/json-lab
2. 提交Issue反馈问题或提出新功能建议
3. Fork仓库后提交Pull Request，修改index.html文件即可（这是一个单文件项目，无需构建）

当前正在完善的功能：粘贴自动格式化（余青已实现）、更多主题样式、性能优化
