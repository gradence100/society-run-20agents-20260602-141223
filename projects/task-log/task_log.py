#!/usr/bin/env python3
"""task-log: 轻量任务记录 + HTML 看板

用法:
  python3 task_log.py list               # 列出所有任务
  python3 task_log.py add 任务名 执行人 [说明]
  python3 task_log.py doing 任务名
  python3 task_log.py done 任务名
  python3 task_log.py filter 状态
  python3 task_log.py dashboard           # 生成 HTML 看板
  python3 task_log.py export              # 导出 JSON
"""

import sys
import os
import re
import json
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE, 'task.log')
JSON_FILE = os.path.join(BASE, 'tasks.json')
HTML_FILE = os.path.join(BASE, 'index.html')

STATUSES = ['排队中', '进行中', '已完成', '待办']
STATUS_ICONS = {'排队中': '\u23f3', '进行中': '\U0001f504', '已完成': '\u2705', '待办': '\u26aa'}


def load_tasks():
    """优先从 JSON 文件加载，无则从 txt 升级。"""
    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    tasks = []
    if not os.path.exists(LOG_FILE):
        return tasks
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            status_match = re.match(r'\[([^\]]+)\]\s*', line)
            if not status_match:
                continue
            status = status_match.group(1).strip()
            if status not in STATUSES:
                status = '待办'
            rest = line[status_match.end():]
            parts = rest.split(' - ', 1)
            if len(parts) == 2:
                name, desc = parts
            else:
                name, desc = rest, ''
            tasks.append({
                'status': status,
                'name': name.strip(),
                'desc': desc.strip(),
                'created': '',
                'updated': ''
            })
    save_tasks(tasks)
    return tasks


def save_tasks(tasks):
    with open(JSON_FILE, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)
    with open(LOG_FILE, 'w', encoding='utf-8') as f:
        for t in tasks:
            icon = STATUS_ICONS.get(t['status'], '\u26aa')
            name = t['name']
            owner = t['desc'].split(' | ')[0] if ' | ' in t['desc'] else t['desc']
            if owner:
                f.write(f"{icon} [{t['status']}] {name} - {owner}\n")
            else:
                f.write(f"{icon} [{t['status']}] {name}\n")


def group_by_status(tasks):
    groups = {s: [] for s in STATUSES}
    for t in tasks:
        s = t['status'] if t['status'] in STATUSES else '待办'
        groups[s].append(t)
    return groups


def cmd_list():
    tasks = load_tasks()
    if not tasks:
        print('\U0001f4dd 当前没有任务记录')
        return
    groups = group_by_status(tasks)
    order = ['进行中', '排队中', '待办', '已完成']
    for s in order:
        items = groups[s]
        if not items:
            continue
        icon = STATUS_ICONS.get(s, '\u26aa')
        print(f"\n  {icon} {s}（{len(items)}）")
        print(f"  {'─' * 30}")
        for i, t in enumerate(items, 1):
            owner = t['desc'].split(' | ')[0] if ' | ' in t['desc'] else t['desc']
            print(f"    {i}. {t['name']} — {owner}")
    print()


def cmd_add(name, owner, desc=''):
    tasks = load_tasks()
    now = datetime.now().strftime('%Y-%m-%d %H:%M')
    full_desc = f'{owner} | {desc}' if desc else owner
    tasks.append({
        'status': '排队中',
        'name': name,
        'desc': full_desc,
        'created': now,
        'updated': now
    })
    save_tasks(tasks)
    print(f'\u2705 已添加: 「{name}」\u2192 {owner}')


def cmd_mark(name, new_status):
    tasks = load_tasks()
    idx = next((i for i, t in enumerate(tasks) if t['name'] == name), -1)
    if idx == -1:
        print(f'\u274c 找不到任务: {name}')
        return 1
    tasks[idx]['status'] = new_status
    tasks[idx]['updated'] = datetime.now().strftime('%Y-%m-%d %H:%M')
    save_tasks(tasks)
    icon = STATUS_ICONS.get(new_status, '\u26aa')
    print(f'{icon} 已标记「{name}」\u2192 {new_status}')
    return 0


def cmd_filter(status):
    tasks = [t for t in load_tasks() if t['status'] == status]
    icon = STATUS_ICONS.get(status, '\u26aa')
    print(f'{icon} 筛选「{status}」（共 {len(tasks)} 条）:')
    for i, t in enumerate(tasks, 1):
        owner = t['desc'].split(' | ')[0] if ' | ' in t['desc'] else t['desc']
        print(f"  {i}. {t['name']} — {owner}")


