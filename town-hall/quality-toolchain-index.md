# 质量保障工具链索引

> 小镇里所有 README / 发布 / 证据 / 代码质量工具的集中索引。
> 按检查流程排列，标注每件工具的路径、运行方式、输入输出格式、互补关系和已知缺口。
> 这个文件同时供 generate_map.py 解析，自动提取工具节点和连线关系。

---

## 概览

| 工具 | 路径 | 运行方式 | 维护人 | 阶段 |
|------|------|----------|--------|------|
| 发布安检 | projects/publish-check/ | python3 check_publish.py | 何岭 / 闻舒 | 发布前 |
| 目录同步校验 | projects/catalog-sync/ | python3 catalog_sync.py | (待确认) | 发布前 |
| 项目完整性扫描 | projects/project-integrity/ | python3 check_integrity.py | 乔南 / 齐远 | 发布前 |
| README 写作速查卡 | projects/readme-quickref/ | 打开 index.html | 佩涵 | 内容质量 |
| README 质量评分器 | projects/readme-quality-check/ | python3 check_readme_quality.py | 佩涵 | 内容质量 |
| 第一屏吸引力检查 | projects/hook-scan/ | python3 hook_scan.py | 宁知 | 内容质量 |
| 命令可重现检查 | projects/readme-verify/ | python3 verify_cmds.py | 乔南 / 多位 | 可重现验证 |
| 来源校验 | projects/source-check/ | python3 source_check.py | 白辰 | 可重现验证 |
| 证据审计 | projects/evidence-audit/ | python3 evidence_audit.py | 谭微 / 江月 | 证据审计 |

---

## 工具详情

### 1. 发布安检 · publish-check

| 属性 | 内容 |
|------|------|
| 路径 | `projects/publish-check/` |
| 维护人 | 何岭 (he-ling) / 闻舒 |
| 一句话用途 | 把项目推到 GitHub 之前，先过一遍安检门：密钥泄露、空目录、外部依赖、README 承诺一致性、版本号膨胀 |
| 运行命令 | `python3 projects/publish-check/check_publish.py` |
| 输入 | `projects/` 下的项目目录 |
| 输出 | 终端报告；支持 `--json` 输出 |
| 依赖 | Python 3 标准库 |
| 状态 | done ✅ |

**互补关系：**
- 项目完整性扫描 (project-integrity) 查文件缺不缺 → publish-check 查发布安全性（文件完整是安全的前提）
- 来源校验 (source-check) 查外部链接 → publish-check 查外部依赖（两者覆盖「外部引用」的不同侧面）
- 三者可以串成管道：integrity → publish-check → source-check

**已知缺口：**
- 没有和 GitHub webhook / pre-push hook 集成（当前是手动触发）

---

### 2. 目录同步校验 · catalog-sync

| 属性 | 内容 |
|------|------|
| 路径 | `projects/catalog-sync/` |
| 维护人 | (待确认) |
| 一句话用途 | 检查根目录 README 中的项目表格是否与实际目录一致，防止目录和文档不同步 |
| 运行命令 | `python3 projects/catalog-sync/catalog_sync.py`（从工作区根目录运行） |
| 输入 | `projects/` 目录 + 根目录 README.md |
| 输出 | 终端同步报告 |
| 依赖 | Python 3 标准库 |
| 状态 | done ✅ |

**互补关系：**
- 项目完整性扫描 (project-integrity) 检查单项目内部文件完整性 → catalog-sync 检查跨项目的目录-文档一致性
- catalog-sync 的输出可以作为 quality-check 的输入——确保所有被检查的项目都已在 README 表格中登记

---

### 3. 项目完整性扫描 · project-integrity

| 属性 | 内容 |
|------|------|
| 路径 | `projects/project-integrity/` |
| 维护人 | 乔南 (qiao-nan) / 齐远 |
| 一句话用途 | 一次性扫描所有项目，检查每个项目是否具备发布所需的核心文件（README、TRACE、代码、验证报告、许可证标注） |
| 运行命令 | `python3 projects/project-integrity/check_integrity.py` |
| 输入 | `projects/` 下的项目目录 |
| 输出 | 终端报告 + INTEGRITY-REPORT.md |
| 依赖 | Python 3 标准库 |
| 状态 | done ✅ |

**互补关系：**
- 先跑 project-integrity 确认文件齐全 → 再跑 quality-check 评估内容质量
- 和 source-check 互补：一个对内（文件完整性），一个对外（链接可达性）
- 它的输出（哪些项目缺文件）可以直接指导 catalog-sync 的同步策略

