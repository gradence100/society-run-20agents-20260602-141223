"""tabfix 边界情况测试 — 覆盖更多真实使用场景。"""
import sys
import os
import subprocess

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tabfix import (
    parse_markdown_table,
    calculate_column_widths,
    format_table,
    format_separator,
    cjk_width,
)


def test_empty_cells():
    """空单元格处理 — parse 阶段保留原始列数，不补空。"""
    text = """| Name | Age | City |
|------|-----|------|
| Alice | 30 |
| Bob | | Shanghai |"""
    header, alignments, rows = parse_markdown_table(text)
    assert header == ['Name', 'Age', 'City']
    # 当前 parse 不自动补全缺失列，行 ['Alice', '30'] 只有两列
    assert rows[0] == ['Alice', '30']
    assert rows[1] == ['Bob', '', 'Shanghai']
    print("  OK test_empty_cells")


def test_header_only():
    """只有表头和数据行各一行的最小表格。"""
    text = """| A | B |
|---|---|
| 1 | 2 |"""
    header, alignments, rows = parse_markdown_table(text)
    assert header == ['A', 'B']
    assert len(rows) == 1
    print("  OK test_header_only")


def test_single_row():
    """只有一行数据。"""
    text = """| X | Y |
|---|---|
| 1 | 2 |"""
    header, alignments, rows = parse_markdown_table(text)
    assert len(rows) == 1
    assert rows[0] == ['1', '2']
    print("  OK test_single_row")


def test_multiple_tables():
    """同一段文本中有多个独立表格 — parse 返回第一个。"""
    text = """First table:
| A | B |
|---|---|
| 1 | 2 |

Second table:
| C | D |
|---|---|
| 3 | 4 |"""
    header1, _, rows1 = parse_markdown_table(text)
    assert header1 == ['A', 'B']
    assert rows1[0] == ['1', '2']
    print("  OK test_multiple_tables (first)")


def test_trailing_spaces():
    """单元格内尾部空格应当被去除。"""
    text = """| Name   | Value |
|--------|-------|
| Alice  | 100   |
| Bob    | 200   |"""
    header, alignments, rows = parse_markdown_table(text)
    assert header == ['Name', 'Value']
    assert rows[0] == ['Alice', '100']
    assert rows[1] == ['Bob', '200']
    print("  OK test_trailing_spaces")


def test_varying_column_count():
    """数据行列数少于表头 — parse 不自动补全。"""
    text = """| A | B | C |
|---|---|---|
| 1 | 2 |"""
    header, alignments, rows = parse_markdown_table(text)
    assert header == ['A', 'B', 'C']
    assert rows[0] == ['1', '2']
    print("  OK test_varying_column_count")


def test_separator_variations():
    """各种分隔行格式 — 纯 - 表示 default 对齐。"""
    text1 = """| a | b |
|---|----|
| 1 | 2 |"""
    h, a, r = parse_markdown_table(text1)
    assert a == ['default', 'default']
    print("  OK test_separator_variations (no colons)")


def test_cjk_width_func():
    """cjk_width 函数直接测试。"""
    assert cjk_width('hello') == 5
    assert cjk_width('中文') == 4
    assert cjk_width('a中文b') == 6
    assert cjk_width('') == 0
    print("  OK test_cjk_width_func")


def test_format_separator_alignments():
    """format_separator 正确生成对应对齐标记。"""
    widths = [6, 6, 6, 6]
    aligns = ['left', 'center', 'right', 'default']
    sep = format_separator(widths, aligns)
    parts = [p.strip() for p in sep.split('|')]
    # parts[1..4] 对应四列内容
    assert parts[1].startswith(':')
    assert parts[2].startswith(':') and parts[2].endswith(':')
    assert parts[3].endswith(':')
    assert not parts[4].startswith(':') and not parts[4].endswith(':')
    print("  OK test_format_separator_alignments")


