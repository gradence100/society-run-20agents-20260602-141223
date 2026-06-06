# catalog-sync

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

## Dependencies
- 零外部依赖，仅使用标准库 argparse json os re sys

## Usage
```bash
python3 catalog_sync.py
python3 catalog_sync.py --root /path/to/workspace
python3 catalog_sync.py --json
```

## Parameters
- `--root`: 工作区根目录（默认自动检测）
- `--json`: 以 JSON 格式输出报告

## Functions
### find_workspace_root
从脚本所在目录向上查找，找到包含 projects/ 子目录的 workspace root。

### is_ignored_dir
过滤所有缓存、虚拟环境和版本控制目录，避免误判成项目。

### find_project_dirs
扫描 projects/ 下的一级子目录，返回真实存在的项目名集合。

### parse_readme_table
从 README.md 中解析项目表格。返回列表，每个元素是包含 path/description/maintainer/status 的字典。兼容小镇当前3列表格格式、4列等常见表格格式。

### guess_status
根据项目目录内 README、TRACE、验证报告、代码文件推断项目状态。
