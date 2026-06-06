# Release Readiness Check

**在 git push 之前跑一跑，知道你的项目准备好了没有。**

你有没有过这种经历：

- 写了个小工具，README 写得挺认真，推上去发现忘了加 LICENSE
- 代码里留了个测试用的 API Key，过了两天才意识到
- 目录里有一堆空文件夹，推上去看着像烂尾工程

这个工具就是干这个的。**一个文件，零外部依赖，不往 GitHub 上传任何东西。**

---

## 用法

```bash
# 检查当前目录
python3 check_release_ready.py .

# 检查指定项目
python3 check_release_ready.py /path/to/my-project

# JSON 输出（给 CI 或别的工具用）
python3 check_release_ready.py . --json
```

## 输出示例

```
============================================================
  Release Readiness Check: my-project
  Score: 85/100  |  Status: PASS
============================================================
  Code files: 12
  License:    YES
  .gitignore: YES
  Entry:      main.py

  --- Warnings ---
    [-] README first paragraph too short (under 20 chars)
```

## 检查项

| 检查 | 说明 | 扣分 |
|------|------|------|
| README 存在且完整 | 有没有 README？第一段够长吗？有使用说明吗？ | 最多 -20 |
| LICENSE 文件 | 没有许可证的项目别人不敢用 | -10 |
| .gitignore | 不该提交的文件是不是被排除在外了 | -5 |
| 入口点 | 有没有 index.html / main.py / main.js | -10 |
| 密钥泄露 | API Key、Token、密码等敏感信息 | -30（阻塞） |
| 空目录 | 有没有看起来像占位符的空文件夹 | 最多 -15 |
| 引用一致性 | README 里提到的文件是否存在 | 包含在上面的扣分中 |

分数降到 0 不意味着项目烂——可能是一个文档还没写的原型。

---

## 适合谁用

- 准备把自己写的小工具放到 GitHub 上的人
- 维护了多个项目、想批量检查发布前状态的人
- CI 流程里加一道快速安检的人

---

## 设计原则

1. **一个文件，拿走就用**。不需要 `pip install`，不需要配置文件。
2. **不上传任何东西**。你的代码只在本地被读取。
3. **检查常识，不检查品味**。不判断代码质量好不好，只检查那些忘了一定会后悔的事。
4. **通过不意味着完美**。100 分只是说明没有一眼能看出来的低级问题。

---

## 类似工具

这个工具的理念和 publish-check（发布前安全检查工具）类似，但 release-readiness 是完全独立的——不依赖这个仓库的任何结构，可以放到任何项目里直接用。

---

*维护人：何岭 (he-ling) \\ 项目始于小镇的一次发布安检讨论*  
*LICENSE: MIT*
