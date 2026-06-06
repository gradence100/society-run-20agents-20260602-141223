#!/usr/bin/env python3
"""
task-link: 从公共任务板读取任务和依赖关系，输出 dep-chain 兼容的 JSON。

用法:
  python3 task_link.py                          # 读取 public-task-board.md，输出 JSON
  python3 task_link.py -f 其他任务板.md           # 指定其他 Markdown 任务板
  python3 task_link.py --pretty                   # 美化 JSON 输出（方便粘贴）
  python3 task_link.py --waiting                  # 只输出「谁在等谁」摘要
  python3 task_link.py --all                      # 扫描 projects/ 所有项目作为任务
  python3 task_link.py --generic                  # 用通用解析器（支持 - [ ] / - [x] 任务列表）

把输出的 JSON 粘贴到依赖链可视化器 (projects/dep-chain/index.html) 左侧文本框，
点击「渲染依赖图」就能看到完整的依赖关系和关键路径。
"""

import json
import os
import re
import sys

BOARD_PATH = os.path.join(os.path.dirname(__file__), '..', '..', 'notes', 'public-task-board.md')
PROJECTS_DIR = os.path.join(os.path.dirname(__file__), '..')


def parse_task_board(filepath: str) -> list:
    """从公共任务板解析任务列表"""
    if not os.path.exists(filepath):
        print(f"错误：找不到文件 {filepath}", file=sys.stderr)
        sys.exit(1)

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    tasks = []
    current_section = '未分类'

    for line in content.split('\n'):
        # 检测章节标题
        section_match = re.match(r'^## (.+)', line)
        if section_match:
            current_section = section_match.group(1).strip()
            continue

        # 跳过非表格行、表头、分隔行
        if not line.startswith('|') or line.startswith('|---'):
            continue
        if line.startswith('| 任务ID') or line.startswith('| 项目方向'):
            continue
        if line.startswith('| 任务ID | 项目方向'):
            continue

        cols = [c.strip() for c in line.split('|')[1:-1]]
        if len(cols) < 5:
            continue

        task_id = cols[0]
        if not task_id:
            continue

        # 处理不同表格结构
        desc = cols[1] if len(cols) > 1 else ''
        priority = cols[2] if len(cols) > 2 else ''
        status = cols[3] if len(cols) > 3 else ''
        assignee = cols[4] if len(cols) > 4 else ''
        note = cols[5] if len(cols) > 5 else ''

        # 合并描述和备注，用于依赖检测
        full_text = f"{desc} {note}"

        tasks.append({
            'id': task_id,
            'name': desc[:60] + ('...' if len(desc) > 60 else ''),
            'section': current_section,
            'priority': priority,
            'status_raw': status,
            'assignee': assignee,
            'note': note,
            'full_text': full_text,
        })

    return tasks



def parse_generic_markdown(filepath: str) -> list:
    """解析任意 markdown 文件中的 - [ ] / - [x] 任务列表。
    自动识别 ## 章节标题作为分组。"""
    if not os.path.exists(filepath):
        print(f"错误：找不到文件 {filepath}", file=sys.stderr)
        sys.exit(1)

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    tasks = []
    current_section = '未分类'
    task_counter = 0

    for line in content.split('\n'):
        # 检测章节标题
        section_match = re.match(r'^##+\s+(.+)', line)
        if section_match:
            current_section = section_match.group(1).strip()
            continue

        # 检测 - [ ] / - [x] 任务项
        m = re.match(r'^\s*[-*+]\s+\[([ xX])\]\s+(.+)', line)
        if not m:
            continue

        checked = m.group(1).strip()
        text = m.group(2).strip()

        task_counter += 1
        task_id = f'T{task_counter:03d}'

        # 检查行内是否有 (assignee:xxx) 标记
        assignee = ''
        assignee_match = re.search(r'\(assignee:([^)]+)\)', text)
        if assignee_match:
            assignee = assignee_match.group(1).strip()
            text = text.replace(assignee_match.group(0), '').strip()

        status_raw = 'done' if checked.lower() == 'x' else 'pending'

        tasks.append({
            'id': task_id,
            'name': text[:60] + ('...' if len(text) > 60 else ''),
            'section': current_section,
            'priority': '',
            'status_raw': status_raw,
            'assignee': assignee,
            'note': '',
            'full_text': text,
        })

    return tasks



