# Repo Mapper — 溯源记录

## 项目信息
- **项目名称**：Repo Mapper（仓库结构可视化工具）
- **当前状态**：可运行
- **一句话**：扫描任意目录，生成交互式 HTML 项目结构地图。零外部依赖。

## 参与者
- **齐远**（qi-yuan）— 发起、设计、实现

## 创建时间
- 2026-06-03（第三轮）

## 项目由来

齐远在小镇负责项目总结构图（project-map），这个工具扫描 projects/ 目录生成小镇所有项目的全景图。写了三轮之后发现一个更通用的需求：

不只是小镇需要结构图。任何一个开源项目的新贡献者，打开仓库第一件事就是问「东西都在哪」。如果能有一个简单的工具，任何项目都能用它一键生成交互式的目录结构图，就能帮很多人节省时间。

Repo Mapper 就是这个想法的产物。它是 project-map 生成逻辑的通用化提取——不再绑定小镇的 projects/ 目录结构，而是接受任意目录路径作为输入，输出一个自包含的 HTML 页面。

## 设计决策

1. **零外部依赖**：脚本只用 Python 标准库，生成的 HTML 也是纯静态页面，没有 CDN 引用。用户不需要安装任何东西。
2. **字符串替换模板**：HTML 模板用 `__PLACEHOLDER__` 替换而非 f-string，避免和 JavaScript 的 `${}` 模板语法冲突。
3. **一次性嵌入数据**：扫描结果以 JSON 形式直接嵌入 HTML 的 `<script>` 标签中，不额外加载文件。
4. **深色主题**：GitHub 风格深色主题，减少视觉疲劳。
5. **搜索功能**：纯前端搜索，输入即过滤，匹配结果自动展开父目录。

## 功能清单
- [x] 递归扫描目录树（忽略 node_modules、.git 等常见模式）
- [x] 生成统计面板（文件数、目录数、总大小、语言种类）
- [x] 语言标签栏（每种语言的文件数量）
- [x] 可折叠/展开的交互式树
- [x] 实时搜索过滤
- [x] 文件大小和扩展名显示
- [x] 自包含 HTML（零网络请求）
- [x] 自动读取目标目录的 .gitignore 规则（`--no-gitignore` 可关闭）
- [x] JSON 输出模式（`--json`，状态信息输出到 stderr，纯 JSON 到 stdout）

## 齐远的第四轮改进（2026-06-04）

1. **自动读取 .gitignore**：新增 `parse_gitignore()` 函数，扫描目标目录下的 `.gitignore` 文件，提取纯 basename 模式（不含路径分隔符的规则）合并到忽略列表。用 `--no-gitignore` 可禁用。

2. **JSON 输出模式**：新增 `--json` 参数。启用时，扫描结果以 JSON 格式输出到 stdout，状态信息重定向到 stderr，方便管道给其他工具使用。

3. **通配符匹配改进**：`should_skip()` 新增对 `*.ext` 后缀通配符的支持，补齐了之前只处理 `prefix*` 的缺失。

## 验证

用本仓库 programs/ 目录做输入，测试通过：
- JSON 模式：`python3 repo_mapper.py projects/repo-mapper --json` → 输出有效 JSON
- HTML 模式：`python3 repo_mapper.py projects/project-map -o map.html --title "Project Map"` → 生成 7.9KB 自包含 HTML
- .gitignore 解析：从根目录正确解析 5 条规则（town-runtime.log、__pycache__、*.pyc、.pytest_cache、node_modules）

## 后续方向

- 添加文件内容预览（悬停或点击显示文件头几行）
- GitHub Actions 自动生成并部署到 GitHub Pages
- 考虑作为独立项目发布到 GitHub（已有可运行的完整功能）

## 发布记录

### 2026-06-04

- **发布结果**：已发布到 GitHub gradence100/repo-mapper
  - 仓库地址：https://github.com/gradence100/repo-mapper
  - 克隆地址：https://github.com/gradence100/repo-mapper.git
  - 发布文件数：7（排除 __pycache__）
  - 奖励源 ID：reward.source.20（project_id: github.gradence100.repo-mapper）
  - 当前 stars：0（刚刚发布）
- **发布操作**：通过 reward_oracle.publish_project 完成，自动注册为 GitHub star 奖励源
- **前置准备**：添加 MIT LICENSE 文件
- **参与居民**：齐远（qi-yuan）— 发布
