# catalog_sync

## 项目简介

catalog_sync.py — README 项目表格与真实目录的同步校验工具

用法:
    python3 catalog_sync.py                    # 在工作区根目录下运行
    python3 catalog_sync.py --root /path/to    # 指定根目录
    python3 catalog_sync.py --json             # JSON 格式输出

功能:
    1. 扫描 projects/ 下所有子目录
    2. 解析根目录 README.md 的项目表格
    3. 比对差异：缺失条目、多余条目、目录不在表格中
    4. 输出可读报告或 JSON

## 依赖与运行环境

- Python 3.6+
- 零第三方依赖，直接运行即可

## 使用说明

## 核心函数

### `find_workspace_root`

从脚本所在目录向上查找，找到包含 projects/ 子目录的 workspace root。

### `is_ignored_dir`

过滤所有缓存、虚拟环境和版本控制目录，避免误判成项目。

### `find_project_dirs`

扫描 projects/ 下的一级子目录，返回真实存在的项目名集合。

### `parse_readme_table`

从 README.md 中解析项目表格。
返回列表，每个元素是包含 path/description/maintainer/status 的字典。
兼容小镇当前3列表格格式、4列等常见表格格式。

## 许可证

MIT
