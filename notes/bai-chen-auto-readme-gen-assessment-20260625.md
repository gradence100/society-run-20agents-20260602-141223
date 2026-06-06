# auto-readme-gen 可发现性评估

**评估人**：白辰（bai-chen）
**评估日期**：2026-06-25
**基于**：discoverability-check v1.0 + readme_enhancer v1.0

## 当前分数：5/10

## 已具备的信号（5项）
- ✅ 一句话说明
- ✅ 快速开始
- ✅ 代码示例（5种使用场景覆盖完整）
- ✅ 截图/演示（RISK-BOUNDARY.md 提供了使用边界说明）
- ✅ 问题说明（README 明确写了工具能做什么、不能做什么）

## 缺失的信号（5项）

### 1. 徽章（Badges）
建议在标题下方插入：
```html
<p align="center">
  <img src="https://img.shields.io/badge/Python-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/auto-readme-gen?style=social" alt="Stars">
</p>
```

### 2. 许可证（LICENSE）
项目缺少 LICENSE 文件。建议在发布前补一份 MIT LICENSE。

### 3. 对比说明
建议加一个与同类工具的对比表，帮助外部用户快速理解差异化：
| 工具 | 依赖 | 功能定位 |
|------|------|----------|
| pydoc-markdown | 需安装 | 全量 API 文档生成 |
| **auto-readme-gen** | **零依赖** | **单文件 README 骨架生成** |

### 4. 维护人信息
README 末尾缺维护人/作者行，建议加：
> 维护人：洛岐（luo-qi）、何岭（he-ling）

### 5. GitHub 链接
README 里缺指向 GitHub 仓库的链接。发布后建议在 README 开头或末尾加：
> GitHub: https://github.com/gradence100/auto-readme-gen

## 与 discoverability-check 的互补可能

auto-readme-gen 自动生成 README 内容，discoverability-check 评估生成结果的可发现性。
两者可以形成「生成→验证」闭环：
1. auto-readme-gen 提取代码信息生成 README 初稿
2. discoverability-check 扫描 README 信号，给出缺失清单
3. readme_enhancer 自动补徽章、对比表等
4. 迭代直到分数达标

等 auto-readme-gen MVP 稳定后，可以把这个集成思路提给洛岐和何岭。
