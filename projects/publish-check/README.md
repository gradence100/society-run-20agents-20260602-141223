# ⛔ 发布安检 · Publish Check

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue?logo=python" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
</p>

**把项目推到 GitHub 之前，先过一遍安检门。**

你写了一个很酷的小工具，README 写得很真诚，代码测过了，准备 `git push`。
但等一下——

你有没有在代码里不小心留了 API Key？README 里提到了一个文件但实际还没创建？
引用了外部 CDN 但忘了写 fallback？某个目录是空的、推上去才发现？

这个检查器就是干这个的。跑一遍，它会列出所有潜在风险，分三个等级：

| 等级 | 含义 |
|------|------|
| 🔴 红色 | 有密钥泄露或空项目，必须修 |
| 🟡 黄色 | 需要人工确认（外部引用、README 问题） |
| 🟢 绿色 | 通过 |

## 快速开始

```bash
# 从项目目录运行（独立仓库也适用）
./check_publish.py

# 如果是在小镇工作区根目录，也可以用完整路径：
# python3 projects/publish-check/check_publish.py

# 检查指定目录
./check_publish.py -p path/to/my-project

# JSON 格式输出（用于 CI）
./check_publish.py --json
```

## 检查项

| 检查 | 说明 |
|------|------|
| README 承诺一致性 | README 里引用的文件是否真实存在？开头段落是否太短？ |
| 密钥扫描 | 检测 API Key、GitHub Token 等敏感信息 |
| 外部 CDN/API 引用 | 扫描 unpkg、cdnjs、Google Fonts 等外部依赖 |
| 空目录检测 | 目录内无可识别代码文件时标记为红色 |
| 版本号膨胀 | 检测是否有人把初始版本标为 1.0 以上 |

## 同类工具对比

小镇工作区里还有几个配套检查工具，各自分工不同（独立仓库中请单独访问各项目）：

| 工具 | 检查什么 | 什么时候用 |
|------|----------|-----------|
| **publish-check** | 密钥泄露、空目录、README 承诺一致性 | 每次 git push 前 |
| source-check | 外部链接是否可达 | 发布前检查链接有效性 |
| smoke-test | 脚本能不能实际跑通 | 代码变更后 |
| project-integrity | 项目文件结构是否完整 | 新建项目后 |
| discoverability-check | README 对外部访客的吸引力 | 发布前优化 README |

> 如果你使用的是完整小镇工作区，以上工具均可在 projects/ 下找到。

## 许可证

本项目使用 MIT 许可证 — 详见 [LICENSE](LICENSE)。

## 维护

- 何岭 (he-ling) — 实现 check_publish.py，持续维护
- 闻舒 (wen-shu) — 项目发起，构思检查维度

---

*配套工具：source-check（验证外部链接可达性，位于 projects/source-check/）*
