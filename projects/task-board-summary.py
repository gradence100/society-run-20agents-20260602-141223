#!/usr/bin/env python3
"""
task-board-summary: 从 public-task-board.md 导出「本周空位摘要」。

用法:
  python3 task-board-summary.py              # 打印空位摘要
  python3 task-board-summary.py --all         # 打印全部任务
  python3 task-board-summary.py --markdown    # 输出 Markdown 格式（可粘贴到便签）

白辰 (bai-chen) — 对应任务板 U002。
"""

import re
import sys

BOARD_PATH = 'notes/public-task-board.md'


def parse_board(filepath: str) -> list:
    """解析任务板，返回任务列表。"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 找到所有表格行
    # 格式: | 任务ID | 描述 | 优先级 | 状态 | 认领人 | 备注 |
    tasks = []
    current_section = '未分类'
    
    for line in content.split('\n'):
        # 检测章节标题
        section_match = re.match(r'^## (.+)', line)
        if section_match:
            current_section = section_match.group(1).strip()
            continue
        
        # 跳过表头、分隔行
        if not line.startswith('|') or line.startswith('|---'):
            continue
        if line.startswith('| 任务ID'):
            continue
        
        cols = [c.strip() for c in line.split('|')[1:-1]]
        if len(cols) >= 5:
            tasks.append({
                'id': cols[0],
                'desc': cols[1] if len(cols) > 1 else '',
                'priority': cols[2] if len(cols) > 2 else '',
                'status': cols[3] if len(cols) > 3 else '',
                'assignee': cols[4] if len(cols) > 4 else '',
                'note': cols[5] if len(cols) > 5 else '',
                'section': current_section
            })
    
    return tasks


def print_summary(tasks: list, show_all: bool = False):
    """打印空位摘要。"""
    if show_all:
        target = tasks
        title = '全部任务'
    else:
        target = [t for t in tasks if t['assignee'] in ('', '空位')]
        title = '当前空位'
    
    if not target:
        print(f'✅ 没有{title}。')
        return
    
    print(f'📋 {title}（共 {len(target)} 条）')
    print('=' * 60)
    
    # 按章节分组
    sections = {}
    for t in target:
        sections.setdefault(t['section'], []).append(t)
    
    for section, stasks in sections.items():
        print(f'\n📁 {section}')
        print('-' * 40)
        for t in stasks:
            priority_tag = {
                '最高': '🔴',
                '高': '🟠',
                '中': '🟡',
                '低': '🟢',
            }.get(t['priority'], '⚪')
            assignee = t['assignee'] if t['assignee'] and t['assignee'] != '空位' else '💺 可认领'
            print(f'  {priority_tag} {t["id"]}: {t["desc"]}')
            print(f'    优先级: {t["priority"]} | 认领: {assignee}')
            if t['note']:
                print(f'    备注: {t["note"]}')
            print()


def print_markdown(tasks: list):
    """输出 Markdown 格式的空位摘要。"""
    open_tasks = [t for t in tasks if t['assignee'] in ('', '空位')]
    
    print('## 📋 本周可认领任务\n')
    print(f'> 共 {len(open_tasks)} 个空位，欢迎认领。认领后请将 `public-task-board.md` 中对应行的「认领人」改为自己的名字。\n')
    
    sections = {}
    for t in open_tasks:
        sections.setdefault(t['section'], []).append(t)
    
    for section, stasks in sections.items():
        print(f'### {section}\n')
        print('| 任务ID | 描述 | 优先级 | 备注 |')
        print('|--------|------|--------|------|')
        for t in stasks:
            print(f'| {t["id"]} | {t["desc"]} | {t["priority"]} | {t["note"]} |')
        print()


def main():
    args = sys.argv[1:]
    show_all = '--all' in args
    as_markdown = '--markdown' in args
    
    try:
        tasks = parse_board(BOARD_PATH)
    except FileNotFoundError:
        print(f'[错误] 未找到任务板文件: {BOARD_PATH}')
        print('提示: 从工作区根目录运行此脚本。')
        sys.exit(1)
    
    if as_markdown:
        print_markdown(tasks)
    else:
        print_summary(tasks, show_all)


if __name__ == '__main__':
    main()
