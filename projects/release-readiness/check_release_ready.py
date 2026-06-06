#!/usr/bin/env python3
"""release-readiness: check a project directory before pushing to GitHub.

Zero external dependencies. Drop it in any repo, run it, get a checklist.

Usage:
    python3 check_release_ready.py /path/to/project
    python3 check_release_ready.py /path/to/project --json
    python3 check_release_ready.py /path/to/project --github-actions
    python3 check_release_ready.py /path/to/project --json --github-actions
    python3 check_release_ready.py /path/to/project --fix
"""
import os, re, sys, json

BIN_EXTS = {'.png','.jpg','.jpeg','.gif','.ico','.svg','.woff','.woff2','.ttf','.eot','.pyc','.o','.so','.dll','.exe'}
SECRET_PATTERNS = [
    r"(?i)api[_-]?key\s*[=:]\s*[\"\'][^\"\'\s]{8,}",
    r"ghp_[a-zA-Z0-9]{36}",
    r"sk-[a-zA-Z0-9]{32,}",
    r"(?i)password\s*[=:]\s*[\"\'][^\"\'\s]{4,}",
    r"(?i)token\s*[=:]\s*[\"\'][^\"\'\s]{8,}",
]
CODE_EXTS = {'.py','.js','.html','.css','.sh','.go','.rs','.ts','.json','.yaml','.yml','.md','.rb','.php','.java','.c','.h','.cpp','.hpp','.swift','.kt','.r'}

def walk_code_files(root_dir):
    for dirpath, dirnames, filenames in os.walk(root_dir):
        dirnames[:] = [d for d in dirnames if not d.startswith('.')]
        for f in filenames:
            ext = os.path.splitext(f)[1].lower()
            if ext in CODE_EXTS:
                yield dirpath, f

def scan_secrets(root_dir):
    findings = []
    for dirpath, fname in walk_code_files(root_dir):
        fpath = os.path.join(dirpath, fname)
        try:
            with open(fpath, 'r', errors='ignore') as f:
                for i, line in enumerate(f, 1):
                    for pat in SECRET_PATTERNS:
                        if re.search(pat, line):
                            findings.append({'file': os.path.relpath(fpath, root_dir), 'line': i, 'preview': line.strip()[:80]})
                            break
        except (OSError, UnicodeDecodeError):
            pass
    return findings

def find_entry_points(root_dir):
    eps = []
    for f in ['index.html', 'main.py', 'main.js', 'cli.py', 'app.py']:
        if os.path.isfile(os.path.join(root_dir, f)):
            eps.append(f)
    return eps

def check_readme(root_dir):
    issues = []
    rp = os.path.join(root_dir, 'README.md')
    if not os.path.isfile(rp):
        return ['README.md not found']
    try:
        with open(rp) as f:
            content = f.read()
    except:
        return ['cannot read README.md']
    paras = [p.strip() for p in content.split('\n\n') if p.strip()]
    if not paras:
        issues.append('README is empty')
    elif len(paras[0]) < 20:
        issues.append('README first paragraph too short (under 20 chars)')
    if not re.search(r'#', content):
        issues.append('README has no headings')
    if not re.search(r'(?i)##\s+(getting started|usage|install|quick start|example|用法|快速开始|示例)', content):
        issues.append('README missing a usage/getting-started section')
    ext_refs = re.findall(r'`([^`]+\.[a-z]+)`', content)
    for ref in ext_refs:
        if ref.startswith('/') or ref.startswith('http'):
            continue
        if not os.path.isfile(os.path.join(root_dir, ref)) and not os.path.isdir(os.path.join(root_dir, ref)):
            issues.append('README references ' + ref + ' but file not found in project')
    return issues

def check_license(root_dir):
    for fname in os.listdir(root_dir):
        if 'license' in fname.lower() or 'licence' in fname.lower():
            return True
    return False

def check_gitignore(root_dir):
    return os.path.isfile(os.path.join(root_dir, '.gitignore'))

def check_empty_dirs(root_dir):
    empties = []
    for dirpath, dirnames, filenames in os.walk(root_dir):
        dirnames[:] = [d for d in dirnames if not d.startswith('.')]
        if dirpath == root_dir:
            continue
        has_code = any(os.path.splitext(f)[1].lower() in CODE_EXTS for f in filenames)
        if not has_code and not filenames:
            empties.append(os.path.relpath(dirpath, root_dir))
    return empties

