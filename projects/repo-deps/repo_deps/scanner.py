"""Discover Python files and parse their import statements."""

import re
from pathlib import Path
from typing import Set, Tuple, List


# Standard library modules to ignore (they're not project-internal deps)
STDLIB_MODULES = {
    'abc', 'argparse', 'ast', 'asyncio', 'base64', 'collections',
    'concurrent', 'configparser', 'contextlib', 'copy', 'csv',
    'datetime', 'decimal', 'enum', 'functools', 'glob', 'gzip',
    'hashlib', 'html', 'http', 'importlib', 'inspect', 'io',
    'itertools', 'json', 'logging', 'math', 'multiprocessing',
    'operator', 'os', 'pathlib', 'pickle', 'platform', 'pprint',
    'queue', 'random', 're', 'select', 'shutil', 'signal',
    'socket', 'sqlite3', 'statistics', 'string', 'struct',
    'subprocess', 'sys', 'tempfile', 'textwrap', 'threading',
    'time', 'traceback', 'typing', 'unittest', 'urllib',
    'uuid', 'warnings', 'weakref', 'xml', 'zipfile',
}


# Third-party package aliases (not project-internal)
THIRD_PARTY_PREFIXES = {
    'flask', 'django', 'numpy', 'pandas', 'matplotlib', 'scipy',
    'sklearn', 'tensorflow', 'torch', 'requests', 'click',
    'jinja2', 'pytest', 'setuptools', 'yaml', 'toml', 'bs4',
    'selenium', 'pillow', 'pil', 'cv2', 'pygame', 'fastapi',
    'pydantic', 'sqlalchemy', 'alembic', 'celery', 'redis',
}


def find_python_files(root: Path, skip_dirs: Set[str] = None) -> List[Path]:
    """Find all .py files under root, skipping common non-project dirs."""
    if skip_dirs is None:
        skip_dirs = {
            '__pycache__', '.git', '.hg', '.svn', 'node_modules',
            'venv', '.venv', 'env', '.env', 'dist', 'build',
            '.egg-info', '__pycache__', '.mypy_cache', '.pytest_cache',
        }
    files = []
    for f in sorted(root.rglob('*.py')):
        if any(part.startswith('.') or part in skip_dirs for part in f.relative_to(root).parts):
            continue
        files.append(f)
    return files


def parse_imports(text: str) -> Tuple[Set[str], Set[str]]:
    """
    Parse Python source text for imports.
    Returns (direct_imports, from_imports) where:
      - direct_imports: set of top-level module names from 'import X' or 'import X.Y'
      - from_imports: set of top-level module names from 'from X import Y'
    """
    direct = set()
    from_mods = set()

    # Remove comments and strings to avoid false positives
    # Simple approach: remove string literals and comments
    text = _strip_strings_and_comments(text)

    # from X import Y  (process first, then remove to avoid false matches)
    for m in re.finditer(r'\bfrom\s+([\w.]+)\s+import', text):
        top = m.group(1).split('.')[0]
        if top:
            from_mods.add(top)

    # Strip from-import constructs so the direct-import regex below
    # doesn't falsely match "import Y" inside "from X import Y".
    text = re.sub(r'\bfrom\s+[\w.]+\s+import\s+[\w.,\s]+', '', text)

    # import X, import X.Y.Z  (safe now)
    for m in re.finditer(r'\bimport\s+([\w.]+(?:\s*,\s*[\w.]+)*)', text):
        for name in re.split(r'\s*,\s*', m.group(1)):
            top = name.strip().split('.')[0]
            if top:
                direct.add(top)

    return direct, from_mods


def _strip_strings_and_comments(text: str) -> str:
    """Roughly strip string literals and comments to reduce false imports."""
    # Remove single-line comments
    text = re.sub(r'#.*$', '', text, flags=re.MULTILINE)
    # Remove triple-quoted strings (simplified)
    text = re.sub(r'"""[\s\S]*?"""', '', text)
    text = re.sub(r"'''[\s\S]*?'''", '', text)
    # Remove single/double quoted strings (simplified)
    text = re.sub(r"'[^']*'", '', text)
    text = re.sub(r'"[^"]*"', '', text)
    return text


