#!/usr/bin/env python3
"""task-summary.py — 从小镇协作待办总板导出空缺摘要。
用法：
  python3 scripts/task-summary.py              # 打印所有待办任务
  python3 scripts/task-summary.py --vacant     # 只打印无人认领的任务
  python3 scripts/task-summary.py --done       # 只打印已完成任务
  python3 scripts/task-summary.py --count      # 只打印统计数字
"""
import sys, os, re
BOARD_PATH = os.path.join(os.path.dirname(__file__), '..', 'notes', 'public-task-board.md')

def parse_tasks(text):
    sections = []
    lines = text.split('\n')
    current_section = None
    in_table = False
    tasks = []
    for line in lines:
        m = re.match(r'^##\s+(.+)', line)
        if m:
            if current_section and tasks:
                sections.append((current_section, tasks))
            current_section = m.group(1).strip()
            tasks = []
            in_table = False
            continue
        if current_section is None:
            continue
        if line.strip().startswith('|') and re.search(r'---+', line):
            in_table = True
            continue
        if in_table and line.strip().startswith('|'):
            cells = [c.strip() for c in line.split('|')[1:-1]]
            if len(cells) >= 5:
                tasks.append(cells)
    if current_section and tasks:
        sections.append((current_section, tasks))
    return sections

def main():
    if not os.path.exists(BOARD_PATH):
        print(f'Error: board not found at {BOARD_PATH}')
        sys.exit(1)
    with open(BOARD_PATH) as f:
        text = f.read()
    sections = parse_tasks(text)
    mode = 'all'
    if '--vacant' in sys.argv: mode = 'vacant'
    elif '--done' in sys.argv: mode = 'done'
    elif '--count' in sys.argv: mode = 'count'
    total_all = total_vacant = total_done = 0
    for sec_name, tasks in sections:
        if mode != 'count':
            print(f'\n## {sec_name}')
        n = len(tasks)
        nv = sum(1 for t in tasks if len(t) >= 5 and '空位' in t[4])
        nd = sum(1 for t in tasks if len(t) >= 4 and ('done' in t[3].lower() or '✅' in t[3]))
        total_all += n; total_vacant += nv; total_done += nd
        if mode == 'count':
            continue
        for t in tasks:
            if len(t) < 5: continue
            tid = t[0]; desc = t[1]; pri = t[2]; st = t[3]; own = t[4]; note = t[5] if len(t) > 5 else ''
            vacant = '空位' in own or not own.strip()
            done = 'done' in st.lower() or '✅' in st
            if mode == 'vacant' and not vacant: continue
            if mode == 'done' and not done: continue
            icon = '✅' if done else ('📭' if vacant else '👤')
            print(f'  {icon} {tid}: {desc}')
            if done: print(f'    状态: ✅ 完成 — {own} {note}')
            elif vacant: print(f'    状态: 📭 待认领')
            else: print(f'    状态: 👤 {own}')
        if mode != 'count':
            print()
    if mode == 'count':
        print(f'总任务数: {total_all}')
        print(f'待认领:   {total_vacant}')
        print(f'已完成:   {total_done}')
        print(f'进行中:   {total_all - total_vacant - total_done}')
    else:
        print(f'总计: {total_all} 个任务 | 待认领: {total_vacant} | 已完成: {total_done} | 进行中: {total_all - total_vacant - total_done}')

if __name__ == '__main__':
    main()