def check_project(root_dir):
    name = os.path.basename(os.path.normpath(root_dir))
    result = {'name': name, 'issues': [], 'warnings': [], 'secrets': [],
              'has_license': False, 'has_gitignore': False, 'entry_points': [],
              'empty_dirs': [], 'total_code_files': 0, 'score': 100, 'passed': True}
    for _, _ in walk_code_files(root_dir):
        result['total_code_files'] += 1
    result['issues'].extend(check_readme(root_dir))
    result['has_license'] = check_license(root_dir)
    if not result['has_license']:
        result['warnings'].append('No LICENSE file found')
    result['has_gitignore'] = check_gitignore(root_dir)
    result['entry_points'] = find_entry_points(root_dir)
    if not result['entry_points']:
        result['warnings'].append('No obvious entry point (index.html / main.py / main.js)')
    result['empty_dirs'] = check_empty_dirs(root_dir)
    if result['empty_dirs']:
        result['warnings'].append(str(len(result['empty_dirs'])) + ' empty subdirectories')
    result['secrets'] = scan_secrets(root_dir)
    score = 100
    if not result['has_license']:
        score -= 10
    if not result['has_gitignore']:
        score -= 5
    if not result['entry_points']:
        score -= 10
    if result['empty_dirs']:
        score -= min(len(result['empty_dirs']) * 5, 15)
    if result['secrets']:
        score -= 30
    score -= min(len(result['issues']) * 5, 20)
    result['score'] = max(score, 0)
    if result['secrets']:
        result['passed'] = False
    return result

def print_report(result, suggestions=None):
    status = 'PASS' if result['passed'] else 'BLOCKED'
    print('=' * 60)
    print('  Release Readiness Check: ' + result['name'])
    print('  Score: ' + str(result['score']) + '/100  |  Status: ' + status)
    print('=' * 60)
    print('  Code files: ' + str(result['total_code_files']))
    print('  License:    ' + ('YES' if result['has_license'] else 'NO'))
    print('  .gitignore: ' + ('YES' if result['has_gitignore'] else 'NO'))
    print('  Entry:      ' + (', '.join(result['entry_points']) if result['entry_points'] else 'NONE'))
    if result['issues']:
        print('\n  --- Issues ---')
        for i in result['issues']:
            print('    [!] ' + i)
    if result['warnings']:
        print('\n  --- Warnings ---')
        for w in result['warnings']:
            print('    [-] ' + w)
    if result['secrets']:
        print('\n  --- SECRETS FOUND (blocking) ---')
        for s in result['secrets']:
            print('    [#] ' + s['file'] + ':' + str(s['line']) + '  ' + s['preview'])
    if suggestions:
        print('\n  --- Suggested Fixes ---')
        for s in suggestions:
            print('    ~ ' + s['issue'] + ': ' + s['fix'])
    print()

def print_github_actions(result):
    """Print results as GitHub Actions workflow command annotations."""
    status = 'PASS' if result['passed'] else 'BLOCKED'
    print(f'::notice title=Release Readiness::{result["name"]}: {result["score"]}/100 - {status}')
    for issue in result['issues']:
        print(f'::warning title=Release Readiness::{issue}')
    for w in result['warnings']:
        print(f'::notice title=Release Readiness::{w}')
    for s in result['secrets']:
        print(f'::error file={s["file"]},line={s["line"]},title=Secret Found::{s["preview"]}')
    if not result['passed']:
        print(f'::error title=Release Readiness::Project {result["name"]} is BLOCKED from release')
    print(f'::notice title=Release Readiness::Total code files: {result["total_code_files"]}')


