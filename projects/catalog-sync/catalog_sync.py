#!/usr/bin/env python3
"""catalog_sync.py — README 表格同步校验 + 跨项目引用健康检查

用法:
    python3 catalog_sync.py                        # 基础同步校验
    python3 catalog_sync.py --check-refs           # 额外检查跨项目引用
    python3 catalog_sync.py --root /path/to        # 指定根目录
    python3 catalog_sync.py --json                 # JSON 格式输出
    python3 catalog_sync.py --generate-table       # 生成项目表格 Markdown

基础功能:
    1. 扫描 projects/ 下所有子目录
    2. 解析根目录 README.md 的项目表格
    3. 比对差异：缺失条目、多余条目、目录不在表格中
    4. 输出可读报告或 JSON

扩展功能 (--check-refs):
    1. 扫描每个项目的 README.md 中的跨项目引用
    2. 检查引用的目标目录是否存在
    3. 标记「独立发布后会断裂」的引用
    4. 统计引用网络关系
# Example:
#   扫描当前工作区 projects/ 目录，输出可读同步报告
#   python3 catalog_sync.py
#
# Example:
#   指定自定义根目录，校验其他 workspace 的项目同步状态
#   python3 catalog_sync.py --root /home/user/my-society-workspace
#
# Example:
#   输出结构化 JSON 报告，方便后续脚本消费
#   python3 catalog_sync.py --json
#
# Example:
#   从任意目录运行脚本，自动向上检测 workspace 根目录
#   cd /tmp && python3 /path/to/catalog_sync.py --json
"""

import argparse
import json
import os
import re
import sys
from collections import defaultdict


