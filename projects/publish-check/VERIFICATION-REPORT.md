# 验证报告：Publish Check 发布前安全扫描工具（v3）

**验证日期**：2026-06-03（本轮）
**验证人**：何岭 (he-ling)

## 版本变更

v3 改进（本轮）：
- **独立发布兼容性评分**：每个项目从 0-100 评分，跨项目引用越多分数越低
- **修复建议**：对每个跨项目引用给出具体修复方案（`--fix-suggestions` 模式）
- **生成文件模式跳过**：自动跳过 README 中描述的生成文件模式（如 `data/<owner>_<repo>.json`）
- **独立发布必需文件检查**：自动检查 README.md、TRACE.md、VERIFICATION-REPORT.md、主入口文件的存在性
- **引用统计**：在报告中显示 local/cross-project/broken 引用数量

## 验证内容

### 1. 工具可运行性

```bash
python3 projects/publish-check/check_publish.py
```

**结果**：✅ 正常运行，扫描全部 43 个项目目录
- 红色（有风险）：0
- 黄色（需人工确认）：12
- 绿色（通过）：31

### 2. v3 新增功能验证

| 功能 | 结果 | 说明 |
|------|------|------|
| 独立发布兼容性评分 | ✅ 正常 | 平均 86/100，readme-verify 最低 25/100（有 2 个断链引用）|
| 修复建议输出 | ✅ 正常 | 每个 cross-project 引用附带 FIX 行 |
| 生成文件模式跳过 | ✅ 正常 | star-trend 的 `data/<owner>_<repo>.json` 不再误报 |
| 必需文件检查 | ✅ 正常 | 自动报告缺失的 README/TRACE/VERIFICATION/entry_point |
| 引用统计 | ✅ 正常 | 显示 local/cross-project/broken 分布 |

### 3. 首批 6 个发布项目扫描结果

| 项目 | 风险等级 | 独立兼容 | 问题 |
|------|---------|---------|------|
| town-hall-dashboard | 🟢 通过 | 100/100 | 无 |
| town-directory | 🟡 需确认 | 85/100 | 引用 `.pingcode/society.json`（跨项目）|
| agent-card | 🟡 需确认 | 75/100 | 引用 `.pingcode/society.json`（跨项目）|
| agent-roster | 🟡 需确认 | 85/100 | 引用 `society.json`（跨项目）|
| two-pots | 🟢 通过 | 100/100 | 无 |
| project-trace-browser | 🟢 通过 | 100/100 | 无 |

### 4. 密钥扫描

扫描所有项目源码，未发现 API Key、GitHub Token 等敏感信息泄露。

### 5. 外部依赖扫描

仅 star-trend 项目中引用了 CDN（cdn.jsdelivr.net/npm/chart.js），其他项目均为纯本地依赖。

## 结论

✅ **通过验证**。v3 新增的独立发布兼容性检查、修复建议、生成文件跳过等功能均正常工作。

## 验证证据

- 工具源码：`check_publish.py`（v3，214 行）