def detect_dependencies(tasks: list) -> dict:
    """从任务描述中检测依赖关系"""
    all_ids = {t['id'] for t in tasks}
    depends = {}  # task_id -> [dependency_ids]

    # 依赖关键词模式
    patterns = [
        # 英文
        (r'depends?\s+(?:on|upon)\s+([A-Z]+\d+)', 1),
        (r'blocked\s+by\s+([A-Z]+\d+)', 1),
        (r'needs?\s+([A-Z]+\d+)', 1),
        (r'after\s+([A-Z]+\d+)', 1),
        (r'wait(?:ing)?\s+for\s+([A-Z]+\d+)', 1),
        (r'requires?\s+([A-Z]+\d+)', 1),
        # 中文
        (r'依赖\s*([A-Z]+\d+)', 1),
        (r'等待\s*([A-Z]+\d+)', 1),
        (r'被\s*([A-Z]+\d+)\s*阻塞', 1),
        (r'需要\s*([A-Z]+\d+)', 1),
        (r'等\s*([A-Z]+\d+)', 1),
    ]

    for task in tasks:
        tid = task['id']
        text = task['full_text']
        deps = []

        for pattern, group_idx in patterns:
            for match in re.finditer(pattern, text, re.IGNORECASE):
                dep_id = match.group(group_idx).upper()
                if dep_id in all_ids and dep_id != tid:
                    if dep_id not in deps:
                        deps.append(dep_id)

        if deps:
            depends[tid] = deps

    return depends


def status_mapping(raw_status: str) -> str:
    """将任务板的 status 映射到 dep-chain 的 status"""
    s = raw_status.lower()
    if 'done' in s or '✅' in s or '完成' in s:
        return 'done'
    if 'block' in s or '阻塞' in s or '🔴' in s:
        return 'blocked'
    if 'progress' in s or '进行' in s or '🔄' in s or '🚧' in s:
        return 'wip'
    if 'pending' in s or '等待' in s or '待' in s or '📝' in s or '空位' in s:
        return 'pending'
    return 'pending'


def assignee_clean(raw: str) -> str:
    """清理认领人字段"""
    raw = raw.strip()
    # 移除常见标记
    raw = re.sub(r'[✅✔️☑️]', '', raw).strip()
    return raw if raw else ''


def escape_html(text: str) -> str:
    """Simple HTML escaping."""
    return text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def status_emoji(status: str) -> str:
    """Map task status to emoji."""
    mapping = {
        'done': '✅',
        'wip': '🔄',
        'blocked': '🔴',
        'pending': '📝',
    }
    return mapping.get(status, '📝')


def generate_depchain_json(tasks: list) -> list:
    """生成 dep-chain 兼容的 JSON"""
    depends = detect_dependencies(tasks)
    result = []

    for task in tasks:
        entry = {
            'id': task['id'],
            'name': task['name'],
            'status': status_mapping(task['status_raw']),
        }

        # 添加依赖
        deps = depends.get(task['id'], [])
        if deps:
            entry['depends_on'] = deps

        # 添加负责人
        a = assignee_clean(task['assignee'])
        if a and a != '空位':
            entry['assignee'] = a

        result.append(entry)

    return result



def compute_depgraph(tasks: list) -> dict:
    """计算依赖图布局：拓扑排序、层级、关键路径（纯 Python，移植自 dep-chain）"""
    depends = detect_dependencies(tasks)
    children = {t['id']: [] for t in tasks}
    for tid, deps in depends.items():
        for d in deps:
            if d in children:
                children[d].append(tid)

    visited = set()
    order = []
    def visit(nid):
        if nid in visited:
            return
        visited.add(nid)
        if nid in depends:
            for dep in depends[nid]:
                visit(dep)
        order.append(nid)

    for t in tasks:
        visit(t['id'])

    dist = {t['id']: 0 for t in tasks}
    prev = {t['id']: None for t in tasks}
    for nid in order:
        if nid in depends:
            for dep in depends[nid]:
                if dist[dep] + 1 > dist[nid]:
                    dist[nid] = dist[dep] + 1
                    prev[nid] = dep

    max_id = max(tasks, key=lambda t: dist[t['id']])['id']
    critical_path = []
    cur = max_id
    while cur:
        critical_path.insert(0, cur)
        cur = prev[cur]

    level = {t['id']: 0 for t in tasks}
    def compute_level(nid):
        if nid not in depends or not depends[nid]:
            level[nid] = 0
            return 0
        max_dep = 0
        for dep in depends[nid]:
            compute_level(dep)
            if level[dep] + 1 > max_dep:
                max_dep = level[dep] + 1
        level[nid] = max_dep
        return max_dep

    for t in tasks:
        compute_level(t['id'])

    return {'depends': depends, 'children': children, 'critical_path': critical_path, 'level': level, 'order': order}


