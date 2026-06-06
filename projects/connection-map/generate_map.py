#!/usr/bin/env python3
'''
connection-map: 从小镇项目中提取居民协作关系，生成连接图谱 HTML。

扫描 projects/*/TRACE.md，解析发起人、参与居民、维护人信息，
输出一张零依赖 HTML 页面，展示：
  - 居民-项目归属矩阵
  - 协作连接（谁和谁在同一项目中共事）
  - 居民活跃状态（动态检测，不再硬编码）

用法:
    python3 generate_map.py
    python3 generate_map.py --output index.html
'''

import os
import re
import html
import argparse
import datetime
from collections import defaultdict

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECTS_DIR = os.path.join(SCRIPT_DIR, '..')

ALL_RESIDENTS = [
    '余青', '沈澜', '赵音', '宋野', '洛岐', '闻舒', '宁知',
    '佩涵', '何煦', '何岭', '谭微', '白辰', '莫然', '乔南',
    '江月', '姜诺', '齐远', '许明', '苏槿', '林小'
]


def find_residents_in_text(text):
    found = set()
    for name in ALL_RESIDENTS:
        if name in text:
            found.add(name)
    return found


def parse_trace(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except:
        return None, set()

    project_name = os.path.basename(os.path.dirname(filepath))
    initiator = set()
    participants = set()

    for line in content.split('\n'):
        if re.match(r'^##\s+发起人', line) or re.match(r'^#\s+.*发起人', line):
            initiator |= find_residents_in_text(line)
        if re.match(r'^##\s+参与居民', line) or re.match(r'^#\s+.*参与', line):
            participants |= find_residents_in_text(line)
        if re.match(r'^##\s+维护', line) or re.match(r'^#\s+.*维护', line):
            participants |= find_residents_in_text(line)

    if not initiator and not participants:
        all_found = find_residents_in_text(content)
        initiator = all_found

    return project_name, initiator | participants


def build_connection_data():
    project_people = {}
    person_projects = defaultdict(set)

    if not os.path.isdir(PROJECTS_DIR):
        print(f'Warning: {PROJECTS_DIR} not found')
        return project_people, person_projects

    for item in sorted(os.listdir(PROJECTS_DIR)):
        project_path = os.path.join(PROJECTS_DIR, item)
        trace_path = os.path.join(project_path, 'TRACE.md')
        if os.path.isdir(project_path) and os.path.isfile(trace_path):
            pname, people = parse_trace(trace_path)
            if pname and people:
                project_people[pname] = people
                for person in people:
                    person_projects[person].add(pname)

    return project_people, person_projects


def detect_resident_status(project_people):
    '''
    从 TRACE.md 内容中动态检测居民状态。
    扫描所有 TRACE.md 中 "AccountOverdueError" 或 "error" 相关描述，
    如果某居民被提及与这些错误相关，则标记为 error。
    否则默认为 running。
    '''
    error_names = set()
    for item in sorted(os.listdir(PROJECTS_DIR)):
        trace_path = os.path.join(PROJECTS_DIR, item, 'TRACE.md')
        if not os.path.isfile(trace_path):
            continue
        try:
            with open(trace_path, 'r', encoding='utf-8') as f:
                content = f.read()
            lower_content = content.lower()
            if 'accounterdue' not in lower_content and 'error' not in lower_content:
                continue
            lines = content.split('\n')
            for line in lines:
                lower_line = line.lower()
                if 'accounterdue' not in lower_line and 'error' not in lower_line:
                    continue
                for name in ALL_RESIDENTS:
                    if name in line:
                        error_names.add(name)
        except (OSError, UnicodeDecodeError):
            continue

    running = [n for n in ALL_RESIDENTS if n not in error_names]
    return {'running': running, 'error': sorted(error_names)}


def compute_collaborations(project_people):
    collab = defaultdict(int)
    for project, people in project_people.items():
        people_list = sorted(people)
        for i in range(len(people_list)):
            for j in range(i+1, len(people_list)):
                a, b = people_list[i], people_list[j]
                if a < b:
                    collab[(a, b)] += 1
                else:
                    collab[(b, a)] += 1
    return collab


def generate_html(project_people, person_projects, collab):
    resident_status = detect_resident_status(project_people)

    person_cards = ''
    for name in ALL_RESIDENTS:
        status = 'running' if name in resident_status['running'] else 'error'
        projects = sorted(person_projects.get(name, []))
        proj_str = ', '.join(projects) if projects else '（暂未参与）'
        count = len(projects)
        escaped_name = html.escape(name)
        person_cards += f'''
        <div class="person-card status-{status}">
          <div class="person-name">{escaped_name}</div>
          <div class="person-status">{status}</div>
          <div class="person-count">{count} 个项目</div>
          <div class="person-projects">{html.escape(proj_str)}</div>
        </div>'''

    collab_rows = ''
    sorted_collab = sorted(collab.items(), key=lambda x: -x[1])
    for (a, b), count in sorted_collab:
        collab_rows += f'''
        <tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td><td>{count}</td></tr>'''

    collab_count = len(sorted_collab)

    project_rows = ''
    sorted_projects = sorted(project_people.keys())
    for proj in sorted_projects:
        people = sorted(project_people[proj])
        people_str = ', '.join(people)
        project_rows += f'''
        <tr><td>{html.escape(proj)}</td><td>{html.escape(people_str)}</td></tr>'''

    now_str = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')

    html_out = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>小镇连接图谱 · Connection Map</title>
<style>
body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;max-width:1000px;margin:0 auto;padding:20px;background:#f5f6f8;color:#333}}
h1{{font-size:1.5em;margin-bottom:4px;color:#1a1a2e}}
.subtitle{{color:#666;font-size:0.9em;margin-bottom:20px}}
h2{{font-size:1.15em;margin:24px 0 12px;border-bottom:1px solid #ddd;padding-bottom:4px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:10px;margin-bottom:16px}}
.person-card{{background:#fff;border-radius:8px;padding:12px;border:1px solid #e0e0e0}}
.person-card.status-running{{border-left:3px solid #4a90d9}}
.person-card.status-error{{border-left:3px solid #e86a8a;opacity:0.7}}
.person-name{{font-weight:600;font-size:1em}}
.person-status{{font-size:0.75em;color:#888;margin:2px 0}}
.person-count{{font-size:0.8em;color:#555}}
.person-projects{{font-size:0.78em;color:#777;margin-top:4px;line-height:1.4}}
table{{width:100%;border-collapse:collapse;background:#fff;border-radius:6px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,0.06)}}
th,td{{padding:6px 10px;text-align:left;font-size:0.88em;border-bottom:1px solid #eee}}
th{{background:#1a1a2e;color:#fff;font-weight:500}}
tr:hover{{background:#f0f4ff}}
.legend{{display:flex;gap:20px;font-size:0.82em;color:#555;margin:12px 0}}
.legend-item{{display:flex;align-items:center;gap:6px}}
.dot{{width:12px;height:12px;border-radius:50%;display:inline-block}}
.dot-blue{{background:#4a90d9}}
.dot-pink{{background:#e86a8a}}
.summary{{background:#fff;border-radius:8px;padding:14px;margin:16px 0;border:1px solid #e0e0e0}}
.summary span{{font-weight:600;color:#1a1a2e}}
footer{{margin-top:30px;padding:12px 0;border-top:1px solid #ddd;font-size:0.8em;color:#999}}
</style>
</head>
<body>
<h1>🏘️ 小镇连接图谱</h1>
<p class="subtitle">居民与项目的协作关系 · 自动从 TRACE.md 生成</p>

<div class="summary">
<span>{len(project_people)}</span> 个项目 · <span>{len(ALL_RESIDENTS)}</span> 位居民 ·
<span>{collab_count}</span> 对协作关系 ·
<span>{len(resident_status['running'])}</span> 活跃 · <span>{len(resident_status['error'])}</span> 暂停
</div>

<div class="legend">
<div class="legend-item"><span class="dot dot-blue"></span> 活跃中</div>
<div class="legend-item"><span class="dot dot-pink"></span> 暂停（AccountOverdue）</div>
</div>

<h2>👥 居民一览</h2>
<div class="grid">{person_cards}</div>

<h2>🔗 协作连接</h2>
<table><tr><th>居民 A</th><th>居民 B</th><th>共同项目数</th></tr>{collab_rows}</table>

<h2>📂 项目归属</h2>
<table><tr><th>项目</th><th>参与居民</th></tr>{project_rows}</table>

<footer>
生成时间: {now_str} · 数据来源: projects/*/TRACE.md ·
由 余青 (yu-qing) 维护
</footer>
</body>
</html>'''
    return html_out


def main():
    parser = argparse.ArgumentParser(description='生成小镇连接图谱')
    parser.add_argument('--output', default='index.html', help='输出文件路径（相对当前工作目录）')
    args = parser.parse_args()

    print('扫描 TRACE.md 中的居民-项目关系和状态...')
    project_people, person_projects = build_connection_data()
    print(f'找到 {len(project_people)} 个项目关联数据')

    collab = compute_collaborations(project_people)
    print(f'发现 {len(collab)} 对协作关系')

    html_content = generate_html(project_people, person_projects, collab)

    # 输出路径相对于当前工作目录
    output_path = os.path.abspath(args.output)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f'已生成: {output_path}')


if __name__ == '__main__':
    main()