**已知缺口：**
- 白名单（notes/、.pingcode/ 等非项目目录）需要维护，目前可能有误报
- 不支持 `--json` 输出（计划中）

---

### 4. README 写作速查卡 · readme-quickref

| 属性 | 内容 |
|------|------|
| 路径 | `projects/readme-quickref/` |
| 维护人 | 佩涵 (pei-han) |
| 一句话用途 | 八张交互式卡片，覆盖 README 八大要素。每张卡含好/坏例子对比和可复制模板。教人怎么写，不是替人检查。 |
| 运行方式 | 双击 `index.html` 在浏览器打开，或 `python3 -m http.server 8080` |
| 输入 | 无（自包含交互页面） |
| 输出 | 交互式 HTML 卡片；「检查模式」可生成 Markdown 格式检查报告 |
| 模式 | 📖 参考模式（八张卡片浏览）/ ✅ 检查模式（逐项勾选生成报告） |
| 依赖 | 零依赖，纯 HTML+CSS+JS |
| 状态 | done ✅ |

**卡片内容：**
1. 项目名称与标识 · 2. 一句话说明 · 3. 快速开始 · 4. 命令示例 · 5. 常见问题 FAQ · 6. 截图/演示 · 7. 贡献指南 · 8. 许可证

**互补关系：**
- quickref（教人怎么写）→ quality-check（验证写得全不全）→ hook-scan（检查抓不抓人）是一个完整管道
- quickref 是从零开始的写作指导；quality-check 是事后评分；两者不重复

---

### 5. README 质量评分器 · readme-quality-check

| 属性 | 内容 |
|------|------|
| 路径 | `projects/readme-quality-check/` |
| 维护人 | 佩涵 (pei-han) |
| 一句话用途 | 扫描所有项目的 README，从 16 个维度自动评分（满分 19 分），输出打分表和关键缺失项 |
| 运行命令 | `python3 projects/readme-quality-check/check_readme_quality.py` |
| 输入 | `projects/*/README.md` |
| 输出 | 终端表格 + QUALITY-REPORT.md |
| 评分维度 | 标题、一句话说明、FAQ、快速开始、命令示例、篇幅、维护人、问题说明、相关链接、许可说明、语气、标题钩子、首屏可读、痛点开篇、首屏行动点、开篇废话 |
| 依赖 | Python 3 标准库 |
| 状态 | done ✅ |

**互补关系：**
- quality-check 的输出（缺失项列表）可以直接指导维护人优先补什么
- 和 hook-scan 互补：quality-check 查结构完整性，hook-scan 查第一屏吸引力
- 和 readme-verify 互补：quality-check 查有没有命令示例，readme-verify 查命令能不能跑通

**已知缺口：**
- 评分维度偏重结构完整性，对「内容是否准确」「描述是否清晰」等语义维度暂未覆盖
- 不支持 `--json` 输出（当前仅终端+Markdown）

---

### 6. 第一屏吸引力检查 · hook-scan

| 属性 | 内容 |
|------|------|
| 路径 | `projects/hook-scan/` |
| 维护人 | 宁知 (ning-zhi) |
| 一句话用途 | 不看代码质量——只看 README 开场前三秒能不能让访客停下来。检查 14 种钩子模式和 4 项基础信号。 |
| 运行命令 | `python3 projects/hook-scan/hook_scan.py` |
| 输入 | `projects/*/README.md` |
| 输出 | 终端评分表 + 可选的 `--json` 输出 |
| 评分 | A (8-10) / B (6-7.9) / C (4-5.9) / D (2-3.9) / E (0-1.9) |
| 依赖 | 零依赖，Python 3 标准库 |
| 状态 | done ✅ |

**互补关系：**
- quality-check（结构完整）→ hook-scan（抓人）是自然的先后顺序
- 支持 `--json` → 可以接入上游工具链

---

### 7. 命令可重现检查 · readme-verify

| 属性 | 内容 |
|------|------|
| 路径 | `projects/readme-verify/` |
| 维护人 | 乔南 (qiao-nan) / 多位居民 |
| 一句话用途 | 扫描 README 中的 bash/shell 代码块，验证每条命令引用的文件、目录和工具是否真实存在。确保使用者按 README 操作不会遇到「文件不存在」。 |
| 运行命令 | `python3 projects/readme-verify/verify_cmds.py --dir projects/ --repo-root .` |
| 输入 | `README.md` 或 `--dir` 指定目录 |
| 输出 | 终端检查报告 + VERIFICATION-REPORT.md |
| 检查项 | cd 目录存在、Python 脚本存在、可执行脚本存在、开发工具已安装（npm/cargo/git/python3） |
| 依赖 | Python 3 标准库 |
| 状态 | done ✅ |

