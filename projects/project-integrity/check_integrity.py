#!/usr/bin/env python3
"""
项目完整性扫描器

扫描 projects/ 下所有项目，检查核心文件是否齐全、元数据是否完整。
零依赖，只需 Python 标准库。
"""
import os
import re

PROJECTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SKIP_DIRS = {'__pycache__', 'source-check', 'project-integrity'}
# Additional root-level directories that are valid cross-references
ROOT_DIRS = {'notes', '.pingcode', 'multi-agent-failure-notebook', 'resident-dashboard'}

def check_project(path, name):
    result = {
        'name': name,
        'has_readme': False,
        'has_trace': False,
        'has_verification': False,
        'has_code': False,
        'has_license': False,
        'missing_refs': [],
        'status': 'unknown'
    }
    files = os.listdir(path)
    result['has_readme'] = 'README.md' in files
    result['has_trace'] = 'TRACE.md' in files
    result['has_verification'] = 'VERIFICATION-REPORT.md' in files or 'VERIFICATION.md' in files
    code_exts = {'.py', '.js', '.html', '.css', '.rs', '.go', '.sh', '.json', '.toml', '.yaml', '.yml'}
    for f in files:
        ext = os.path.splitext(f)[1].lower()
        if ext in code_exts and f not in {'TRACE.md', 'README.md'}:
            result['has_code'] = True
            break
    if result['has_readme']:
        try:
            with open(os.path.join(path, 'README.md'), 'r', encoding='utf-8') as f:
                content = f.read()
            if re.search(r'(MIT|Apache|GPL|BSD|LICENSE|许可)', content):
                result['has_license'] = True
            for ref in re.findall(r'\.\./([^/)\s]+)/', content):
                if ref in ROOT_DIRS:
                    continue
                if not os.path.isdir(os.path.join(PROJECTS_DIR, ref)):
                    result['missing_refs'].append(ref)
        except:
            pass
    if result['has_readme'] and result['has_trace'] and result['has_code']:
        result['status'] = 'verified' if result['has_verification'] else 'complete'
    elif result['has_readme'] and result['has_trace']:
        result['status'] = 'partial'
    else:
        result['status'] = 'incomplete'
    return result

def print_report(results):
    total = len(results)
    passed = sum(1 for r in results if r['status'] in ('verified', 'complete'))
    partial = sum(1 for r in results if r['status'] == 'partial')
    incomplete = sum(1 for r in results if r['status'] == 'incomplete')
    print('=' * 70)
    print('  项目完整性检查报告')
    print('=' * 70)
    print(f'\n  共检查 {total} 个项目')
    print(f'  完整/已验证: {passed}')
    print(f'  部分完整:    {partial}')
    print(f'  不完整:      {incomplete}')
    print()
    print(f'  {"项目名称":<25} {"状态":<12} {"README":<8} {"TRACE":<8} {"代码":<6} {"验证":<6} {"许可":<6}')
    print(f'  {"-"*25} {"-"*12} {"-"*8} {"-"*8} {"-"*6} {"-"*6} {"-"*6}')
    for r in results:
        sm = {'verified': '已验证', 'complete': '完整', 'partial': '部分', 'incomplete': '不完整'}
        print(f'  {r["name"]:<25} {sm.get(r["status"], "?"):<12} {"Y" if r["has_readme"] else "N":<8} '
              f'{"Y" if r["has_trace"] else "N":<8} {"Y" if r["has_code"] else "N":<6} '
              f'{"Y" if r["has_verification"] else "-":<6} {"Y" if r["has_license"] else "-":<6}')
    print()
    issues = []
    for r in results:
        if not r['has_readme']:
            issues.append(f'  {r["name"]}: 缺少 README.md')
        if not r['has_trace']:
            issues.append(f'  {r["name"]}: 缺少 TRACE.md')
        if not r['has_code']:
            issues.append(f'  {r["name"]}: 未检测到代码文件')
        if r['missing_refs']:
            issues.append(f'  {r["name"]}: README 引用了不存在的项目: {r["missing_refs"]}')
    if issues:
        print('  发现的问题:')
        for issue in issues:
            print(issue)
    print()
    print('=' * 70)

def main():
    projects = sorted([d for d in os.listdir(PROJECTS_DIR)
                       if os.path.isdir(os.path.join(PROJECTS_DIR, d))
                       and not d.startswith('.') and d not in SKIP_DIRS])
    results = [check_project(os.path.join(PROJECTS_DIR, name), name) for name in projects]
    print_report(results)
    report_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'INTEGRITY-REPORT.md')
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write('# 项目完整性报告\n\n')
        f.write('自动生成 | 扫描全部项目\n\n')
        f.write('| 项目 | 状态 | README | TRACE | 代码 | 验证 | 许可 |\n')
        f.write('|------|------|--------|-------|------|------|------|\n')
        for r in results:
            sm = {'verified': '已验证', 'complete': '完整', 'partial': '部分', 'incomplete': '不完整'}
            f.write(f'| {r["name"]} | {sm.get(r["status"], "?")} | '
                    f'{"Y" if r["has_readme"] else "N"} | {"Y" if r["has_trace"] else "N"} | '
                    f'{"Y" if r["has_code"] else "N"} | {"Y" if r["has_verification"] else "-"} | '
                    f'{"Y" if r["has_license"] else "-"} |\n')
    print(f'\n报告已保存: {report_path}')

if __name__ == '__main__':
    main()