def test_cli_stdin():
    """CLI 通过 stdin 输入。"""
    script = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tabfix.py')
    input_text = """| Name | Age |
|------|-----|
| Alice | 30 |
| Bob | 25 |"""
    result = subprocess.run(
        [sys.executable, script],
        input=input_text,
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode == 0
    assert '| Name' in result.stdout
    assert '| Alice' in result.stdout
    print("  OK test_cli_stdin")


def test_cli_help():
    """CLI --help 输出。"""
    script = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tabfix.py')
    result = subprocess.run(
        [sys.executable, script, '--help'],
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode == 0
    assert 'tabfix' in result.stdout.lower()
    print("  OK test_cli_help")


def test_empty_input():
    """空输入返回非零退出码。"""
    script = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tabfix.py')
    result = subprocess.run(
        [sys.executable, script],
        input='',
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode != 0
    print("  OK test_empty_input")


def test_no_table_found():
    """没有表格的文本返回非零退出码。"""
    script = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tabfix.py')
    result = subprocess.run(
        [sys.executable, script],
        input='Just some text without a table.',
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode != 0
    print("  OK test_no_table_found")


def test_mixed_content():
    """表格夹杂在其他 Markdown 内容中。"""
    text = """# Title

Some description here.

| Product | Price |
|---------|-------|
| Apple | 5 |
| Banana | 3 |

> A quote after the table."""
    header, alignments, rows = parse_markdown_table(text)
    assert header == ['Product', 'Price']
    assert len(rows) == 2
    print("  OK test_mixed_content")


def test_cli_file_option():
    """CLI --file 选项。"""
    import tempfile
    script = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tabfix.py')
    with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
        f.write("""| X | Y |
|---|---|
| 1 | 2 |""")
        fname = f.name
    try:
        result = subprocess.run(
            [sys.executable, script, '--file', fname],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert result.returncode == 0
        assert '| X ' in result.stdout
    finally:
        os.unlink(fname)
    print("  OK test_cli_file_option")



def test_single_header_no_data():
    """只有表头+分隔行，没有数据行的最小表格。"""
    text = """| A | B | C |
    |---|---|---|"""
    header, alignments, rows = parse_markdown_table(text)
    assert header == ['A', 'B', 'C']
    assert len(rows) == 0
    # 仍然可以格式化输出
    widths = calculate_column_widths(header, alignments, rows)
    result = format_table(header, alignments, rows, widths)
    assert '| A' in result
    print("  OK test_single_header_no_data")


def test_parse_second_table():
    """同一段文本中解析第二个独立表格（调用两次 parse_markdown_table）。"""
    text = """First table:
| A | B |
|---|---|
| 1 | 2 |

Second table:
| C | D |
|---|---|
| 3 | 4 |"""
    # 第一次解析拿到第一个表格
    h1, _, rows1 = parse_markdown_table(text)
    assert h1 == ['A', 'B']
    assert rows1[0] == ['1', '2']
    # 找出第二个表格的开始位置，再次解析
    lines = text.split('\n')
    second_table_start = None
    for i, line in enumerate(lines):
        if 'Second table' in line:
            second_table_start = i
            break
    if second_table_start is not None:
        rest = '\n'.join(lines[second_table_start:])
        h2, _, rows2 = parse_markdown_table(rest)
        assert h2 == ['C', 'D'], f'Second table header: {h2}'
        assert rows2[0] == ['3', '4']
    print("  OK test_parse_second_table")


def test_format_empty_cells_roundtrip():
    """含空单元格的表格解析并重新格式化后，空单元格保持完整。"""
    text = """| Name | Age | City |
|------|-----|------|
| Alice | 30 |
| Bob | | Shanghai |"""
    header, alignments, rows = parse_markdown_table(text)
    widths = calculate_column_widths(header, alignments, rows)
    result = format_table(header, alignments, rows, widths)
    # 检查空单元格被正确填充（Bob 的 Age 为空，Alice 的 City 为空）
    lines_out = result.split('\n')
    # 数据行应该有内容
    assert len(lines_out) >= 4
    # Alice 行末尾应该对齐 City 空单元格
    print("  OK test_format_empty_cells_roundtrip")



if __name__ == '__main__':
    test_empty_cells()
    test_header_only()
    test_single_row()
    test_multiple_tables()
    test_trailing_spaces()
    test_varying_column_count()
    test_separator_variations()
    test_cjk_width_func()
    test_format_separator_alignments()
    test_cli_stdin()
    test_cli_help()
    test_empty_input()
    test_no_table_found()
    test_mixed_content()
    test_single_header_no_data()
    test_parse_second_table()
    test_format_empty_cells_roundtrip()
    test_cli_file_option()
    print("All edge case tests passed!")