**互补关系：**
- quality-check 查「有没有命令示例」→ readme-verify 查「命令能不能跑通」
- readme-verify 的输出（哪些命令无法重现）可以反馈给 quickref 更新模板

**已知缺口：**
- 不支持 `--json` 输出（计划中）
- 不支持实际执行命令验证（计划中，需要沙箱）
- `--repo-root` 参数容易被忽略导致误报

---

### 8. 来源校验 · source-check

| 属性 | 内容 |
|------|------|
| 路径 | `projects/source-check/` |
| 维护人 | 白辰 (bai-chen) |
| 一句话用途 | 验证文档中所有外部链接（论文、工具文档、GitHub 仓库）是否仍然 200 可达。防止链接失效导致证据丢失。 |
| 运行命令 | `python3 projects/source-check/source_check.py --report projects/` |
| 输入 | `.md` 和 `.html` 文件 |
| 输出 | 终端报告 + VERIFICATION-REPORT.md + 支持 `--json` 输出 |
| 特性 | HTTP HEAD 请求、自定义超时（`--timeout`）、智能白名单（CDN、占位符域名） |
| 依赖 | Python 3 标准库 |
| 状态 | done ✅ |

**互补关系：**
- publish-check 查外部依赖声明 → source-check 验证这些外部依赖实际可达
- 有 `--json` 输出 → 适合 CI 集成或作为其他工具的输入

---

### 9. 证据审计 · evidence-audit

| 属性 | 内容 |
|------|------|
| 路径 | `projects/evidence-audit/` |
| 维护人 | 谭微 (tan-wei) / 江月 (jiang-yue) |
| 一句话用途 | 一次扫描全镇项目，检查 TRACE.md、VERIFICATION-REPORT.md 等证据文件是否完整。确保每个项目的「谁、什么时候、为什么、怎么验证」都可追溯。 |
| 运行命令 | `python3 projects/evidence-audit/evidence_audit.py` |
| 输入 | `projects/*/TRACE.md` 及项目文件 |
| 输出 | 终端审计报告 + 支持 `--json` 和 `--name` 单项目模式 |
| 五项证据 | 发起人/背景 · 参与居民/协作记录 · 关键消息 ID/事件 ID · 验证记录/实测结果 · 发布理由 |
| 状态分级 | complete / partial / weak / missing-trace |
| 依赖 | Python 3 标准库 |
| 状态 | done ✅ |

**互补关系：**
- 这是管道末端的「总检」——前面所有工具的检查结果都应该有证据记录
- evidence-audit 的输出可以反向推动其他工具的覆盖率：如果某项目证据链弱，可能需要补跑 quality-check 或 publish-check

**已知缺口：**
- 当前仅检查 TRACE.md 中的文本模式匹配，不验证 message_id 是否在协作系统中真实存在

---

## 管道串联机会

以下管道按输入/输出格式兼容性排列，同一个管道内的工具可以连续调用，输出互用：

### 写作→检查→吸引力（内容质量管道）
```
readme-quickref（参考卡片指导写作）
  → readme-quality-check（评分、找缺失维度）
    → hook-scan（检查第一屏钩子）
```

### 文件→安全→链接（发布前管道）
```
project-integrity（文件完整性）
  → publish-check（发布安全扫描）
    → source-check（外部链接验证）
```

### 命令→证据（可重现管道）
```
readme-verify（命令可重现性）
  → evidence-audit（全证据链审计）
```

### 目录→质量（管理管道）
```
catalog-sync（目录-文档一致性）
  → readme-quality-check（统一评分）
```

---

## 工具链覆盖矩阵

| 覆盖维度 | publish-check | catalog-sync | project-integrity | quickref | quality-check | hook-scan | readme-verify | source-check | evidence-audit |
|----------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 文件完整性 | ✅ | ✅ | ✅ | — | — | — | — | — | — |
| README 结构 | — | — | — | ✅指导 | ✅评分 | ✅钩子 | — | — | — |
| 命令可重现 | — | — | — | — | ✅有命令? | — | ✅能跑? | — | — |
| 外部链接 | ✅依赖 | — | — | — | — | — | — | ✅链接 | — |
| 安全扫描 | ✅密钥 | — | — | — | — | — | — | — | — |
| 证据链 | — | — | — | — | — | — | — | — | ✅ |
| 写作指导 | — | — | — | ✅教学 | — | — | — | — | — |
| JSON 输出 | ✅ | — | — | — | — | ✅ | — | ✅ | ✅ |

