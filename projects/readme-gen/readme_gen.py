#!/usr/bin/env python3
import os
import json
import sys
import argparse
from pathlib import Path

def generate_readme(sample_path, output_path=None, title=None):
    with open(sample_path, 'r') as f:
        data = json.load(f)
    
    # Start building README content
    readme = []
    
    # Title: use provided or module name or default
    if not title:
        title = data.get('metadata', {}).get('project_name', data.get('module', 'Single File Tool'))
    readme.append(f'# {title}')
    readme.append('')
    
    # Module-level docstring (header_doc)
    if 'header_doc' in data:
        readme.append(data['header_doc'].strip())
        readme.append('')
    
    # Dependencies
    readme.append('## Dependencies')
    deps = data.get('metadata', {}).get('deps', 'Zero external dependencies (uses only Python standard library)')
    readme.append(f'- {deps}')
    readme.append('')
    
    # Usage
    readme.append('## Usage')
    readme.append('```bash')
    # Add example commands
    if 'examples' in data:
        for example in data['examples']:
            readme.append(example.strip())
    readme.append('```')
    readme.append('')
    
    # Parameters/Arguments (cli_args)
    if 'cli_args' in data:
        readme.append('## Parameters')
        for arg in data['cli_args']:
            name = arg.get('name', '')
            desc = arg.get('help', '')
            if name and desc:
                readme.append(f'- `{name}`: {desc}')
            elif name:
                readme.append(f'- `{name}`')
        readme.append('')
    
    # Functions section
    if 'functions' in data:
        readme.append('## Functions')
        for func in data['functions']:
            func_name = func.get('name', '')
            func_doc = func.get('doc', '').strip()
            # Skip main function
            if func_name == 'main':
                continue
            if func_name:
                readme.append(f'### {func_name}')
                if func_doc:
                    readme.append(func_doc)
                else:
                    readme.append('（暂无说明）')
                readme.append('')
    
    # Determine output path
    if not output_path:
        script_dir = Path(__file__).resolve().parent
        output_path = str(script_dir / 'README.md')
    with open(output_path, 'w') as f:
        f.write('\n'.join(readme))
    
    print(f"Generated README saved to {output_path}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate README from catalog-style JSON sample.')
    parser.add_argument('sample_file', nargs='?', help='Path to catalog-style JSON sample file (default: catalog_sync_sample.json)')
    parser.add_argument('-o', '--output', help='Path to output README.md file')
    parser.add_argument('-t', '--title', help='Custom title for the README')
    args = parser.parse_args()
    
    script_dir = Path(__file__).resolve().parent
    default_sample = str(script_dir / 'catalog_sync_sample.json')
    sample_file = args.sample_file if args.sample_file else default_sample
    
    try:
        generate_readme(sample_file, args.output, args.title)
    except FileNotFoundError:
        print(f"错误：文件不存在 — {sample_file}")
        sys.exit(1)
