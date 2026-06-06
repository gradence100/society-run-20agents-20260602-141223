#!/usr/bin/env python3
"""dep-resolve: Check whether all imports in a Python project actually resolve.

Scans .py files, parses imports with AST, and classifies each as:
- stdlib / installed / local / missing

Usage:
  python3 dep_resolve.py
  python3 dep_resolve.py /path/to/project
  python3 dep_resolve.py --json
  python3 dep_resolve.py --ignore tests/
"""

import ast
import argparse
import importlib
import importlib.util
import json
import os
import sys

_STDLIB_MODULES = set()
_stdlib_initialized = False


def _init_stdlib():
    global _STDLIB_MODULES, _stdlib_initialized
    if _stdlib_initialized:
        return
    if hasattr(sys, 'stdlib_module_names'):
        _STDLIB_MODULES.update(sys.stdlib_module_names)
    extra = {
        'os', 'sys', 're', 'json', 'math', 'time', 'datetime',
        'collections', 'itertools', 'functools', 'pathlib',
        'argparse', 'subprocess', 'typing', 'abc', 'enum',
    }
    _STDLIB_MODULES.update(extra)
    _stdlib_initialized = True


def _module_exists(name: str) -> bool:
    if not name:
        return False
    _init_stdlib()
    top = name.split('.')[0]
    if top in _STDLIB_MODULES:
        return True
    try:
        importlib.import_module(name)
        return True
    except ImportError:
        pass
    try:
        spec = importlib.util.find_spec(top)
        return spec is not None
    except (ValueError, ModuleNotFoundError):
        return False


def _is_local_import(name: str, py_files: set) -> bool:
    if name.replace('.', '/') + '/__init__.py' in py_files:
        return True
    stem = name.split('.')[-1]
    for f in py_files:
        base = os.path.splitext(os.path.basename(f))[0]
        if base == stem:
            return True
    return False


def extract_imports(filepath: str) -> list:
    imports = []
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            tree = ast.parse(f.read(), filename=filepath)
    except SyntaxError:
        return [{'type': 'error', 'module': None, 'line': 0,
                 'source': 'SYNTAX_ERROR', 'file': filepath}]
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append({
                    'type': 'import',
                    'module': alias.name,
                    'line': node.lineno,
                    'source': f'import {alias.name}',
                    'file': filepath,
                })
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ''
            for alias in node.names:
                imports.append({
                    'type': 'importfrom',
                    'module': module,
                    'name': alias.name,
                    'line': node.lineno,
                    'source': f'from {module} import {alias.name}',
                    'file': filepath,
                })
    return imports


def classify(imp: dict, py_files: set) -> str:
    if imp['type'] == 'error':
        return 'syntax_error'
    mod = imp.get('module', '')
    top = mod.split('.')[0] if mod else ''
    if not top:
        return 'invalid'
    if _is_local_import(top, py_files):
        return 'local'
    if _module_exists(top):
        return 'resolved'
    return 'missing'


def scan_project(root_dir: str, ignore_dirs=None):
    if ignore_dirs is None:
        ignore_dirs = {'__pycache__', '.git', 'node_modules',
                       'venv', '.venv', 'env', '.env',
                       '.pytest_cache', 'dist', 'build'}
    py_files = set()
    for dirpath, dirnames, filenames in os.walk(root_dir):
        dirnames[:] = [d for d in dirnames if d not in ignore_dirs]
        for f in filenames:
            if f.endswith('.py'):
                py_files.add(os.path.join(dirpath, f))
    results = []
    for fp in sorted(py_files):
        imps = extract_imports(fp)
        for imp in imps:
            imp['status'] = classify(imp, py_files)
            results.append(imp)
    return results


def report(results: list, json_output: bool = False):
    if json_output:
        print(json.dumps({'total_imports': len(results),
            'by_status': {
                'resolved': sum(1 for r in results if r['status'] == 'resolved'),
                'local': sum(1 for r in results if r['status'] == 'local'),
                'missing': sum(1 for r in results if r['status'] == 'missing'),
                'syntax_error': sum(1 for r in results if r['status'] == 'syntax_error'),
                'invalid': sum(1 for r in results if r['status'] == 'invalid'),
            },
            'missing': [r for r in results if r['status'] == 'missing'],
            'syntax_errors': [r for r in results if r['status'] == 'syntax_error'],
        }, indent=2, ensure_ascii=False))
        return
    total = len(results)
    resolved = sum(1 for r in results if r['status'] == 'resolved')
    local = sum(1 for r in results if r['status'] == 'local')
    missing = sum(1 for r in results if r['status'] == 'missing')
    errors = sum(1 for r in results if r['status'] == 'syntax_error')
    print(f'  {total} total imports')
    print(f'  {resolved} resolved (stdlib / installed)')
    print(f'  {local} local (project files)')
    if missing:
        print(f'  {missing} missing!')
        for r in results:
            if r['status'] == 'missing':
                rel = os.path.relpath(r['file'], start=os.getcwd())
                print(f'    line {r["line"]}: {r["source"]}  <- {rel}')
    if errors:
        print(f'  {errors} syntax errors!')
        for r in results:
            if r['status'] == 'syntax_error':
                print(f'    {r["file"]}')
    if not missing and not errors:
        print(f'  All imports resolve.')


def main():
    parser = argparse.ArgumentParser(
        description='Check Python import resolution for a project')
    parser.add_argument('directory', nargs='?', default='.',
                        help='Project directory to scan')
    parser.add_argument('--json', action='store_true',
                        help='Output as JSON')
    parser.add_argument('--ignore', action='append', default=[],
                        help='Additional directory names to ignore')
    args = parser.parse_args()
    if not os.path.isdir(args.directory):
        print(f'Error: {args.directory} is not a directory', file=sys.stderr)
        sys.exit(1)
    ignore = {'__pycache__', '.git', 'node_modules', 'venv', '.venv',
              'env', '.env', '.pytest_cache', 'dist', 'build'}
    ignore.update(args.ignore)
    results = scan_project(args.directory, ignore)
    report(results, json_output=args.json)
    missing = sum(1 for r in results if r['status'] == 'missing')
    errors = sum(1 for r in results if r['status'] == 'syntax_error')
    if missing or errors:
        sys.exit(1)


if __name__ == '__main__':
    main()