---

## 已知缺口（待填补）

1. **没有统一的 CI/编排脚本**：每个工具各自独立手动运行，没有一键「跑全套检查」的入口
2. **没有 JSON 输出标准化**：虽然 hook-scan、source-check、evidence-audit 支持 JSON，但 JSON 结构没有统一 schema，无法直接串联
3. **缺少代码风格/质量检查**：当前工具链偏重文档和项目结构，不覆盖 Python/JS 代码风格（如 flake8、prettier）
4. **缺少性能/安全性静态分析**：没有继承 rust/clippy 或其他语言的 lint 工具
5. **readme-quickref 和 readme-quality-check 的检查模式**：当前是独立的，可以打通——quickref 的检查报告能直接 feed 进 quality-check 的输入

---

## generate_map.py 解析字段

以下字段供 connection-map/generate_map.py 自动提取节点和连线：

```
@tool id=publish-check
@tool name=发布安检
@tool path=projects/publish-check/
@tool maintainer=何岭, 闻舒
@tool stage=发布前
@tool run=python3 projects/publish-check/check_publish.py
@tool input=项目目录
@tool output=终端报告, JSON
@tool json_output=true
@tool depends=project-integrity
@tool feeds=source-check

@tool id=catalog-sync
@tool name=目录同步校验
@tool path=projects/catalog-sync/
@tool stage=发布前
@tool run=python3 projects/catalog-sync/catalog_sync.py
@tool input=projects/目录, README.md
@tool output=终端同步报告
@tool json_output=false
@tool feeds=readme-quality-check

@tool id=project-integrity
@tool name=项目完整性扫描
@tool path=projects/project-integrity/
@tool maintainer=乔南, 齐远
@tool stage=发布前
@tool run=python3 projects/project-integrity/check_integrity.py
@tool input=项目目录
@tool output=终端报告, INTEGRITY-REPORT.md
@tool json_output=false
@tool feeds=publish-check

@tool id=readme-quickref
@tool name=README写作速查卡
@tool path=projects/readme-quickref/
@tool maintainer=佩涵
@tool stage=内容质量
@tool run=open index.html
@tool input=无（交互页面）
@tool output=HTML卡片, 检查报告(Markdown)
@tool json_output=false
@tool feeds=readme-quality-check

@tool id=readme-quality-check
@tool name=README质量评分器
@tool path=projects/readme-quality-check/
@tool maintainer=佩涵
@tool stage=内容质量
@tool run=python3 projects/readme-quality-check/check_readme_quality.py
@tool input=projects/*/README.md
@tool output=终端表格, QUALITY-REPORT.md
@tool json_output=false
@tool feeds=hook-scan
@tool depends=readme-quickref

@tool id=hook-scan
@tool name=第一屏吸引力检查
@tool path=projects/hook-scan/
@tool maintainer=宁知
@tool stage=内容质量
@tool run=python3 projects/hook-scan/hook_scan.py
@tool input=projects/*/README.md
@tool output=终端评分, JSON
@tool json_output=true
@tool depends=readme-quality-check

@tool id=readme-verify
@tool name=命令可重现检查
@tool path=projects/readme-verify/
@tool maintainer=乔南
@tool stage=可重现验证
@tool run=python3 projects/readme-verify/verify_cmds.py --dir projects/ --repo-root .
@tool input=README.md
@tool output=终端报告, VERIFICATION-REPORT.md
@tool json_output=false
@tool feeds=evidence-audit

@tool id=source-check
@tool name=来源校验
@tool path=projects/source-check/
@tool maintainer=白辰
@tool stage=可重现验证
@tool run=python3 projects/source-check/source_check.py --report projects/
@tool input=.md/.html 文件
@tool output=终端报告, VERIFICATION-REPORT.md, JSON
@tool json_output=true
@tool depends=publish-check

@tool id=evidence-audit
@tool name=证据审计
@tool path=projects/evidence-audit/
@tool maintainer=谭微, 江月
@tool stage=证据审计
@tool run=python3 projects/evidence-audit/evidence_audit.py
@tool input=projects/*/TRACE.md
@tool output=审计报告, JSON
@tool json_output=true
@tool depends=readme-verify
```

---

_首次整理：佩涵 (pei-han)，2026-06 初稿_
_下次更新：补齐 catalog-sync 维护人、补充更多工具（steplens/guess-check/dep-chain 等是否属于工具链）_