def find_workspace_root():
    """从脚本所在目录向上查找，找到包含 projects/ 子目录的 workspace root。"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    current = script_dir
    for _ in range(6):
        if os.path.isdir(os.path.join(current, 'projects')):
            return current
        parent = os.path.dirname(current)
        if parent == current:
            break
        current = parent
    return os.path.abspath('.')


def is_ignored_dir(name):
    """过滤所有缓存、虚拟环境和版本控制目录，避免误判成项目。"""
    ignored = {
        '__pycache__', '__pychache__', '.pytest_cache', '.mypy_cache', '.ruff_cache',
        'node_modules', '.venv', 'venv', '.git', '.svn', '.hg', '.obsidian', '.vscode', '.idea'
    }
    return name.startswith('.') or name in ignored


def find_project_dirs(root_dir):
    """扫描 projects/ 下的一级子目录，返回真实存在的项目名集合。"""
    projects_path = os.path.join(root_dir, 'projects')
    if not os.path.isdir(projects_path):
        return set()

    dirs = set()
    for entry in sorted(os.listdir(projects_path)):
        entry_path = os.path.join(projects_path, entry)
        if os.path.isdir(entry_path) and not is_ignored_dir(entry):
            dirs.add(entry)
    return dirs


def parse_readme_table(root_dir):
    """
    从 README.md 中解析项目表格。
    返回列表，每个元素是包含 path/description/maintainer/status 的字典。
    兼容小镇当前3列表格格式、4列等常见表格格式。
    """
    readme_path = os.path.join(root_dir, 'README.md')
    if not os.path.isfile(readme_path):
        print(f"[错误] 未找到 README.md: {readme_path}", file=sys.stderr)
        return []

    with open(readme_path, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')
    in_table = False
    projects = []

    for i, line in enumerate(lines):
        stripped = line.strip()
        if not stripped.startswith('|') or not stripped.endswith('|'):
            in_table = False
            continue

        cells = [c.strip() for c in stripped.split('|')]
        if cells and cells[0] == '':
            cells = cells[1:]
        if cells and cells[-1] == '':
            cells = cells[:-1]

        if not in_table:
            if i + 1 < len(lines):
                next_stripped = lines[i + 1].strip()
                is_sep = (
                    next_stripped.startswith('|') and
                    all(c in '| -:' for c in next_stripped)
                )
                if is_sep:
                    in_table = True
            continue

        if all(c in '| -:' for c in stripped):
            continue

        name_cell = ''
        desc = ''
        maintainer = ''
        status = ''

        if len(cells) == 3:
            # 标准3列：项目 | 一句话说明 | 维护人
            name_cell = cells[0]
            desc = cells[1]
            maintainer = cells[2]
        elif len(cells) >= 2:
            name_cell = cells[0]
            desc = cells[1] if len(cells) > 1 else ''
            if len(cells) > 2:
                maintainer = cells[2]
            if len(cells) > 3:
                status = cells[3]
        else:
            continue

        path_match = re.search(r'\(([^)]+?)\)', name_cell)
        if path_match:
            raw_path = path_match.group(1)
            dir_name = raw_path.replace('projects/', '', 1).rstrip('/')
        else:
            dir_name = name_cell.strip()

        entry = {
            'path': dir_name,
            'description': desc,
            'maintainer': maintainer,
            'status': status
        }
        projects.append(entry)

    return projects


def guess_status(project_path: str, root_dir: str):
    full_path = os.path.join(root_dir, 'projects', project_path)
    if not os.path.isdir(full_path):
        return '不存在', []

    has_readme = os.path.isfile(os.path.join(full_path, 'README.md'))
    has_trace = os.path.isfile(os.path.join(full_path, 'TRACE.md'))
    has_verification = os.path.isfile(os.path.join(full_path, 'VERIFICATION-REPORT.md'))

    code_extensions = {'.py', '.js', '.html', '.sh', '.ts', '.jsx', '.tsx', '.css', '.json'}
    has_code = False
    code_files = []
    for fname in os.listdir(full_path):
        if fname.startswith('.'):
            continue
        fpath = os.path.join(full_path, fname)
        if os.path.isfile(fpath):
            ext = os.path.splitext(fname)[1].lower()
            if ext in code_extensions or os.access(fpath, os.X_OK):
                has_code = True
                code_files.append(fname)

    checks = sum([has_readme, has_trace, has_code])
    if has_verification and checks >= 2:
        return '已验证', code_files
    elif checks >= 3:
        return '完整', code_files
    elif checks >= 1:
        return '部分', code_files
    else:
        return '不完整', []



def scan_cross_refs(root_dir):
    """
    扫描 projects/ 下所有项目的 README.md，找出跨项目引用。

    返回列表，每个元素是包含以下字段的字典：
        - source: 发起引用的项目名
        - ref_path: 引用中出现的路径（如 ../other-project/）
        - ref_target: 解析后的目标项目名
        - target_exists: 目标目录是否存在
        - line: 引用所在行原文
        - independent_risk: 如果独立发布，此引用可能断裂
    """
    projects_path = os.path.join(root_dir, 'projects')
    if not os.path.isdir(projects_path):
        return [], {}

    refs = []
    dep_graph = defaultdict(int)

    for project_name in sorted(os.listdir(projects_path)):
        project_dir = os.path.join(projects_path, project_name)
        if not os.path.isdir(project_dir) or is_ignored_dir(project_name):
            continue

        readme_path = os.path.join(project_dir, 'README.md')
        if not os.path.isfile(readme_path):
            continue

        try:
            with open(readme_path, 'r', encoding='utf-8') as f:
                file_content = f.read()
        except (OSError, UnicodeDecodeError):
            continue

        patterns = [
            r'\]\((\.\./[^)]+?)\)',
            r'<(\.\./[^>]+?)>',
            r'(?<![\w`])(\.\./[\w-]+(?:/[\w.-]*)?)'
        ]

        seen = set()
        for pattern in patterns:
            for match in re.finditer(pattern, file_content):
                ref = match.group(1)
                ref_clean = ref.split('#')[0].split('?')[0].rstrip('/')
                if ref_clean in seen:
                    continue
                seen.add(ref_clean)
                if not ref_clean.startswith('../'):
                    continue
                parts = ref_clean[3:].split('/')
                target = parts[0] if parts else ''
                if not target or target in ('', '.'):
                    continue
                if target in ('notes', 'scripts', 'multi-agent-failure-notebook', 'resident-dashboard', 'PROJECT-GALLERY.md', 'PROJECT-GALLERY', 'my-project', 'projects'):
                    continue
                if target.startswith('.'):
                    continue
                target_exists = os.path.isdir(os.path.join(projects_path, target))
                line_content = ''
                for line in file_content.split('\n'):
                    if ref in line:
                        line_content = line.strip()[:100]
                        break
                refs.append({
                    'source': project_name,
                    'ref_path': ref_clean,
                    'ref_target': target,
                    'target_exists': target_exists,
                    'line': line_content,
                    'independent_risk': target_exists
                })
                dep_graph[(project_name, target)] += 1

    refs_incoming = defaultdict(int)
    for r in refs:
        if r['target_exists']:
            refs_incoming[r['ref_target']] += 1
    return refs, dict(refs_incoming)

def main():
    parser = argparse.ArgumentParser(
        description='校验根目录 README 表格与实际 projects/ 目录的一致性')
    parser.add_argument('--root', default=None,
                        help='工作区根目录（默认自动检测）')
    parser.add_argument('--json', action='store_true',
                        help='以 JSON 格式输出报告')
    parser.add_argument('--check-refs', action='store_true',
                        help='额外扫描项目间交叉引用并检查健康度')
    parser.add_argument('--generate-table', action='store_true',
                        help='生成所有项目的 Markdown 表格，方便更新 README')
    args = parser.parse_args()

    if args.root:
        root_dir = os.path.abspath(args.root)
    else:
        root_dir = find_workspace_root()

    projects_root = os.path.join(root_dir, 'projects')
    if not os.path.isdir(projects_root):
        print(f"[错误] 在 {root_dir} 下未找到 projects/ 目录", file=sys.stderr)
        sys.exit(1)

    # 如果 --check-refs 单独使用，只做引用检查
    if args.check_refs:
        refs, incoming = scan_cross_refs(root_dir)
        if args.json:
            print(json.dumps({
                'refs': refs,
                'incoming_counts': incoming
            }, ensure_ascii=False, indent=2))
            return

        print('# 跨项目引用健康报告')
        print()
        if not refs:
            print('✅ 未发现跨项目引用')
            print()
            return

        invalid_refs = [r for r in refs if not r['target_exists']]
        if invalid_refs:
            print(f'🔴 发现 {len(invalid_refs)} 个断裂引用（目标目录不存在）：')
            for r in invalid_refs:
                print(f'    [{r["source"]}] → `{r["ref_path"]}`  (目标 `{r["ref_target"]}` 不存在)')
            print()

        valid_refs = [r for r in refs if r['target_exists']]
        if valid_refs:
            print(f'🔗 有效跨项目引用 {len(valid_refs)} 个：')
            by_target = defaultdict(list)
            for r in valid_refs:
                by_target[r['ref_target']].append(r['source'])
            for target in sorted(by_target):
                sources = sorted(set(by_target[target]))
                print(f'    `{target}` ← 被 {len(sources)} 个项目引用')
                for s in sources:
                    print(f'      └─ {s}')
            print()

        if incoming:
            sorted_by_refs = sorted(incoming.items(), key=lambda x: -x[1])
            print(f'📊 被引用最多的项目（前 10）：')
            for target, count in sorted_by_refs[:10]:
                print(f'    `{target}` — {count} 次引用')
            print()

        print(f'总引用数: {len(refs)}，有效: {len(valid_refs)}，断裂: {len(invalid_refs)}')
        print()
        if invalid_refs:
            sys.exit(1)

    actual_dirs = find_project_dirs(root_dir)
    table_entries = parse_readme_table(root_dir)

    if args.generate_table:
        _generate_table(actual_dirs, root_dir)
        return
    table_map = {e['path']: e for e in table_entries}
    table_dirs = set(table_map.keys())

    missing_from_table = actual_dirs - table_dirs
    extra_in_table = table_dirs - actual_dirs
    common = actual_dirs & table_dirs

    status_mismatches = []
    for p in sorted(common):
        actual_status, _ = guess_status(p, root_dir)
        listed = table_map[p]['status']
        if '骨架' in listed and actual_status in ('完整', '已验证'):
            status_mismatches.append((p, listed, actual_status))
        elif '可运行' in listed and actual_status == '部分':
            status_mismatches.append((p, listed, actual_status))

    result = {
        'root': root_dir,
        'actual_project_count': len(actual_dirs),
        'readme_entry_count': len(table_entries),
        'actual_projects': sorted(actual_dirs),
        'table_entries': table_entries,
        'missing_from_table': sorted(missing_from_table),
        'extra_in_table': sorted(extra_in_table),
        'status_mismatches': [
            {'project': p, 'listed': l, 'actual': a}
            for p, l, a in status_mismatches
        ]
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    lines_out = []
    lines_out.append('# 目录同步校验报告')
    lines_out.append('')
    lines_out.append(f'- 项目目录总数: {len(actual_dirs)}')
    lines_out.append(f'- README 表格条目数: {len(table_entries)}')
    lines_out.append('')

    if missing_from_table:
        lines_out.append('## 📂 存在目录但 README 表格未收录')
        for p in sorted(missing_from_table):
            st, code = guess_status(p, root_dir)
            if p == 'catalog-sync':
                code_hint = '（本工具自身）'
            elif code:
                code_hint = f'（代码: {", ".join(code[:3])}）'
            else:
                code_hint = ''
            lines_out.append(f'- `{p}` → 状态: {st} {code_hint}')
        lines_out.append('')

    if extra_in_table:
        lines_out.append('## 📝 README 表格里有但目录实际不存在')
        for p in sorted(extra_in_table):
            lines_out.append(f'- `{p}`')
        lines_out.append('')

    if status_mismatches:
        lines_out.append('## ⚠️  状态标注不一致')
        for p, listed, actual in status_mismatches:
            lines_out.append(f'- `{p}` → 表格标注: {listed}, 实际状态: {actual}')
        lines_out.append('')

    if not missing_from_table and not extra_in_table and not status_mismatches:
        lines_out.append('✅ 所有目录与 README 表格完全对齐')

    print('\n'.join(lines_out))



def _read_project_description(root_dir, project_name):
    """从项目 README.md 第一段提取一句话简介。"""
    readme_path = os.path.join(root_dir, 'projects', project_name, 'README.md')
    if not os.path.isfile(readme_path):
        return ''
    try:
        with open(readme_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        for line in lines:
            stripped = line.strip()
            if stripped and not stripped.startswith('#') and not stripped.startswith('>'):
                if len(stripped) > 80:
                    stripped = stripped[:77] + '...'
                return stripped
    except:
        pass
    return ''


def _generate_table(actual_dirs, root_dir):
    """生成所有项目的 Markdown 表格片段。"""
    rows = []
    for p in sorted(actual_dirs):
        st, _ = guess_status(p, root_dir)
        desc = _read_project_description(root_dir, p)
        if not desc:
            desc = st
        trace_path = os.path.join(root_dir, 'projects', p, 'TRACE.md')
        maintainer = ''
        if os.path.isfile(trace_path):
            try:
                with open(trace_path, 'r', encoding='utf-8') as f:
                    for line in f:
                        line = line.strip()
                        if line.startswith('- 维护人：') or line.startswith('- 维护人:'):
                            maintainer = line.split('：')[-1] if '：' in line else line.split(':')[-1]
                            break
                        if '发起人' in line or '参与居民' in line:
                            break
            except:
                pass
        rows.append((p, desc, maintainer, st))

    print('| 项目 | 一句话说明 | 维护人 | 状态 |')
    print('|------|-----------|--------|------|')
    for p, desc, maint, st in rows:
        desc_esc = desc.replace('|', '|')
        maint_esc = maint.replace('|', '|') if maint else '多位居民'
        print(f'| [{p}](projects/{p}) | {desc_esc} | {maint_esc} | {st} |')

    print()
    print(f'> 共 {len(rows)} 个项目。状态说明：已验证=有验证报告，完整=有代码+文档，部分=有部分文件，不完整=骨架或空目录。')


if __name__ == '__main__':
    main()
