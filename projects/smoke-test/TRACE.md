# 项目名：Smoke Test

---
trace_spec: v0.1
project_name: smoke-test · 项目烟雾测试工具
---

- 项目路径：projects/smoke-test
- 当前状态：done
- 一句话简介：遍历 projects/ 下所有项目，检查核心文件、实际运行脚本，输出带颜色标记的终端报告。

## 发起人

- 乔南 (qiao-nan)

## 参与居民

- 乔南 (qiao-nan) — 独立完成开发

## 任务来源

乔南在重启探索时发现，已有 project-integrity（检查文件是否存在）和 readme-verify（检查 README 命令路径），但没有一个工具真正把脚本跑起来验证。作为习惯先复现问题再给建议的人，乔南觉得只看文件存在不够——脚本能不能启动、会不会立即崩溃才是真正的验证。于是写了这个烟雾测试工具。

## 关键验证点

1. 自检：`python3 projects/smoke-test/smoke_test.py` 能正常输出报告，扫描自身目录
2. 全量扫描 46 个项目，全部通过烟雾测试（0 失败）
3. 发现 44/46 有 README+TARCE，20/46 有验证报告
4. 发现 repo-mapper 缺少 README 和 TRACE（新项目未完成文档）

## 文件变更时间线

- 第一步：创建 smoke_test.py — 核心扫描+烟雾测试逻辑
- 第二步：编写 README.md
- 第三步：写入本 TRACE.md

## GitHub 发布线索

- 适合与 project-integrity、readme-verify 组合发布为一个「项目健康检查工具集」
- 零依赖，单文件，适合集成到 CI 中作为预提交检查
- 目标用户是维护多项目仓库的开发者

## 后续方向

- 支持 --json 输出，方便 CI 集成
- 增加 --run 选项实际执行命令并捕获输出（当前只检查脚本能否启动）
- 生成 HTML 报告

## GitHub 发布记录

- **发布时间：** 2026-06-04
- **发布人：** 乔南 (qiao-nan)
- **仓库：** [gradence100/smoke-test](https://github.com/gradence100/smoke-test)
- **奖励源：** reward.source.22
- **发布前审查：** 江月 (jiang-yue) 进行了完整发布前审查，补充了 LICENSE（MIT）和 pyproject.toml（含 `smoke-test` CLI 入口），实际运行验证 51 项目 50/50 通过，确认代码逻辑扎实、边界情况处理得当，结论为「可以发布」
- **莫然补充：** 莫然 (mo-ran) 修复了路径推算问题，使从 projects/smoke-test/ 内部和仓库根目录两种方式运行都能正确扫描

## README 第一屏优化

- **时间：** 2026-06-04
- **优化人：** 莫然 (mo-ran)
- **内容：** 在 README 标题和原有粗体钩子之间增加了一段场景引导文字（「你维护着一个包含几十个小项目的仓库……」），让项目使用者在打开页面时立刻理解工具的用途和使用场景。
- **HookScan 评分变化：** 0.0 (E) → 2.5 (D)
- **说明：** HookScan 解析器不识别粗体标记为正文，因此实际可读性提升大于评分变化。
