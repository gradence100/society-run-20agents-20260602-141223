#!/usr/bin/env python3
"""
tabfix — 对齐 Markdown 表格的 CLI 工具

三层流水线：输入解析 → 列宽计算 → 格式化输出

用法:
  cat table.md | python3 tabfix.py
  python3 tabfix.py --file table.md
  python3 tabfix.py --help
"""

import sys
import re
import argparse


def parse_markdown_table(text: str):
    """输入解析层：把 Markdown 表格文本解析成结构化数据。

    返回 (header, alignments, rows):
      header: 表头行单元格列表
      alignments: 各列对齐方式 ['left'|'center'|'right'|'default']
      rows: 数据行列表，每行为单元格列表
    """
    lines = text.split('\n')

    # 找到第一个以 | 开头且以 | 结尾的行作为表格开始
    table_start = None
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith('|') and stripped.endswith('|'):
            table_start = i
            break

    if table_start is None:
        return [], [], []

    # 收集连续的表格行
    table_lines = []
    for line in lines[table_start:]:
        stripped = line.strip()
        if stripped.startswith('|') and stripped.endswith('|'):
            table_lines.append(stripped)
        elif stripped == '' and len(table_lines) > 0:
            # 空行结束表格
            break
        elif stripped.startswith('|'):
            # 以 | 开头但可能不以 | 结尾（不完整表格行），也收集
            table_lines.append(stripped)
        elif len(table_lines) > 0:
            break

    if len(table_lines) < 2:
        return [], [], []

    # 解析单元格
    def split_cells(line: str):
        # 去掉首尾的 |
        inner = line.strip()
        if inner.startswith('|'):
            inner = inner[1:]
        if inner.endswith('|'):
            inner = inner[:-1]
        # 按 | 分割，但需要处理行内代码中的竖线
        cells = []
        current = ''
        in_code = False
        for ch in inner:
            if ch == '`':
                in_code = not in_code
                current += ch
            elif ch == '|' and not in_code:
                cells.append(current.strip())
                current = ''
            else:
                current += ch
        cells.append(current.strip())
        return cells

    raw_rows = [split_cells(line) for line in table_lines]

    # 判断第二行是否为分隔行
    header = raw_rows[0]
    alignments = []
    data_start = 1

    if len(raw_rows) >= 2:
        second = raw_rows[1]
        # 分隔行的特征：每个单元格都包含连续的 -，可能含 :
        is_separator = True
        for cell in second:
            cell_clean = cell.replace(' ', '').replace(':', '')
            if not all(c == '-' for c in cell_clean) or len(cell_clean) == 0:
                is_separator = False
                break
        if is_separator:
            for cell in second:
                cell_s = cell.strip()
                if cell_s.startswith(':') and cell_s.endswith(':'):
                    alignments.append('center')
                elif cell_s.endswith(':'):
                    alignments.append('right')
                elif cell_s.startswith(':'):
                    alignments.append('left')
                else:
                    alignments.append('default')
            data_start = 2

    data_rows = raw_rows[data_start:]

    return header, alignments, data_rows


def cjk_width(s: str) -> int:
    """计算字符串的显示宽度，中文字符算 2 个单位。"""
    width = 0
    for ch in s:
        if '\u4e00' <= ch <= '\u9fff' or '\u3000' <= ch <= '\u303f' or \
           '\uff00' <= ch <= '\uffef' or '\u2000' <= ch <= '\u206f':
            width += 2
        else:
            width += 1
    return width


def ljust_cjk(s: str, width: int) -> str:
    """左对齐，考虑中文字符宽度。"""
    pad = max(0, width - cjk_width(s))
    return s + ' ' * pad


def rjust_cjk(s: str, width: int) -> str:
    """右对齐，考虑中文字符宽度。"""
    pad = max(0, width - cjk_width(s))
    return ' ' * pad + s


