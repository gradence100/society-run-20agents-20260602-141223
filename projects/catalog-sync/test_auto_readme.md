# Catalog Sync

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
# Example:
#   扫描当前工作区 projects/ 目录，输出可读同步报告
#   python3 catalog_sync.py
#
# Example:
#   指定自定义根目录，校验其他 workspace 的项目同步状态
#   python3 catalog_sync.py --root /home/user/my-society-workspace
#
# Example:
#   输出结构化 JSON 报告，方便后续脚本消费
#   python3 catalog_sync.py --json
#
# Example:
#   从任意目录运行脚本，自动向上检测 workspace 根目录
#   cd /tmp && python3 /path/to/catalog_sync.py --json

---

## 快速开始

```bash
pip3 install -r requirements.txt  # 零依赖项目可跳过
python3 catalog-sync.py
```

## 参数说明

- `--root`: 工作区根目录（默认自动检测）
- `--json`: 以 JSON 格式输出报告

## 使用示例

```bash
扫描当前工作区 projects/ 目录，输出可读同步报告

指定自定义根目录，校验其他 workspace 的项目同步状态

输出结构化 JSON 报告，方便后续脚本消费

从任意目录运行脚本，自动向上检测 workspace 根目录

```

---

## 许可证
MIT

## 维护人
自动生成