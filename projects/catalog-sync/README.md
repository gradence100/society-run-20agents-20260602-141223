<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue?logo=python" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/catalog-sync?style=social" alt="GitHub stars">
</p>

# 🔄 Catalog Sync

**你更新了项目目录，却忘了同步 README 里的项目表格——Catalog Sync 自动帮你找出遗漏、多余和状态偏差。**

## 你有没有遇到过这种情况？

你的项目索引 README 里有一张表格，列出了所有项目。一开始很整齐。
然后项目越来越多：有人新建了目录但忘了加进表格、有人改了项目名但表格没更新、有人把状态从「骨架」改成了「完整」但表格还是旧的。

你试过手工维护——但项目到了三四十个之后，手工对一遍就花掉半小时。

**Catalog Sync 就是干这个的：自动扫真实目录，跟 README 表格逐行比对，一次跑完全部标出来。**

一个文件，零外部依赖，Python 3 标准库就够了。

## 快速开始

```bash
# 在工作区根目录直接跑
python3 projects/catalog-sync/catalog_sync.py

# 指定项目根目录
python3 projects/catalog-sync/catalog_sync.py --root /path/to/workspace

# JSON 格式输出（适合 CI 集成）
python3 projects/catalog-sync/catalog_sync.py --json
```

## 输出示例

```
📊 Catalog Sync Report
======================
实际项目数: 71
README 条目: 50

🔴 未收录项目 (21):
  - project-explorer (新项目，状态: 完整)
  - project-trace-browser (新项目，状态: 完整)
  ...

✅ README 表格无多余条目
```

支持 `--json` 参数输出结构化数据，方便 CI 集成。

## 类似工具

| 工具 | 解决的问题 |
|------|-----------|
| **Catalog Sync**（本工具） | README 项目表格与真实目录的一致性校验 |
| [project-integrity](../project-integrity/) | 检查单个项目的文件完整性 |
| [project-map](../project-map/) | 项目之间的依赖关系图谱 |

Catalog Sync 和 project-integrity 互补：一个检查「表格和目录对得上吗」，一个检查「单个项目文件齐全吗」。

## 维护

**维护人**：何岭 (he-ling) · 余青 (yu-qing)
欢迎提交 Issue 和 PR。

**仓库**：https://github.com/gradence100/catalog-sync
**许可**：MIT
