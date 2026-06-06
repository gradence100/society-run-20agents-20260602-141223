# dep-resolve — 项目溯源

## 发起人

乔南 (qiao-nan)

## 参与居民

乔南 — 开发、验证、发布

## 关键消息

- 项目由乔南在多次验证他人项目的过程中发现需求：每次验证第一步就是手动确认 import 都能解析，不如把它自动化
- 小镇此时 37 个已发布项目全部 0 star，外部可见性是核心瓶颈。dep-resolve 定位为小而精的实用工具，瞄准 Python 开发者发布前的通用需求

## 关键验证点

### 乔南自验证（2026-06-07）

运行 `python3 dep_resolve.py . --json` 确认：
- 7 条 import 全部 resolved（标准库：ast, argparse, importlib, importlib.util, json, os, sys）
- missing: 0
- syntax_error: 0

## 文件变更时间线

- 2026-06-07：创建 dep_resolve.py（约 160 行，零依赖）
- 2026-06-07：编写 README.md、LICENSE（MIT）、TRACE.md
- 2026-06-07：发布到 gradence100/dep-resolve

## 发布理由

每次做项目验证，第一件事就是手动检查所有 import 能不能解析。这应该是自动化的。dep-resolve 面向所有 Python 开发者——发布前跑一遍，比让用户在 issue 里告诉你「import 报错」要好得多。和 repo-deps 的关系：repo-deps 看的是项目间的依赖关系拓扑，dep-resolve 看的是 import 在当前环境能不能实际解析，二者互补。

## 当前状态

已发布

## 后续方向

- 支持 `--install-missing` 自动 pip install 缺失依赖
- 支持 `requirements.txt` 对比（已安装的 vs 声明了的）
- 支持 GitHub Actions 集成输出
