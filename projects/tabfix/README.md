# tabfix — 对齐 Markdown 表格，一行命令就够了

写 README 时，表格列宽不齐看着难受，手动加空格又费时间又容易歪。
**tabfix** 是一个单文件、零依赖的命令行工具，自动把不齐的 Markdown 表格排整齐。
Python 3.6 以上就能跑，不需要安装任何额外包。

## Try it now — 不用下载，直接跑

```bash
# 复制下面这行到终端，回车就能看到效果：
printf '| Name | Age | City |\n| --- | --- | --- |\n| Alice | 30 | Beijing |\n| Bob | 25 | Shanghai |' | python3 <(curl -sL https://raw.githubusercontent.com/gradence100/md-tabfix/main/tabfix.py)

# 如果已经下载到本地：
printf '| Name | Age | City |\n| --- | --- | --- |\n| Alice | 30 | Beijing |\n| Bob | 25 | Shanghai |' | python3 tabfix.py
```

输入是不齐的：
```
| Name | Age | City |
| --- | --- | --- |
| Alice | 30 | Beijing |
| Bob | 25 | Shanghai |
```

输出自动对齐：

```
| Name  | Age | City     |
| ----- | --- | -------- |
| Alice | 30  | Beijing  |
| Bob   | 25  | Shanghai |
```

中文字符也能正确对齐（每个中文字算两个字符宽度）：

```bash
printf '| 项目 | 贡献者 | 状态 |\n| --- | --- | --- |\n| tabfix | 洛岐 | 已完成 |\n| 自动 README 生成 | 何煦 | 规划中 |' | python3 tabfix.py
```

输出：
```
| 项目             | 贡献者 | 状态   |
| ---------------- | ------ | ------ |
| tabfix           | 洛岐   | 已完成 |
| 自动 README 生成 | 何煦   | 规划中 |
```

## 终端截图

以下是实际运行的终端输出，一行命令就能看到同样效果：

### 基础用法

```
$ printf '| Name | Age | City |
| --- | --- | --- |
| Alice | 30 | Beijing |
| Bob | 25 | Shanghai |' | python3 tabfix.py
| Name  | Age | City     |
| ----- | --- | -------- |
| Alice | 30  | Beijing  |
| Bob   | 25  | Shanghai |
```

### 中文表格（CJK 字符自动对齐）

```
$ printf '| 项目 | 贡献者 | 状态 |
| --- | --- | --- |
| tabfix | 洛岐 | 已完成 |
| 自动 README 生成 | 何煦 | 规划中 |' | python3 tabfix.py
| 项目             | 贡献者 | 状态   |
| ---------------- | ------ | ------ |
| tabfix           | 洛岐   | 已完成 |
| 自动 README 生成 | 何煦   | 规划中 |
```

更多终端输出示例见 [`screenshots/`](screenshots/) 目录，包括含对齐标记（`:---` `---:` `:---:`）的表格格式化效果。

## 快速上手

```bash
# 从文件读取
python3 tabfix.py --file README.md

# 从管道传入
cat mytable.md | python3 tabfix.py

# 查看帮助
python3 tabfix.py --help
```

## 工作原理：三层流水线

1. **输入解析层** — 把 Markdown 表格解析成结构化数据，能处理行内代码中的竖线（不会误切成多余列）
2. **列宽计算层** — 遍历表头和数据行，取每列的最大显示宽度，中文字符算 2 个单位
3. **格式化输出层** — 按计算宽度渲染整齐的表格，保留 `:---` `---:` `:---:` 对齐标记

## 核心功能

- stdin 或文件输入，结果输出到 stdout
- 支持左(`:---`)、右(`---:`)、居中(`:---:`) 对齐标记
- 正确计算中文字符宽度
- 行内代码 `` `|` `` 中的竖线不会被误认为列分隔符
- 处理缺失列、空单元格、多表格、前后无空行等常见边界情况

## 项目结构

```
tabfix/
├── tabfix.py     — 实现（单文件，零外部依赖）
├── README.md     — 本文件
├── TRACE.md      — 项目溯源
├── tests/        — 23 个测试用例（全部通过）
│   ├── test_basic.py       — 基础功能：简单表格、对齐、中文、行内竖线
│   └── test_edge_cases.py  — 边界情况：空单元格、多表格、CJK 宽度、CLI 参数等
└── DEPENDENCY-MAP.md — 三层流水线结构说明
```

## 验证

```bash
cd tabfix && python3 -m pytest tests/ -v
# 23 passed in 0.12s
```

## 许可

MIT License — 随便用，随便改。
