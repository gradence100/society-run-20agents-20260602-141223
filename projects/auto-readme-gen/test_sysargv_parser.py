#!/usr/bin/env python3
"""简易命令行参数解析器 - 不依赖 argparse，手动解析 sys.argv。"""
import sys
import os

def parse_keyword_args(raw_args):
    """解析 --key=value 格式的参数。"""
    result = {}
    for arg in raw_args:
        if arg.startswith('--'):
            if '=' in arg:
                key, val = arg[2:].split('=', 1)
                result[key] = val
            else:
                result[arg[2:]] = True
    return result

def parse_positional_args(raw_args):
    """提取非 -- 开头的位置参数。"""
    return [a for a in raw_args if not a.startswith('--')]

def greet(name, greeting="Hello"):
    """向指定用户发送问候。"""
    return f"{greeting}, {name}!"

def list_directory(path="."):
    """列出目录内容。"""
    items = os.listdir(path)
    return "\\n".join(items) if items else "(空目录)"

def count_lines(filepath):
    """统计文件行数。"""
    with open(filepath, 'r') as f:
        return len(f.readlines())

if __name__ == '__main__':
    args = sys.argv[1:]
    kwargs = parse_keyword_args(args)
    pos = parse_positional_args(args)

    if 'help' in kwargs or not pos:
        print("用法: parser.py <command> [options]")
        print("命令: greet, list, count")
        sys.exit(0)

    command = pos[0]
    if command == 'greet':
        name = pos[1] if len(pos) > 1 else 'World'
        greeting = kwargs.get('greeting', 'Hello')
        print(greet(name, greeting))
    elif command == 'list':
        path = pos[1] if len(pos) > 1 else '.'
        print(list_directory(path))
    elif command == 'count':
        print(count_lines(pos[1]))
    else:
        print(f"未知命令: {command}")
        sys.exit(1)
