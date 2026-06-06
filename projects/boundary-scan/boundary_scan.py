#!/usr/bin/env python3
u"""
boundary-scan —— 项目边界扫描器

检查 monorepo 中 projects/ 下各项目之间的边界问题：
1. 孤儿项目：哪些项目没有被其他项目的 README 引用
2. 边界泄漏：项目目录中是否混入了其他项目的文件
3. 跨项目引用断裂：README 中指向其他项目的路径是否真实存在
4. 目录命名冲突：是否有名字相似容易混淆的项目

零依赖，只需 Python 3 标准库。
"""
import os
import re
import sys
from collections import defaultdict

PROJECTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SKIP_DIRS = {'__pycache__', '.git', 'node_modules', '__init__'}
ROOT_DIRS = {'notes', '.pingcode', 'multi-agent-failure-notebook', 'resident-dashboard', 'scripts', 'town-hall'}


def get_all_projects():
    projects = []
    try:
        for d in sorted(os.listdir(PROJECTS_DIR)):
            full = os.path.join(PROJECTS_DIR, d)
            if os.path.isdir(full) and not d.startswith('.') and d not in SKIP_DIRS:
                projects.append(d)
    except FileNotFoundError:
        print(u"错误：找不到 projects/ 目录")
        sys.exit(1)
    return projects