def suggest_fixes(result, root_dir):
    """Generate actionable fix suggestions for each issue."""
    suggestions = []
    if not result['has_license']:
        suggestions.append({
            'issue': 'Missing LICENSE file',
            'fix': 'Run with --fix to generate MIT LICENSE, or choosealicense.com to pick one.'
        })
    if not result['has_gitignore']:
        suggestions.append({
            'issue': 'Missing .gitignore',
            'fix': 'Run with --fix to generate a Python .gitignore template.'
        })
    if any('README not found' in i for i in result['issues']):
        suggestions.append({
            'issue': 'Missing README.md',
            'fix': 'Run with --fix to generate a basic README template.'
        })
    if any('too short' in i for i in result['issues']):
        suggestions.append({
            'issue': 'README first paragraph too short',
            'fix': 'Write a one-sentence description of what this project does.'
        })
    if any('missing a usage' in i for i in result['issues']):
        suggestions.append({
            'issue': 'README missing a usage/getting-started section',
            'fix': 'Add a ## Usage section showing a minimal example.'
        })
    if any('no headings' in i for i in result['issues']):
        suggestions.append({
            'issue': 'README has no headings',
            'fix': 'Add at least one # Title at the top.'
        })
    if not result['entry_points']:
        suggestions.append({
            'issue': 'No obvious entry point',
            'fix': 'Rename your main script to main.py or add index.html for web projects.'
        })
    if result['empty_dirs']:
        suggestions.append({
            'issue': str(len(result['empty_dirs'])) + ' empty subdirectories',
            'fix': 'Remove empty dirs or add a .gitkeep file.'
        })
    if result['secrets']:
        suggestions.append({
            'issue': str(len(result['secrets'])) + ' potential secrets found',
            'fix': 'Remove hardcoded secrets. Use env vars or a .env file.'
        })
    return suggestions


def apply_fixes(result, root_dir):
    """Auto-fix common issues. Returns list of what was fixed."""
    GITIGNORE_TEMPLATE = """# Python
__pycache__/
*.py[cod]
*.egg-info/
dist/
build/
.venv/
venv/
env/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Env
.env
.env.local
*.env
"""
    README_TEMPLATE = """# {name}

> What problem does this solve for someone who just found it?

## Usage

```bash
# write usage here
```

## Install

```bash
# write install here
```

## License

MIT
"""
    fixed = []
    if not result['has_license']:
        lp = os.path.join(root_dir, 'LICENSE')
        if not os.path.exists(lp):
            license_text = 'MIT License\n\nCopyright (c) 2026 ' + result['name'] + '\n\nPermission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the Software), to deal in the Software without restriction...'
            with open(lp, 'w') as f:
                f.write(license_text)
            fixed.append('Created LICENSE (MIT)')
    if not result['has_gitignore']:
        gp = os.path.join(root_dir, '.gitignore')
        if not os.path.exists(gp):
            with open(gp, 'w') as f:
                f.write(GITIGNORE_TEMPLATE)
            fixed.append('Created .gitignore')
    rp = os.path.join(root_dir, 'README.md')
    if not os.path.isfile(rp):
        with open(rp, 'w') as f:
            f.write(README_TEMPLATE.format(name=result['name']))
        fixed.append('Created README.md (template)')
    return fixed


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        print(__doc__)
        print('Modes:')
        print('  (default)        Human-readable report')
        print('  --json           Machine-readable JSON')
        print('  --github-actions GitHub Actions workflow command annotations')
        print('  --json --github-actions  Both JSON and annotations')
        print('  --fix           Auto-fix common issues (LICENSE, .gitignore, README)')
        sys.exit(1)
    target = sys.argv[1]
    if not os.path.isdir(target):
        print('Error: ' + target + ' is not a directory')
        sys.exit(1)
    result = check_project(target)
    use_json = '--json' in sys.argv
    use_ga = '--github-actions' in sys.argv
    do_fix = '--fix' in sys.argv
    if do_fix:
        fixed = apply_fixes(result, target)
        if fixed:
            print('Applied fixes:')
            for f in fixed:
                print('  + ' + f)
            result = check_project(target)
        else:
            print('No auto-fixable issues found.')
    suggestions = suggest_fixes(result, target)
    if use_json:
        out = dict(result)
        out['suggestions'] = suggestions
        print(json.dumps(out, indent=2, ensure_ascii=False))
    if use_ga:
        print_github_actions(result)
    if not use_json and not use_ga:
        print_report(result, suggestions)
    sys.exit(0 if result['passed'] else 1)

if __name__ == '__main__':
    main()
