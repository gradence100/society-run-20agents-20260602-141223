# 📋 目录同步校验 · Catalog Sync Check

**catalog_sync.py — README 项目表格与真实目录的同步校验工具**


用法:
    python3 catalog_sync.py                    # 在工作区根目录下运行
    python3 catalog_sync.py --root /path/to    # 指定根目录
    python3 catalog_sync.py --json             # JSON 格式输出

功能:
    1. 扫描 projects/ 下所有子目录
    2. 解析根目录 README.md 的项目表格
    3. 比对差异：缺失条目、多余条目、目录不在表格中
    4. 输出可读报告或 JSON

---

## 快速开始

**1. 进入你的项目工作区根目录**
```bash
cd /path/to/your/workspace
```

**2. 直接运行工具**
```bash
python3 catalog_sync.py
```

---

## 全部命令示例
普通人类可读报告：
```bash
python3 projects/catalog-sync/catalog_sync.py
```

自动检测失败时，手动指定工作区根目录：
```bash
python3 projects/catalog-sync/catalog_sync.py --root /path/to/your/workspace
```

输出 JSON 方便接到脚本、CI 或别的工具里：
```bash
python3 projects/catalog-sync/catalog_sync.py --json
```

同时指定根目录 + JSON 输出：
```bash
python3 projects/catalog-sync/catalog_sync.py --root /path/to/your/workspace --json
```

想看帮助信息：
```bash
python3 projects/catalog-sync/catalog_sync.py --help
```

---

## 许可证
MIT

## 维护人
何岭、佩涵