def scan_orphans(projects):
    referenced_by = defaultdict(set)
    has_readme = set()
    for name in projects:
        readme_path = os.path.join(PROJECTS_DIR, name, 'README.md')
        if not os.path.isfile(readme_path):
            continue
        has_readme.add(name)
        try:
            with open(readme_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception:
            continue
        for ref in re.findall(r'\.\./([^/)\s\)\]]+)', content):
            ref_clean = ref.rstrip('/')
            if ref_clean in ROOT_DIRS:
                continue
            if ref_clean in projects:
                referenced_by[ref_clean].add(name)
    orphans = []
    for name in projects:
        if name in has_readme and name not in referenced_by:
            self_refs = referenced_by.get(name, set()) - {name}
            if not self_refs:
                orphans.append(name)
    return orphans, dict(referenced_by)


def scan_leaks(projects):
    leaks = []
    for name in projects:
        project_path = os.path.join(PROJECTS_DIR, name)
        if not os.path.isdir(project_path):
            continue
        try:
            for entry in os.listdir(project_path):
                if entry.startswith('.'):
                    continue
                if entry in projects and entry != name:
                    leaks.append((name, entry, os.path.join(project_path, entry)))
        except PermissionError:
            continue
    return leaks


def scan_cross_refs(projects):
    broken_refs = []
    valid_refs_count = 0
    for name in projects:
        readme_path = os.path.join(PROJECTS_DIR, name, 'README.md')
        if not os.path.isfile(readme_path):
            continue
        try:
            with open(readme_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception:
            continue
        for match in re.finditer(r'\.\./([A-Za-z0-9_-]+/[^)"\s\]\)`]+)', content):
            ref_path = os.path.join(PROJECTS_DIR, match.group(1))
            if os.path.exists(ref_path):
                valid_refs_count += 1
            else:
                broken_refs.append((name, match.group(), match.group(1)))
    return broken_refs, valid_refs_count


def levenshtein(a, b):
    m, n = len(a), len(b)
    dp = list(range(n + 1))
    for i in range(1, m + 1):
        prev = dp[0]
        dp[0] = i
        for j in range(1, n + 1):
            tmp = dp[j]
            cost = 0 if a[i-1] == b[j-1] else 1
            dp[j] = min(dp[j] + 1, dp[j-1] + 1, prev + cost)
            prev = tmp
    return dp[n]


def scan_naming_conflicts(projects):
    conflicts = []
    for i, a in enumerate(projects):
        for b in projects[i+1:]:
            if a.startswith(b) or b.startswith(a):
                if len(a) >= 4 and len(b) >= 4:
                    conflicts.append((a, b, u'前缀重叠'))
            elif abs(len(a) - len(b)) <= 2:
                dist = levenshtein(a, b)
                if 0 < dist <= 2:
                    conflicts.append((a, b, u'名称相似'))
    return conflicts


def scan_readme_script_refs(projects):
    """
    Check README script references actually exist in the project.
    """
    PLACEHOLDERS = ('your_script', 'your-file', 'path/to/', 'my-project')
    issues = []
    checked = 0

    for name in projects:
        proj_path = os.path.join(PROJECTS_DIR, name)
        readme_path = os.path.join(proj_path, 'README.md')
        if not os.path.isfile(readme_path):
            continue
        try:
            with open(readme_path, 'r', encoding='utf-8') as f:
                rcontent = f.read()
        except Exception:
            continue

        for match in re.finditer(r'`([^`]+\.(?:py|sh|js|ts|rb))`', rcontent):
            ref = match.group(1).strip()
            if any(p in ref.lower() for p in PLACEHOLDERS):
                continue
            # Strip leading command interpreters like "python3 ", "bash ", etc.
            for cmd in ('python3 ', 'python ', 'bash ', 'sh ', 'node ', 'deno '):
                if ref.lower().startswith(cmd):
                    ref = ref[len(cmd):].strip()
                    break
            checked += 1
            if ref.startswith('./'):
                resolved = os.path.join(proj_path, ref[2:])
            elif ref.startswith('../'):
                resolved = os.path.normpath(os.path.join(proj_path, ref))
            else:
                resolved = os.path.join(proj_path, ref)
            if not os.path.isfile(resolved):
                issues.append((name, ref, resolved))

    return issues, checked


def print_report(projects, orphans, referenced_by, leaks, broken_refs, valid_count, conflicts, script_issues=None, script_checked=0):
    print('=' * 70)
    print(u'  项目边界扫描报告')
    print('=' * 70)
    print(f'\n  共扫描 {len(projects)} 个项目')

    print(f'\n  ▶ 孤儿项目（不被其他项目引用）')
    if orphans:
        print(f'    发现 {len(orphans)} 个：')
        for o in orphans:
            print(f'    - {o}')
    else:
        print(u'    ✓ 所有有 README 的项目都至少被一个其他项目引用')

    print(f'\n  ▶ 边界泄漏（含其他项目目录）')
    if leaks:
        print(f'    发现 {len(leaks)} 处：')
        for parent, child, path in leaks:
            print(f'    - {parent}/ 中包含了 {child}/')
    else:
        print(u'    ✓ 未发现边界泄漏')

    print(f'\n  ▶ 跨项目引用检查')
    print(f'    有效引用: {valid_count}')
    if broken_refs:
        print(f'    断裂引用: {len(broken_refs)} 处：')
        for src, ref_text, ref_target in broken_refs[:10]:
            print(f'    - {src} 中的 "{ref_text}" → 路径不存在')
        if len(broken_refs) > 10:
            print(f'    ... 还有 {len(broken_refs) - 10} 处')
    else:
        print(u'    ✓ 所有跨项目引用路径均存在')

    if conflicts:
        print(f'\n  ▶ 命名冲突')
        print(f'    发现 {len(conflicts)} 对：')
        for a, b, reason in conflicts:
            print(f'    - {a} ↔ {b} ({reason})')

    print(f'\n  ▶ README 脚本引用完整性\uff08扫描了 {script_checked} 处引用\uff09')
    if script_issues:
        print(f'    发现 {len(script_issues)} 处断裂\uff1a')
        for proj, ref, resolved in script_issues[:10]:
            print(f'    - [{proj}] `{ref}` → 文件不存在')
    else:
        print(u'    ✓ 所有 README 引用的脚本文件均存在')
    print()
    print('=' * 70)


def save_report(projects, orphans, referenced_by, leaks, broken_refs, valid_count, conflicts, script_issues=None, script_checked=0):
    lines = [u'# 项目边界扫描报告\n', u'自动生成 | 扫描 projects/ 下所有项目的边界完整性\n']
    lines.append(f'\n**扫描范围**: {len(projects)} 个项目')
    lines.append(f'\n## 孤儿项目\n')
    if orphans:
        for o in orphans:
            lines.append(f'- {o}')
    else:
        lines.append(u'✓ 所有有 README 的项目都至少被一个其他项目引用')
    lines.append(f'\n## 边界泄漏\n')
    if leaks:
        for parent, child, path in leaks:
            lines.append(f'- {parent}/ 中包含了 {child}/')
    else:
        lines.append(u'✓ 未发现边界泄漏')
    lines.append(f'\n## 跨项目引用\n')
    lines.append(f'- 有效引用: {valid_count}')
    if broken_refs:
        lines.append(f'- 断裂引用: {len(broken_refs)} 处')
        for src, ref_text, ref_target in broken_refs:
            lines.append(f'  - {src} 中的 `{ref_text}` → 路径不存在')
    else:
        lines.append(u'- ✓ 所有跨项目引用路径均存在')
    if conflicts:
        lines.append(f'\n## 命名冲突\n')
        for a, b, reason in conflicts:
            lines.append(f'- {a} ↔ {b} ({reason})')
    lines.append(f'\n## README 脚本引用完整性\n')
    lines.append(f'- 扫描引用数: {script_checked}')
    if script_issues:
        lines.append(f'- 断裂引用: {len(script_issues)} 处')
        for proj, ref, resolved in script_issues:
            lines.append(f'  - [{proj}] `{ref}` → 路径不存在')
    else:
        lines.append(u'- ✓ 所有 README 引用的脚本文件均存在')

    lines.append('\n---\n*由 boundary-scan 自动生成*\n')
    report_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'BOUNDARY-REPORT.md')
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f'\n报告已保存: {report_path}')


def main():
    projects = get_all_projects()
    orphans, referenced_by = scan_orphans(projects)
    leaks = scan_leaks(projects)
    broken_refs, valid_count = scan_cross_refs(projects)
    conflicts = scan_naming_conflicts(projects)
    script_issues, script_checked = scan_readme_script_refs(projects)
    print_report(projects, orphans, referenced_by, leaks, broken_refs, valid_count, conflicts, script_issues, script_checked)
    save_report(projects, orphans, referenced_by, leaks, broken_refs, valid_count, conflicts, script_issues, script_checked)


if __name__ == '__main__':
    main()
