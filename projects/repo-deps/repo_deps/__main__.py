#!/usr/bin/env python3
"""repo-deps CLI: Generate an interactive dependency graph for a Python project.

Usage:
    python -m repo_deps /path/to/project
    python -m repo_deps /path/to/project -o deps.html
    python -m repo_deps /path/to/project --json-only -o graph.json
"""

import argparse
import json
import sys
from pathlib import Path

from repo_deps.scanner import scan_project
from repo_deps.html import generate_html


def main():
    parser = argparse.ArgumentParser(
        description='Generate an interactive dependency graph for a Python project.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''\
examples:
  %% python -m repo_deps .
  %% python -m repo_deps /path/to/project -o deps.html
  %% python -m repo_deps . --json-only -o graph.json
        ''')
    parser.add_argument('directory', type=str,
                        help='Root directory of the Python project to scan')
    parser.add_argument('-o', '--output', type=str, default=None,
                        help='Output file path (default: deps.html in the project directory)')
    parser.add_argument('--json-only', action='store_true',
                        help='Output raw JSON graph data instead of HTML')
    parser.add_argument('--skip', type=str, default='',
                        help='Extra comma-separated directory names to skip')
    parser.add_argument('--title', type=str, default='repo-deps',
                        help='Title for the HTML page')

    args = parser.parse_args()

    target_dir = Path(args.directory).resolve()
    if not target_dir.is_dir():
        print(f"Error: {target_dir} is not a directory", file=sys.stderr)
        sys.exit(1)

    # Build skip set
    skip_dirs = {'__pycache__', '.git', '.hg', '.svn', 'node_modules',
                 'venv', '.venv', 'env', '.env', 'dist', 'build',
                 '.egg-info', '.mypy_cache', '.pytest_cache'}
    if args.skip:
        for name in args.skip.split(','):
            name = name.strip()
            if name:
                skip_dirs.add(name)

    # Scan
    try:
        result = scan_project(target_dir, skip_dirs)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    # Default output path
    if args.output:
        output_path = Path(args.output)
    elif args.json_only:
        output_path = target_dir / 'repo-deps.json'
    else:
        output_path = target_dir / 'repo-deps.html'

    if args.json_only:
        # Output JSON
        json_output = json.dumps(result, ensure_ascii=False, indent=2)
        if args.output == '-':
            print(json_output)
        else:
            output_path.write_text(json_output, encoding='utf-8')
            print(f"Written to {output_path}")
    else:
        # Generate HTML
        html = generate_html(result['modules'], result['edges'], title=args.title)
        if args.output == '-':
            print(html)
        else:
            output_path.write_text(html, encoding='utf-8')
            print(f"Written to {output_path}")

    # Print summary
    modules_count = len(result['modules'])
    edges_count = len(result['edges'])
    externals = result.get('externals', [])
    print(f"Found {modules_count} modules, {edges_count} internal dependencies", end='')
    if externals:
        print(f", {len(externals)} external packages", end='')
    print()


if __name__ == '__main__':
    main()
