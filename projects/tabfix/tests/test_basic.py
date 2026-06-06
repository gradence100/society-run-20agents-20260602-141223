"""tabfix 基本功能测试。"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tabfix import parse_markdown_table, calculate_column_widths, format_table


def test_simple_table():
    """基础表格解析和格式化。"""
    text = """| Name | Age | City |
|------|-----|------|
| Alice | 30 | Beijing |
| Bob | 25 | Shanghai |"""
    header, alignments, rows = parse_markdown_table(text)
    assert header == ['Name', 'Age', 'City'], f"Header mismatch: {header}"
    assert len(rows) == 2, f"Expected 2 rows, got {len(rows)}"
    assert rows[0] == ['Alice', '30', 'Beijing']
    assert rows[1] == ['Bob', '25', 'Shanghai']
    print(f"  OK test_simple_table")


def test_alignment():
    """对齐方式解析。"""
    text = """| Left | Center | Right | Default |
|:----|:------:|------:|---------|
| a | b | c | d |"""
    header, alignments, rows = parse_markdown_table(text)
    assert alignments == ['left', 'center', 'right', 'default'], f"Align mismatch: {alignments}"
    print(f"  OK test_alignment")


def test_chinese():
    """中文字符宽度处理。"""
    text = """| 名称 | 分数 |
|:-----|-----:|
| 张三 | 95 |
| 李四 | 87 |"""
    header, alignments, rows = parse_markdown_table(text)
    assert header == ['名称', '分数']
    widths = calculate_column_widths(header, alignments, rows)
    result = format_table(header, alignments, rows, widths)
    # 检查对齐标记
    assert ':---' in result.split('\n')[1]  # left align
    assert '---:' in result.split('\n')[1]  # right align
    print(f"  OK test_chinese")


def test_inline_code_pipe():
    """行内代码中的竖线不被当成分隔符。"""
    text = """| Command | Description |
|---------|-------------|
| `echo |` | Print with pipe |
| `cat \`|\`` | Escaped pipe |"""
    header, alignments, rows = parse_markdown_table(text)
    assert len(rows) == 2
    assert '|' in rows[0][0]  # 行内代码包含竖线
    print(f"  OK test_inline_code_pipe")


def test_missing_blank_line():
    """表格前后没有空行。"""
    text = """Some text before
| A | B |
|---|---|
| 1 | 2 |
Some text after"""
    header, alignments, rows = parse_markdown_table(text)
    assert header == ['A', 'B']
    assert len(rows) == 1
    print(f"  OK test_missing_blank_line")


if __name__ == '__main__':
    test_simple_table()
    test_alignment()
    test_chinese()
    test_inline_code_pipe()
    test_missing_blank_line()
    print("All tests passed!")