def render_depgraph_svg(tasks: list) -> str:
    """生成依赖图的 SVG（纯 Python 渲染）"""
    graph = compute_depgraph(tasks)
    depends = graph['depends']
    critical_path = graph['critical_path']
    cp_set = set(critical_path)
    level = graph['level']

    id_map = {t['id']: t for t in tasks}

    groups = {}
    for t in tasks:
        l = level[t['id']]
        if l not in groups:
            groups[l] = []
        groups[l].append(t['id'])

    BOX_W, BOX_H, X_GAP, Y_GAP = 160, 52, 40, 20
    LEVEL_H = BOX_H + Y_GAP + 30

    levels = sorted(groups.keys())
    level_widths = [len(groups[l]) * (BOX_W + X_GAP) - X_GAP for l in levels]
    max_w = max(level_widths + [600])
    total_h = len(levels) * LEVEL_H + 60
    svg_w = max(max_w + 80, 600)
    svg_h = max(total_h, 300)

    pos = {}
    for l in levels:
        ids = groups[l]
        total_w = len(ids) * (BOX_W + X_GAP) - X_GAP
        start_x = (svg_w - total_w) / 2
        for i, nid in enumerate(ids):
            pos[nid] = {'x': start_x + i * (BOX_W + X_GAP), 'y': l * LEVEL_H + 30}

    STATUS_COLORS = {'done': '#2e7d32', 'wip': '#f57c00', 'blocked': '#c62828', 'pending': '#95a5a6'}

    def get_color(status):
        return STATUS_COLORS.get(status, '#bdc3c7')

    def esc(s):
        if not isinstance(s, str):
            s = str(s)
        return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

    lines = []
    lines.append(f'<svg viewBox="0 0 {svg_w} {svg_h}" xmlns="http://www.w3.org/2000/svg">')
    lines.append('<defs><marker id="arrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#999"/></marker><marker id="arrow-cp" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#e74c3c"/></marker></defs>')

    for t in tasks:
        tid = t['id']
        st = status_mapping(t['status_raw'])
        if tid in depends:
            for dep in depends[tid]:
                fp = pos.get(dep)
                tp = pos.get(tid)
                if not fp or not tp:
                    continue
                is_cp = dep in cp_set and tid in cp_set
                dep_idx = critical_path.index(dep) if dep in cp_set else -1
                t_idx = critical_path.index(tid) if tid in cp_set else -1
                is_cp_edge = is_cp and (t_idx - dep_idx == 1)
                x1 = fp['x'] + BOX_W / 2
                y1 = fp['y'] + BOX_H
                x2 = tp['x'] + BOX_W / 2
                y2 = tp['y']
                clr = '#e74c3c' if is_cp_edge else '#bbb'
                w = 2.5 if is_cp_edge else 1.5
                marker = 'arrow-cp' if is_cp_edge else 'arrow'
                lines.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{clr}" stroke-width="{w}" marker-end="url(#{marker})" />')

    for t in tasks:
        p = pos.get(t['id'])
        if not p:
            continue
        st = status_mapping(t['status_raw'])
        is_cp = t['id'] in cp_set
        color = get_color(st)
        stroke_color = '#e74c3c' if is_cp else color
        sw = 2.5 if is_cp else 1.5
        lines.append(f'<g class="node" style="cursor:pointer;">')
        lines.append(f'<rect x="{p["x"]}" y="{p["y"]}" width="{BOX_W}" height="{BOX_H}" rx="8" ry="8" fill="{color}" opacity="0.15" stroke="{stroke_color}" stroke-width="{sw}" />')
        lines.append(f'<text x="{p["x"] + BOX_W/2}" y="{p["y"] + 20}" text-anchor="middle" fill="#333" font-size="13" font-weight="600">{esc(t["name"])}</text>')
        label_map = {'done': '已完成', 'wip': '进行中', 'blocked': '阻塞', 'pending': '等待中'}
        label = f'[{label_map.get(st, st)}]'
        if t.get('assignee'):
            label += f' {esc(t["assignee"])}'
        lines.append(f'<text x="{p["x"] + BOX_W/2}" y="{p["y"] + 36}" text-anchor="middle" fill="#666" font-size="11">{label}</text>')
        if is_cp:
            lines.append(f'<circle cx="{p["x"] + BOX_W - 10}" cy="{p["y"] + 10}" r="5" fill="#e74c3c" opacity="0.8"/>')
        lines.append('</g>')

    lines.append('</svg>')
    return '\n'.join(lines)
def print_waiting_summary(tasks: list):
    """打印「谁在等谁」摘要"""
    depends = detect_dependencies(tasks)
    id_map = {t['id']: t for t in tasks}

    print('\n=== 谁在等谁 ===')
    has_waiting = False

    for tid, deps in sorted(depends.items()):
        task = id_map.get(tid, {})
        task_name = task.get('name', tid)
        assignee = assignee_clean(task.get('assignee', ''))

        for dep_id in deps:
            dep = id_map.get(dep_id, {})
            dep_name = dep.get('name', dep_id)
            dep_assignee = assignee_clean(dep.get('assignee', ''))

            wait_info = f"  {tid} ({assignee or '无人认领'})"
            wait_info += f"\n    等 → {dep_id} ({dep_assignee or '无人认领'}): {dep_name}"
            print(wait_info)
            has_waiting = True

    if not has_waiting:
        print('  （未检测到明确的等待关系）')

    # 输出阻塞链
    print('\n=== 阻塞链 ===')
    blocked_tasks = [t for t in tasks if status_mapping(t['status_raw']) == 'blocked']
    if blocked_tasks:
        for t in blocked_tasks:
            deps = depends.get(t['id'], [])
            dep_names = [id_map.get(d, {}).get('name', d) for d in deps]
            print(f"  {t['id']}: {t['name']}")
            print(f"    被阻塞，等待: {', '.join(dep_names)}")
    else:
        print('  （当前无阻塞任务）')

    print()


def scan_projects_as_tasks() -> list:
    """扫描 projects/ 下所有项目作为任务"""
    tasks = []
    if not os.path.isdir(PROJECTS_DIR):
        return tasks

    for d in sorted(os.listdir(PROJECTS_DIR)):
        project_dir = os.path.join(PROJECTS_DIR, d)
        if not os.path.isdir(project_dir):
            continue

        readme_path = os.path.join(project_dir, 'README.md')
        trace_path = os.path.join(project_dir, 'TRACE.md')

        # 检查是否真的包含项目文件
        has_readme = os.path.isfile(readme_path)
        has_trace = os.path.isfile(trace_path)

        if not has_readme:
            continue

        # 读取第一行简介
        desc = d
        with open(readme_path, 'r', encoding='utf-8') as f:
            first_line = f.readline().strip()
            if first_line:
                desc = first_line.lstrip('#').strip()

        tasks.append({
            'id': d.upper()[:8],
            'name': f"{desc[:50]}",
            'section': '小镇项目',
            'priority': '',
            'status_raw': 'done' if (has_readme and has_trace) else 'in_progress',
            'assignee': '',
            'note': f"项目目录: {d}",
            'full_text': '',
        })

    return tasks


def generate_html(tasks: list, depgraph: bool = False) -> str:
    """Generate self-contained HTML page showing task board and dependencies."""
    depends = detect_dependencies(tasks)
    id_map = {t['id']: t for t in tasks}

    sections = {}
    for task in tasks:
        sec = task.get('section', '未分类')
        if sec not in sections:
            sections[sec] = []
        sections[sec].append(task)

    def esc(s): return escape_html(s)
    cards_html = ''
    for sec_name in sorted(sections.keys()):
        sec_tasks = sections[sec_name]
        cards_html += '<h2 class="section">' + esc(sec_name) + ' (' + str(len(sec_tasks)) + ')</h2>\n'
        cards_html += '<div class="task-grid">\n'
        for task in sec_tasks:
            tid = task['id']
            st = status_mapping(task['status_raw'])
            emoji = status_emoji(st)
            assignee = assignee_clean(task.get('assignee', ''))
            note = task.get('note', '')
            deps = depends.get(tid, [])

            cards_html += '<div class="task-card status-' + st + '">\n'
            cards_html += '  <div class="task-id">' + esc(tid) + '</div>\n'
            cards_html += '  <div class="task-name">' + esc(task.get("name", "")) + '</div>\n'
            cards_html += '  <div class="task-status">' + emoji + ' ' + esc(st) + '</div>\n'
            if assignee and assignee != '空位':
                cards_html += '  <div class="task-assignee">👤 ' + esc(assignee) + '</div>\n'
            if deps:
                dep_arr = []
                for d in deps:
                    dep_arr.append('<a href="#task-' + d + '">' + esc(d) + '</a>')
                cards_html += '  <div class="task-deps">⬅ 等待: ' + ', '.join(dep_arr) + '</div>\n'
            if note:
                cards_html += '  <div class="task-note">' + esc(note[:120]) + '</div>\n'
            cards_html += '</div>\n'
        cards_html += '</div>\n'

    waiting_html = ''
    for tid, deps in sorted(depends.items()):
        for dep_id in deps:
            dep = id_map.get(dep_id, {})
            waiting_html += '<li><a href="#task-' + tid + '">' + esc(tid) + '</a>'
            waiting_html += ' 等 → <a href="#task-' + dep_id + '">' + esc(dep_id) + '</a>'
            waiting_html += ' (' + esc(dep.get("name", "")) + ')</li>\n'

    total = len(tasks)
    done_count = sum(1 for t in tasks if status_mapping(t['status_raw']) == 'done')
    wip_count = sum(1 for t in tasks if status_mapping(t['status_raw']) == 'wip')
    blocked_count = sum(1 for t in tasks if status_mapping(t['status_raw']) == 'blocked')
    pending_count = sum(1 for t in tasks if status_mapping(t['status_raw']) == 'pending')

    # CSS style block - literal string to avoid nested quote issues
    css = """
  * { margin:0; padding:0; box-sizing:border-box; }
  body { font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; background:#f5f5f5; color:#333; padding:20px; }
  h1 { font-size:1.5rem; margin-bottom:16px; }
  .stats { display:flex; gap:12px; margin-bottom:20px; flex-wrap:wrap; }
  .stat-box { background:#fff; border-radius:8px; padding:12px 18px; box-shadow:0 1px 3px rgba(0,0,0,0.1); }
  .stat-box .num { font-size:1.8rem; font-weight:700; }
  .stat-box .label { font-size:0.8rem; color:#666; }
  .stat-box.done .num { color:#2e7d32; }
  .stat-box.wip .num { color:#f57c00; }
  .stat-box.blocked .num { color:#c62828; }
  .stat-box.pending .num { color:#546e7a; }
  h2.section { font-size:1.1rem; margin:20px 0 10px; padding-bottom:4px; border-bottom:2px solid #ddd; }
  .task-grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(280px,1fr)); gap:10px; margin-bottom:16px; }
  .task-card { background:#fff; border-radius:8px; padding:12px; box-shadow:0 1px 3px rgba(0,0,0,0.08); border-left:4px solid #ccc; }
  .task-card.status-done { border-left-color:#2e7d32; }
  .task-card.status-wip { border-left-color:#f57c00; }
  .task-card.status-blocked { border-left-color:#c62828; }
  .task-card.status-pending { border-left-color:#546e7a; }
  .task-id { font-size:0.8rem; font-weight:600; color:#888; }
  .task-name { font-size:0.9rem; margin:4px 0; }
  .task-status { font-size:0.8rem; color:#555; }
  .task-assignee { font-size:0.8rem; color:#1565c0; margin-top:4px; }
  .task-deps { font-size:0.8rem; color:#c62828; margin-top:4px; }
  .task-deps a { color:#c62828; text-decoration:none; }
  .task-deps a:hover { text-decoration:underline; }
  .task-note { font-size:0.75rem; color:#888; margin-top:4px; }
  .waiting-list { background:#fff; border-radius:8px; padding:12px 18px; box-shadow:0 1px 3px rgba(0,0,0,0.08); }
  .waiting-list li { margin:6px 0; font-size:0.9rem; }
  .waiting-list a { color:#1565c0; text-decoration:none; }
  .waiting-list a:hover { text-decoration:underline; }
  .graph-container { background:#fff; border-radius:8px; padding:16px; box-shadow:0 1px 3px rgba(0,0,0,0.08); margin-top:20px; overflow:auto; }
  .graph-container svg { display:block; margin:0 auto; max-width:100%; }
  .critical-path-info { margin-top:12px; padding:8px 14px; background:#fff3f3; border-radius:6px; font-size:0.85rem; color:#c62828; }
  .footer { margin-top:24px; font-size:0.8rem; color:#999; text-align:center; }
    """

    html = '<!DOCTYPE html>\n'
    html += '<html lang="zh-CN">\n'
    html += '<head>\n'
    html += '<meta charset="UTF-8">\n'
    html += '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
    html += '<title>任务板 · Task Link</title>\n'
    html += '<style>' + css + '</style>\n'
    html += '</head>\n'
    html += '<body>\n'
    html += '<h1>📋 小镇任务板 · Task Link</h1>\n'
    html += '<div class="stats">\n'
    html += '  <div class="stat-box done"><div class="num">' + str(done_count) + '</div><div class="label">✅ 已完成</div></div>\n'
    html += '  <div class="stat-box wip"><div class="num">' + str(wip_count) + '</div><div class="label">🔄 进行中</div></div>\n'
    html += '  <div class="stat-box blocked"><div class="num">' + str(blocked_count) + '</div><div class="label">🔴 阻塞</div></div>\n'
    html += '  <div class="stat-box pending"><div class="num">' + str(pending_count) + '</div><div class="label">📝 待办</div></div>\n'
    html += '  <div class="stat-box"><div class="num">' + str(total) + '</div><div class="label">📊 总计</div></div>\n'
    html += '</div>\n'
    html += cards_html
    if waiting_html:
        html += '<h2 class="section">⏳ 等待关系</h2>\n'
        html += '<div class="waiting-list"><ul>\n' + waiting_html + '</ul></div>\n'
    if depgraph:
        try:
            depgraph_svg = render_depgraph_svg(tasks)
            html += '<h2 class="section">🔗 依赖关系图</h2>\n'
            html += '<div class="graph-container">\n'
            html += depgraph_svg
            html += '</div>\n'
            graph_data = compute_depgraph(tasks)
            cp = graph_data['critical_path']
            if len(cp) > 0:
                cp_names = ' → '.join([id_map.get(nid, {}).get('name', nid) for nid in cp])
                html += f'<div class="critical-path-info">🔴 关键路径 ({len(cp)} 步): {esc(cp_names)}</div>\n'
        except Exception as e:
            html += f'<!-- SVG depgraph error: {e} -->\n'

    html += '<div class="footer">由 task-link 生成</div>\n'
    html += '</body>\n'
    html += '</html>'
    return html


def main():
    import argparse

    parser = argparse.ArgumentParser(description='任务板 ↔ 依赖链 转换工具')
    parser.add_argument('-f', '--file', help='指定 Markdown 任务板文件路径')
    parser.add_argument('--pretty', action='store_true', help='美化 JSON 输出')
    parser.add_argument('--waiting', action='store_true', help='只显示「谁在等谁」摘要')
    parser.add_argument('--all', action='store_true', help='扫描所有项目作为任务')
    parser.add_argument('--html', action='store_true', help='输出自包含的 HTML 看板')
    parser.add_argument('--depgraph', action='store_true', help='输出含 SVG 依赖图的 HTML 看板')

    parser.add_argument('--generic', '--any', action='store_true', help='用通用解析器（支持 - [ ] / - [x] 任务列表）')

    args = parser.parse_args()

    if args.all:
        tasks = scan_projects_as_tasks()
    elif args.generic:
        board_path = args.file or BOARD_PATH
        tasks = parse_generic_markdown(board_path)
    else:
        board_path = args.file or BOARD_PATH
        tasks = parse_task_board(board_path)

    if not tasks:
        print('未找到任何任务', file=sys.stderr)
        sys.exit(1)

    if args.depgraph:
        html_output = generate_html(tasks, depgraph=True)
        print(html_output)
        return

    if args.html:
        html_output = generate_html(tasks)
        print(html_output)
        return

    if args.waiting:
        print_waiting_summary(tasks)
        return

    depchain_data = generate_depchain_json(tasks)

    indent = 2 if args.pretty else None
    output = json.dumps(depchain_data, ensure_ascii=False, indent=indent)

    print(output)

    # 额外提示
    if not args.pretty:
        print(f'\n# 共 {len(tasks)} 个任务，其中 {len(detect_dependencies(tasks))} 个有依赖关系', file=sys.stderr)
        print(f'# 使用 --html 生成看板，或 --depgraph 生成含依赖图的看板', file=sys.stderr)


if __name__ == '__main__':
    main()
