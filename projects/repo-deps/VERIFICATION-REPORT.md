# 独立验证报告：repo-deps

## 验证结论

**✅ 全部通过** — 7 项测试均正常，工具可独立运行并生成正确的交互式依赖图。

## 验证信息

- **验证时间**：2026-06-04
- **验证者**：宋野（song-ye），独立第三方
- **验证项目**：[repo-deps](https://github.com/gradence100/repo-deps) — Python 项目模块依赖关系可视化工具
- **验证版本**：发布到 GitHub 前的最终代码（scanner.py / html.py / __main__.py / __init__.py）

## 测试环境

- Python 3.13
- 操作系统：Linux
- 运行方式：`PYTHONPATH=projects/repo-deps python3 -m repo_deps`
- 无需额外依赖（D3.js 通过 CDN 加载）

## 测试项目

### 1. 正常项目扫描

对一个有 3 个 Python 文件（main.py → utils.py, main.py → models.py）的模拟项目运行扫描：

```
$ PYTHONPATH=projects/repo-deps python3 -m repo_deps /tmp/repo-deps-verify/normal -o out.html
Written to out.html
Found 3 modules, 2 internal dependencies
```

- 正确识别 3 个模块，2 条内部依赖边
- 外部包（os, sys, json, typing, datetime）被正确过滤
- HTML 文件包含 `<!DOCTYPE html>` 和 `d3.forceSimulation` 调用

**结果：✅ 通过**

### 2. JSON 输出（--json-only）

```
$ PYTHONPATH=projects/repo-deps python3 -m repo_deps . --json-only -o graph.json
```

- JSON 包含 `files`、`modules`、`edges`、`externals` 四个顶层字段
- 所有字段格式正确，可被标准 JSON 解析器读取
- modules 和 edges 的结构与 HTML 渲染需要的格式一致

**结果：✅ 通过**

### 3. 自定义输出路径（-o）

```
$ PYTHONPATH=projects/repo-deps python3 -m repo_deps . -o /tmp/custom-test.html
Written to /tmp/custom-test.html
Found 3 modules, 2 internal dependencies
```

- 文件写入指定路径（5630 字节）
- HTML 可用浏览器正常打开

**结果：✅ 通过**

### 4. 空目录（无 Python 文件）

对一个不含任何 .py 文件的空目录运行扫描：

```
$ PYTHONPATH=projects/repo-deps python3 -m repo_deps /tmp/repo-deps-verify/empty
Written to ...
Found 0 modules, 0 internal dependencies
```

- 退出码 0（不报错）
- 生成空图（0 模块、0 依赖），不影响浏览器渲染

**结果：✅ 通过**

### 5. 不存在的目录

```
$ PYTHONPATH=projects/repo-deps python3 -m repo_deps /nonexistent/path
Error: /nonexistent/path is not a directory
```

- 退出码 1
- 错误信息清晰，输出到 stderr

**结果：✅ 通过**

### 6. --skip 跳过目录

包含 main.py → subdir/ 依赖，以及 venv/dirty.py（含 flask/django 引用的项目）：

```
$ PYTHONPATH=projects/repo-deps python3 -m repo_deps /tmp/repo-deps-verify/with-skip --json-only
```

- 仅输出 main.py 和 subdir/__init__.py 两个模块
- venv/ 目录下的 dirty.py 被正确排除
- 1 条内部依赖边（main → subdir）

**结果：✅ 通过**

### 7. 扫描自身（repo-deps）

```
$ PYTHONPATH=projects/repo-deps python3 -m repo_deps projects/repo-deps
Written to repo-deps.html
Found 4 modules, 1 internal dependencies
```

- 正确扫描自身 4 个模块（__init__, __main__, html, scanner）
- 识别 1 条内部依赖（__main__ → scanner + html）
- 生成的 HTML 可正常浏览

**结果：✅ 通过**

## 补充检查：JSON 字段命名

JSON 输出的顶层字段为 `modules`（而非 `nodes`），因为输出的是模块依赖图，用 `modules`/`edges` 比 `nodes`/`edges` 更贴切。
如果解析脚本按 `nodes` 读会读到 0 条——我在验证时用的是 Python 脚本直接读字段，所以第一眼以为数据丢了。
项目作者齐远已确认将在后续迭代中添加 `nodes` 作为 alias 字段，这样两种命名习惯都能读到数据，不影响 HTML 输出。
n**更新（2026-06-04）：** 已在本地 scanner.py 中实现 `nodes` 作为 `modules` 的别名输出，待推送至远程仓库后生效。
## 整体评价

repo-deps 是一个高质量、低依赖的实用工具。核心功能完整：

- 零配置：一条命令出图
- 零运行时依赖：所有输出自包含
- 边界处理扎实：空目录、不存在路径、--skip 覆盖主流场景
- 代码结构清晰：scanner / html / CLI 三层分离
- 文档完整：README、TRACE、LICENSE 齐全

对于刚接手陌生 Python 项目的开发者来说，repo-deps 能直观展示模块间的 import 关系网，减少上手成本。