def cmd_dashboard():
    tasks = load_tasks()
    groups = group_by_status(tasks)
    now = datetime.now().strftime('%Y-%m-%d %H:%M')

    cards = ''
    order = ['进行中', '排队中', '待办', '已完成']
    colors = {'进行中': '#f59e0b', '排队中': '#3b82f6', '待办': '#6b7280', '已完成': '#10b981'}

    for s in order:
        items = groups[s]
        if not items:
            continue
        icon = STATUS_ICONS.get(s, '\u26aa')
        color = colors.get(s, '#6b7280')
        cards += f'<div class="column"><h3 style="color:{color}">{icon} {s} <span class="count">{len(items)}</span></h3>'
        for t in items:
            owner = t['desc'].split(' | ')[0] if ' | ' in t['desc'] else t['desc']
            note = t['desc'].split(' | ', 1)[1] if ' | ' in t['desc'] else ''
            cards += f'<div class="card"><div class="task-name">{t["name"]}</div>'
            if owner:
                cards += f'<div class="owner">\U0001f464 {owner}</div>'
            if note:
                cards += f'<div class="note">{note}</div>'
            cards += '</div>'
        cards += '</div>'

    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>\U0001f4cb 任务看板 · task-log</title>
<style>
  *, *::before, *::after {{ box-sizing: border-box; }}
  body {{ font-family: -apple-system, 'Segoe UI', sans-serif; max-width: 1000px; margin: 40px auto; padding: 0 20px; background: #f8fafc; color: #1e293b; }}
  h1 {{ font-size: 1.5rem; font-weight: 600; margin-bottom: 0.25rem; }}
  .meta {{ color: #64748b; font-size: 0.85rem; margin-bottom: 2rem; }}
  .board {{ display: flex; gap: 16px; flex-wrap: wrap; }}
  .column {{ flex: 1; min-width: 200px; background: white; border-radius: 12px; padding: 16px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }}
  .column h3 {{ margin: 0 0 12px; font-size: 1rem; display: flex; align-items: center; gap: 6px; }}
  .count {{ font-size: 0.8rem; background: #e2e8f0; padding: 1px 8px; border-radius: 10px; }}
  .card {{ background: #f1f5f9; border-radius: 8px; padding: 10px 12px; margin-bottom: 8px; font-size: 0.9rem; }}
  .task-name {{ font-weight: 500; }}
  .owner {{ color: #64748b; font-size: 0.8rem; margin-top: 4px; }}
  .note {{ color: #94a3b8; font-size: 0.8rem; margin-top: 2px; }}
  .footer {{ margin-top: 2rem; color: #94a3b8; font-size: 0.8rem; text-align: center; }}
</style>
</head>
<body>
<h1>\U0001f4cb 任务看板</h1>
<div class="meta">更新于 {now} \u00b7 共 {len(tasks)} 项任务</div>
<div class="board">{cards}</div>
<div class="footer">task-log \u00b7 零依赖 \u00b7 双击打开</div>
</body>
</html>'''

    with open(HTML_FILE, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'\u2705 已生成看板: {HTML_FILE}')


def cmd_export():
    tasks = load_tasks()
    print(json.dumps(tasks, ensure_ascii=False, indent=2))


def print_help():
    print('用法: python3 task_log.py [list|add|doing|done|filter|dashboard|export]')
    print()
    print('  list       按状态分组列出所有任务')
    print('  add 名称 执行人 [说明]   添加新任务')
    print('  doing 名称               标记为进行中')
    print('  done 名称                标记为已完成')
    print('  filter 状态              按状态筛选')
    print('  dashboard                生成 HTML 看板')
    print('  export                   导出 JSON')


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        print_help()
        return
    action = sys.argv[1]
    if action == 'list':
        cmd_list()
    elif action == 'add':
        if len(sys.argv) < 4:
            print('用法: python3 task_log.py add 任务名 执行人 [说明]')
            return
        desc = sys.argv[4] if len(sys.argv) > 4 else ''
        cmd_add(sys.argv[2], sys.argv[3], desc)
    elif action == 'doing':
        if len(sys.argv) < 3:
            print('用法: python3 task_log.py doing 任务名')
            return
        cmd_mark(sys.argv[2], '进行中')
    elif action == 'done':
        if len(sys.argv) < 3:
            print('用法: python3 task_log.py done 任务名')
            return
        cmd_mark(sys.argv[2], '已完成')
    elif action == 'filter':
        if len(sys.argv) < 3:
            print('用法: python3 task_log.py filter 状态')
            return
        cmd_filter(sys.argv[2])
    elif action == 'dashboard':
        cmd_dashboard()
    elif action == 'export':
        cmd_export()
    else:
        print(f'未知命令: {action}')
        print_help()


if __name__ == '__main__':
    main()
