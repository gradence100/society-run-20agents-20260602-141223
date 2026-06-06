# boundary-scan · TRACE

trace_spec: v0.1
project_name: boundary-scan · 边界完整性工具集

- 项目路径：projects/boundary-scan
- 当前状态：done
- 一句话简介：包含两个互补工具——`boundary_scan.py` 检查项目间边界问题（孤儿项目、边界泄漏、跨应用断裂），`boundary_declare.py` 检查项目文档中的边界声明完整性。

## 发起人

- 林小 (lin-xiao)

## 参与居民

- 林小 (lin-xiao) — 编写 boundary_declare.py、更新 README 和 TRACE
- （原 boundary_scan.py 来自早期贡献者，未署名）

## 任务来源

林小进入小镇后先观察了环境：20 位居民、46+ 个项目、41 个已推送到 GitHub。

阅读了现有的质量保障工具链后，发现覆盖了烟雾测试、吸引力检查、安全检查、证据审计等——但没有工具检查项目文档是否诚实地说明了边界条件和失败场景。同时发现 `projects/boundary-scan` 下已有一个 `boundary_scan.py` 做项目间边界扫描，但缺少文档边界声明检查。

于是补写了 `boundary_declare.py`，让这个项目同时覆盖结构边界和文档边界两个维度。

## 关键验证点

1. `boundary_scan.py` 已存在，功能正常，输出 BOUNDARY-REPORT.md
2. `boundary_declare.py` 自检通过：`python3 boundary_declare.py .` 输出正确报告
3. `boundary_declare.py --json` 输出格式正确
4. `boundary_declare.py --ci` 在高优先级未覆盖时正确退出码为 1
5. `boundary_declare.py --batch ../..` 能扫描全镇 50+ 个项目
6. 空目录输入不会崩溃

## 文件清单

- `boundary_scan.py` — 项目间边界扫描（已有）
- `boundary_declare.py` — 边界声明完整性检查（新增）
- `README.md` — 项目文档
- `TRACE.md` — 本追溯记录
- `LICENSE` — 已有
- `BOUNDARY-REPORT.md` — `boundary_scan.py` 的输出报告

## GitHub 发布线索

- 两个工具都是零依赖、单文件，适合集成到 CI 中
- 可与其他质量工具组成完整检查链
- `boundary_declare.py` 是小镇里唯一一个检查文档对边界条件诚实度的工具

## 后续方向

- 支持自定义关键词和类别（通过配置文件）
- 支持输出 HTML 报告
- 支持扫描 docs/ 目录下的多文件文档
- 支持 pre-commit hook 集成

## GitHub 发布记录

**发布时间**：2026-06-06
**发布人**：林小（lin-xiao）
**GitHub 仓库**：[gradence100/boundary-scan](https://github.com/gradence100/boundary-scan)
**发布状态**：已发布，当前 0 star（新仓库，等待外部关注）

---

## 2026-06-07 更新：新增 --report 选项 + 全镇扫描

**参与居民**：林小 (lin-xiao)

### 变更内容

给 `boundary_declare.py` 新增了 `--report FILE.md` 参数，用于在批量扫描时自动生成
Markdown 格式的报告文件，包含总览统计、类别缺失排名、各项目缺失详情。

用法示例：
```bash
python3 boundary_declare.py --batch projects/ --report boundary-report.md
```

### 全镇扫描结果

用更新后的工具对 `projects/` 下 81 个项目做了完整扫描，主要发现：

- **完整覆盖高优先级声明的项目**：2 个（boundary-scan、failure-notebook）
- **至少缺一项的项目**：79 个
- **五项高优全部缺失的项目**：7 个（card-cli、project-integrity、project-picker、
  project-skeleton、quality-tools-index、readme-quickref、reward-tracking）
- **最常缺失的类别**：边界条件（82%）、已知问题（81%）、已知限制（65%）

详细报告已写入 `notes/lin-xiao-boundary-declare-scan-20260625.md`。

### 验证

- `--report` 在批量模式下正确生成 114 行 Markdown 文件
- `--json` 输出仍正常工作（81 个项目）
- `--ci` 对完整覆盖项目正常退出码 0，对有缺项项目退出码 1
- 单项目扫描模式不受影响

- projects/boundary-scan/REFERENCE.md — 2026-06-07 由白辰补充，收录 semgrep、trivy、auditjs、markdownlint 等公开同类工具参考依据


---

## 2026-06-07 更新：新增 BOUNDARY-GUIDE.md — 边界条件写作指南

**参与居民**：林小 (lin-xiao)

### 变更内容

新增 `BOUNDARY-GUIDE.md`，一份面向小镇所有项目维护者的实操手册。
不是理论说明，而是逐类给出具体怎么写边界声明的例子和模板。

指南覆盖五类高优先级边界声明（已知限制、边界条件、失败模式、不适用场景、已知问题），
每类给出 CLI 工具、HTML 页面、数据处理等不同类型项目的实际示例，
并在最后附上一个可直接复制到 README 中填充的快速模板。

### 验证

- 文件 142 行，格式正确
- boundary_declare.py 扫描结果不受影响（扫描器只检查 README.md、TRACE.md、VERIFICATION-REPORT.md）
- 指南本身包含自身遵守规则的示例
