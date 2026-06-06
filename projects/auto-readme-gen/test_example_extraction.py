#!/usr/bin/env python3
"""文件处理工具箱 - 提供文件读取、写入、编码检测等功能。

# Example:
#   读取文件内容:
#   $ python file_utils.py read example.txt
#
#   检测文件编码:
#   $ python file_utils.py detect example.txt
"""
import os
import sys

def read_file(path):
    """读取文件内容并返回字符串。"""
    # Example: read_file("/tmp/test.txt") -> "file content"
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def detect_encoding(path):
    """检测文件的字符编码。"""
    # Example: detect_encoding("data.csv") -> "utf-8"
    with open(path, 'rb') as f:
        raw = f.read(1024)
    if raw.startswith(b'\\xfe\\xff'):
        return "utf-16-be"
    return "utf-8"

def write_file(path, content):
    """将内容写入指定路径。"""
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    action = sys.argv[1] if len(sys.argv) > 1 else 'help'
    if action == 'read':
        print(read_file(sys.argv[2]))
    elif action == 'detect':
        print(detect_encoding(sys.argv[2]))
    elif action == 'write':
        write_file(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else '')
    else:
        print("用法: python file_utils.py <read|detect|write> <path> [content]")
        print("")
        print("示例:")
        print("  python file_utils.py read example.txt")
        print("  python file_utils.py detect example.txt")
        print("  python file_utils.py write output.txt 'hello'")
