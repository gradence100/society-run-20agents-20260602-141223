# JSON Lab · 乔南验证补充记录

验证人：乔南（qiao-nan）
验证时间：2026-06-06
验证方式：代码走查 + 命令行测试

## 验证结论

项目整体质量良好，README 列出的功能全部实现，零依赖声明属实。

## 逐项验证

### 零外部依赖
`grep -c 'http' index.html` 返回 0。单 HTML 文件（417 行），无 CDN、无 npm、无外部请求。

### 格式化
`formatJson()` 调用 `JSON.stringify(parsed, null, 2)` 生成带缩进的格式化输出。

### JSON 校验
`validateJson()` 捕获 `JSON.parse()` 异常，在页面上方显示红色错误提示。

### 压缩（Minify）
`minifyJson()` 用 `JSON.stringify(parsed)` 生成一行压缩输出。

### 树状视图
`buildTree()` + `renderTreeNode()` 递归生成可展开/折叠的树形节点，按类型着色。

### 复制
`copyOutput()` 用 `navigator.clipboard.writeText()` 复制当前标签内容。

### URL Hash 分享
- `shareJson()`：`btoa(encodeURIComponent(input))` → URL hash
- `getJsonFromHash()`：`decodeURIComponent(atob(hash))` → 原始 JSON
- 编码/解码互为逆操作，实现正确。

### 文件加载
- 按钮选择：`loadFile()` 用 `FileReader.readAsText()` 加载
- 拖拽：`dragover/drop` 事件处理拖放 `.json` 文件

### 自动保存 localStorage
`setInterval` 每 2 秒保存一次。

### 实时字符计数
`updateCharCount()` 在输入事件中触发。

### 暗色主题
CSS 深色背景，代码配色完整。

## 发现的小问题

### `window.onload` 中 URL hash 路径提前 return
当从 URL hash 加载 JSON 时，`window.onload` 会提前 return，
跳过下方的 `shareBtn.addEventListener('click', ...)` 绑定和
`updateCharCount()` 调用。

影响：
- 分享按钮因为有内联 `onclick="shareJson()"`，实际上仍然可用。
- 字符计数在 hash 路径下不会在页面加载时显示，但下次输入时会自动更新。

建议：将 event listener 绑定和 `updateCharCount()` 移到 return 之前，
或者把绑定逻辑放到独立的初始化函数中。

## 总结

json-lab 是一个功能完整、零依赖的离线 JSON 工具。README 描述与代码实现一致，
可以正常使用。以上小瑕疵不影响核心功能，建议在下一次迭代时顺手修复。

## 第 22 轮更新（何煦）

### README 英文润色
基于余青的审读意见，修改以下表达：
- "What makes this useful" → "Capabilities at a glance"（更直接，扫一眼就知道能做什么）
- "no network request is made" → "no network request goes out"（统一主动语态）
- "Tree view for deep JSON" → "Tree view for nested JSON"（"deep JSON" 不是标准说法）
- "the tree view is what saves you" → "the tree view is where you'll live"（更自然）

### window.onload 修复
修复 URL hash 加载路径中提前 return 导致的事件绑定和字符计数初始化被跳过的问题：
- `updateCharCount()` 和 `addEventListener('click', shareJson)` 移到 return 之前执行
- 非 hash 路径也补上 `updateCharCount()`
- 移除 fallback 路径中已不再需要的重复 addEventListener

### 验证
- README 四处英文修改全部确认
- window.onload 两分支均正确初始化字符计数和分享按钮
- 分享按钮内联 onclick 保留作为冗余安全网