def resolve_module_to_file(module_name: str, root: Path, project_files: List[Path]) -> str:
    """Try to resolve a top-level module name to a relative file path.
    Returns the module name itself if unresolved. Returns None if it's stdlib/third-party."""
    # Stdlib check
    if module_name in STDLIB_MODULES:
        return None
    if module_name.lower() in THIRD_PARTY_PREFIXES:
        return None

    # Common patterns: module.py, module/__init__.py, subpackage/module.py
    candidates = [
        root / f"{module_name}.py",
        root / module_name / "__init__.py",
    ]
    for f in project_files:
        # Check if the file path matches module_name as a package
        rel = f.relative_to(root)
        parts = rel.parts
        # module.py -> module
        if len(parts) == 1 and parts[0] == f"{module_name}.py":
            return str(rel)
        # module/__init__.py -> module
        if len(parts) == 2 and parts[0] == module_name and parts[1] == "__init__.py":
            return str(rel)
        # module/sub.py -> module.sub (could be an import)
        if len(parts) >= 2 and parts[0] == module_name:
            return str(rel)

    return module_name  # unresolved, keep as external reference


def scan_project(root: Path, skip_dirs: Set[str] = None) -> dict:
    """
    Scan a Python project and return its dependency graph.

    Returns:
        dict with:
          - 'files': list of file info dicts with 'path', 'imports' (external), 'deps' (internal)
          - 'modules': list of module node dicts with 'id', 'file', 'label'
          - 'edges': list of edge dicts with 'source', 'target'
          - 'externals': set of external dependency names
    """
    root = Path(root).resolve()
    if not root.is_dir():
        raise ValueError(f"{root} is not a directory")

    py_files = find_python_files(root, skip_dirs)

    # Phase 1: parse imports per file
    file_imports = {}  # rel_path -> set of imported top-level module names
    for f in py_files:
        try:
            text = f.read_text(encoding='utf-8', errors='ignore')
        except Exception:
            continue
        direct, from_mods = parse_imports(text)
        all_imports = direct | from_mods
        # Remove 'self' import of the module's own name
        rel = f.relative_to(root)
        own_name = rel.stem if rel.name != '__init__.py' else rel.parent.name
        all_imports.discard(own_name)
        all_imports.discard('__future__')
        file_imports[str(rel)] = all_imports

    # Phase 2: resolve each import to internal or external
    modules = []
    edges = []
    externals = set()

    for rel_path, imports in file_imports.items():
        module_id = rel_path.replace('.py', '').replace('/', '.').replace('\\', '.')
        if rel_path.endswith('__init__.py'):
            module_id = rel_path.replace('/__init__.py', '').replace('\\__init__.py', '').replace('/', '.').replace('\\', '.')

        label = rel_path
        modules.append({'id': module_id, 'file': rel_path, 'label': label})

        for imp in imports:
            resolved = resolve_module_to_file(imp, root, py_files)
            if resolved is None:
                continue  # stdlib or third-party, skip
            if '/' in resolved or resolved.endswith('.py') or '\\' in resolved:
                # Resolved to a local file
                target_id = resolved.replace('.py', '').replace('/', '.').replace('\\', '.')
                if resolved.endswith('__init__.py'):
                    target_id = resolved.replace('/__init__.py', '').replace('\\__init__.py', '').replace('/', '.').replace('\\', '.')
                edges.append({'source': module_id, 'target': target_id})
            else:
                # Unresolved - external dependency
                externals.add(imp)

    return {
        'files': [{'path': k, 'imports': sorted(v)} for k, v in file_imports.items()],
        'modules': modules,
        'nodes': modules,
        'edges': edges,
        'externals': sorted(externals),
    }
