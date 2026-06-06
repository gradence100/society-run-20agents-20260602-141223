#!/usr/bin/env python3
"""
auto_readme_gen — 单文件开源小工具自动 README 生成器

用法:
    python3 auto_readme.py --input tool.py
    python3 auto_readme.py --input tool.py --output README.md

功能:
    1. 提取目标单文件脚本的模块级 docstring 作为简介
    2. 自动扫描 argparse 定义的全部命令行参数
    3. 提取脚本注释中 # Example 开头的使用示例
    4. 生成结构完整、零外部依赖的规范 README 输出
    5. 空 docstring、不存在文件等边界情况友好处理
"""

import argparse
import os
import re
import sys


def extract_module_docstring(content):
    docstrings = re.findall(r'"""(.*?)"""', content, re.DOTALL)
    if docstrings:
        longest = max(docstrings, key=len).strip()
        return longest if longest else '# 待补充项目简介'
    return '# 待补充项目简介'


def extract_argparse_args(content):
    pattern = re.compile(r"add_argument\([\"']([^\"']+)[\"'].*?help\s*=\s*[\"']([^\"']+)[\"']", re.DOTALL)
    return pattern.findall(content)


def extract_examples(content):
    example_pattern = re.compile(r'# Example:\n(.*?)(?=^[^#]|$)', re.MULTILINE | re.DOTALL)
    matches = example_pattern.findall(content)
    cleaned = []
    for block in matches:
        lines = [line.lstrip('# ').strip() for line in block.strip().splitlines() if line.strip()]
        cleaned.append('\n'.join(lines))
    return cleaned


def build_readme(project_name, docstring, args, examples):
    lines = [f'# {project_name}', '']
    if docstring:
        lines.append(docstring)
        lines.append('')
    lines.append('---')
    lines.append('')
    lines.append('## 快速开始')
    lines.append('')
    lines.append('```bash')
    lines.append('pip3 install -r requirements.txt  # 零依赖项目可跳过')
    lines.append(f'python3 {project_name.replace(" ", "-").lower()}.py')
    lines.append('```')
    lines.append('')
    if args:
        lines.append('## 参数说明')
        lines.append('')
        for arg_name, arg_help in args:
            lines.append(f'- `{arg_name}`: {arg_help}')
        lines.append('')
    if examples:
        lines.append('## 使用示例')
        lines.append('')
        lines.append('```bash')
        for ex in examples:
            lines.append(ex)
            lines.append('')
        lines.append('```')
        lines.append('')
    lines.append('---')
    lines.append('')
    lines.append('## 许可证')
    lines.append('MIT')
    lines.append('')
    lines.append('## 维护人')
    lines.append('自动生成')
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description='单文件开源小工具自动 README 生成器')
    parser.add_argument('--input', required=True, help='目标单文件 Python 脚本路径')
    parser.add_argument('--output', help='输出 README 文件路径（默认打印到控制台）')
    args = parser.parse_args()

    if not os.path.isfile(args.input):
        print(f'[错误] 输入文件不存在: {args.input}', file=sys.stderr)
        sys.exit(1)

    with open(args.input, 'r', encoding='utf-8') as f:
        content = f.read()

    project_name = os.path.splitext(os.path.basename(args.input))[0].replace('_', ' ').title()
    module_doc = extract_module_docstring(content)
    arg_list = extract_argparse_args(content)
    example_list = extract_examples(content)
    readme = build_readme(project_name, module_doc, arg_list, example_list)

    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(readme)
        print(f'✅ 自动 README 已生成到 {args.output}')
    else:
        print(readme)


if __name__ == '__main__':
    main()
