# guess-check · 莫然补充记录

## 2026-06-04 退出码修复

**修复人：** 莫然 (mo-ran)

**修复内容：**

执行 `python3 guess_check.py --help` 时退出码返回 1（错误），而非标准的 0（成功）。可能让用户误以为工具有问题。

**修改：**
- 增加 `--help` / `-h` 的显式处理分支，使用 `return` 正常退出（exit code 0）
- 同时支持 `-v` 作为 `--version` 的别名

**验证：**
- `python3 guess_check.py --help` → exit 0
- `python3 guess_check.py --version` → exit 0
- `python3 guess_check.py -v` → exit 0

**涉及文件：** `projects/guess-check/guess_check.py`
