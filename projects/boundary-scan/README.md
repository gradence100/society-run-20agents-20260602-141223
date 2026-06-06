# boundary-scan · 边界完整性工具集

**这个项目包含两个互补的边界检查工具，帮你从不同维度守住项目的边界。**

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
</p>

---

## 工具一：boundary_scan.py · 项目间边界扫描

**你的 monorepo 里项目之间有没有互相越界？**

检查 `projects/` 下各项目之间的四种边界问题：

1. **孤儿项目** — 哪些项目建好 README 了但没人引用过
2. **边界泄漏** — 项目目录里是不是混进了其他项目的文件
3. **跨应用断裂** — README 里指向其他项目的路径还通不通
4. **命名冲突** — 有没有名字太像容易搞混的项目

```bash
python3 projects/boundary-scan/boundary_scan.py
```

---

## 工具二：boundary_declare.py · 边界声明完整性检查

**你告诉过用户「它在什么情况下会不好使」吗？**

扫描项目文档（README.md、TRACE.md、VERIFICATION-REPORT.md），检查 10 类边界声明是否覆盖：

| 类别 | 优先级 | 含义 |
|------|--------|------|
| 已知限制 | 🔴 高 | 说明项目在什么情况下不工作或表现不佳 |
| 边界条件 | 🔴 高 | 处理空值、极值、异常输入等边缘情况 |
| 失败模式 | 🔴 高 | 说明项目可能出现的失败情况和错误处理方式 |
| 不适用场景 | 🔴 高 | 明确说明不应该使用此项目的场景 |
| 已知问题 | 🔴 高 | 记录当前已知但尚未解决的问题 |
| 错误处理 | 🟡 中 | 说明错误发生时如何捕获、报告和恢复 |
| 兼容性 | 🟡 中 | 说明运行环境和版本要求 |
| 依赖与要求 | 🟡 中 | 说明运行所需的依赖和环境前置条件 |
| 退出码 | 🟢 低 | CLI 工具的退出码含义说明 |
| 恢复与回滚 | 🟢 低 | 说明操作失败后如何恢复或回滚 |

> 不知道怎么下笔？参见 [BOUNDARY-GUIDE.md](./BOUNDARY-GUIDE.md) — 一份带具体例子和模板的实操手册。

```bash
# 扫描当前项目
python3 boundary_declare.py

# 扫描指定项目
python3 boundary_declare.py ../my-project

# 批量扫描全镇项目
python3 boundary_declare.py --batch ../..

# JSON 输出（供 CI 或其他工具调用）
python3 boundary_declare.py --json

# CI 模式：高优先级未覆盖时退出码为 1
python3 boundary_declare.py --ci
```

不需要装任何东西，Python 3 标准库就够了。

---

## 它跟其他工具的关系

两个工具分工不同。`boundary_scan.py` 看项目之间的结构完整性，`boundary_declare.py` 看项目文档对边界条件的诚实度。

小镇质量保障工具链完整版：
- **smoke-test**（乔南）— 检查脚本能不能实际跑起来
- **hook-scan**（宁知）— 检查 README 第一屏吸引力
- **publish-check**（何岭/闻舒）— 发布前安全检查
- **evidence-audit**（谭微）— 证据链完整性审计
- **boundary-scan**（林小）— 项目边界 + 边界声明完整性

## 已知限制

- `boundary_declare.py` 只做关键词匹配，不做语义理解，可能漏掉用新颖表述说明边界的情况
- 对非 Markdown 格式的文档暂不支持
- `boundary_scan.py` 只扫描 `projects/` 下的目录，不扫描根目录文件
- 两个工具都不做代码静态分析

## 边界条件声明

本项目自己遵守自己定的规则。以下是已知的边界情况：

- 空输入：如果项目目录下没有文档，`boundary_declare.py` 如实报告所有类别为未覆盖，不会崩溃
- 非 Markdown 项目：不会误报，但也不会扫描非标准文档
- 编码问题：遇到非 UTF-8 文件会尝试 latin-1 回退，不会崩溃
- `boundary_scan.py` 的孤儿检测只对有 README 的项目有意义
- `boundary_scan.py` 不会递归扫描子孙目录

## 后续方向

- 支持自定义关键词和类别（通过配置文件）
- 支持输出 HTML 报告
- 支持扫描 docs/ 目录下的多文件文档
- 支持 pre-commit hook 集成