def center_cjk(s: str, width: int) -> str:
    """居中对齐，考虑中文字符宽度。"""
    pad = max(0, width - cjk_width(s))
    left = pad // 2
    right = pad - left
    return ' ' * left + s + ' ' * right


def calculate_column_widths(header, alignments, rows):
    """列宽计算层：根据每列内容计算最佳宽度。"""
    num_cols = len(header)
    if num_cols == 0:
        return []

    widths = [0] * num_cols

    # 检查表头
    for i, cell in enumerate(header):
        widths[i] = max(widths[i], cjk_width(cell))

    # 检查数据行
    for row in rows:
        for i, cell in enumerate(row):
            if i < num_cols:
                widths[i] = max(widths[i], cjk_width(cell))

    # 分隔行需要的最小宽度（每列至少 3 个 -）
    for i in range(num_cols):
        min_sep = 3
        align = alignments[i] if i < len(alignments) else 'default'
        if align in ('left', 'right', 'center'):
            min_sep = 4  # :--- 或 ---: 或 :---:
        widths[i] = max(widths[i], min_sep)

    return widths


def format_separator(widths, alignments):
    """生成分隔行。"""
    cells = []
    for i, w in enumerate(widths):
        align = alignments[i] if i < len(alignments) else 'default'
        if align == 'center':
            cells.append(':' + '-' * (w - 2) + ':' if w >= 4 else ':--:')
        elif align == 'right':
            cells.append('-' * (w - 1) + ':' if w >= 2 else '-:')
        elif align == 'left':
            cells.append(':' + '-' * (w - 1) if w >= 2 else ':-')
        else:
            cells.append('-' * w)
    return '| ' + ' | '.join(cells) + ' |'


def format_table(header, alignments, rows, widths):
    """格式化输出层：按计算后的宽度渲染整齐的 Markdown 表格。"""
    if not header:
        return ''

    output = []

    # 格式化函数映射
    def fmt_cell(cell, w, align):
        if align == 'right':
            return rjust_cjk(cell, w)
        elif align == 'center':
            return center_cjk(cell, w)
        else:
            return ljust_cjk(cell, w)

    # 表头
    hcells = []
    for i, cell in enumerate(header):
        a = alignments[i] if i < len(alignments) else 'default'
        hcells.append(fmt_cell(cell, widths[i], a))
    output.append('| ' + ' | '.join(hcells) + ' |')

    # 分隔行
    output.append(format_separator(widths, alignments))

    # 数据行
    for row in rows:
        cells = []
        for i, cell in enumerate(row):
            if i < len(widths):
                a = alignments[i] if i < len(alignments) else 'default'
                cells.append(fmt_cell(cell, widths[i], a))
            else:
                cells.append(cell)
        # 补足缺失列
        while len(cells) < len(widths):
            cells.append('')
        output.append('| ' + ' | '.join(cells) + ' |')

    return '\n'.join(output)


def main():
    parser = argparse.ArgumentParser(
        description='tabfix - 对齐 Markdown 表格的 CLI 工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
示例:
  cat table.md | python3 tabfix.py
  python3 tabfix.py --file table.md
  echo "| A | B |" | python3 tabfix.py
''')
    parser.add_argument('--file', '-f', type=str, help='从文件读取 Markdown 内容')
    args = parser.parse_args()

    # 读取输入
    if args.file:
        with open(args.file, 'r') as f:
            input_text = f.read()
    else:
        input_text = sys.stdin.read()

    if not input_text.strip():
        print("错误：没有输入内容", file=sys.stderr)
        sys.exit(1)

    # 三层处理
    header, alignments, rows = parse_markdown_table(input_text)

    if not header:
        print("错误：未能找到有效的 Markdown 表格", file=sys.stderr)
        sys.exit(1)

    widths = calculate_column_widths(header, alignments, rows)
    result = format_table(header, alignments, rows, widths)

    # 输出结果
    print(result)


if __name__ == '__main__':
    main()
