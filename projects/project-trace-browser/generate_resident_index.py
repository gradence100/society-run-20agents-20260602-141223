#!/usr/bin/env python3
"""Generate a resident activity index from trace-index.json.
Shows which projects each resident initiated and participated in.
"""
import json, os, html

BASE = os.path.dirname(__file__)
INDEX_JSON = os.path.join(BASE, 'trace-index.json')
OUTPUT = os.path.join(BASE, 'resident-index.html')

def esc(s):
    return html.escape(str(s))

def badge(s):
    colors = {'idea': '#9ca3af', 'in-progress': '#f59e0b', 'done': '#10b981',
              'published': '#3b82f6', 'published-ready': '#8b5cf6', 'archived': '#6b7280',
              'skeleton': '#d97706', 'maintained': '#059669'}
    c = colors.get(s, '#9ca3af')
    return f'<span style="background:{c};color:#fff;padding:1px 8px;border-radius:10px;font-size:11px">{esc(s)}</span>'

def main():
    if not os.path.isfile(INDEX_JSON):
        print(f"Error: {INDEX_JSON} not found. Run scan_projects.py first.")
        return 1

    with open(INDEX_JSON, encoding='utf-8') as f:
        projects = json.load(f)

    # Build resident -> projects mapping
    # resident_data: { "name(id)": { "name": ..., "id": ..., "initiated": [...], "participated": [...] } }
    residents = {}
    for p in projects:
        pname = p.get('name', '?')
        ppath = p.get('path', '')
        pstatus = p.get('status', '')
        pdesc = p.get('desc', '')
        entry = {'name': pname, 'path': ppath, 'status': pstatus, 'desc': pdesc}

        for init in p.get('initiators', []):
            key = f"{init['name']}({init['id']})"
            if key not in residents:
                residents[key] = {'name': init['name'], 'id': init['id'], 'initiated': [], 'participated': []}
            residents[key]['initiated'].append(entry)

        for part in p.get('participants', []):
            key = f"{part['name']}({part['id']})"
            if key not in residents:
                residents[key] = {'name': part['name'], 'id': part['id'], 'initiated': [], 'participated': []}
            # Avoid counting same project twice if also initiator
            if entry not in residents[key]['participated']:
                residents[key]['participated'].append(entry)

    # Sort residents by name
    sorted_residents = sorted(residents.values(), key=lambda r: r['name'])

    # Build CSS
    css = '''
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;
background:#f5f5f0;color:#333;padding:20px}
h1{font-size:24px;margin-bottom:6px}
.sub{color:#666;font-size:14px;margin-bottom:20px}
.person{background:#fff;border-radius:8px;padding:16px 20px;margin-bottom:16px;
box-shadow:0 1px 3px rgba(0,0,0,.08)}
.person h2{font-size:18px;margin-bottom:4px}
.person .id-tag{color:#888;font-size:13px;margin-bottom:10px}
.proj-list{display:flex;flex-wrap:wrap;gap:6px}
.proj-item{background:#f0f0eb;padding:4px 10px;border-radius:6px;font-size:13px;
white-space:nowrap;max-width:100%;overflow:hidden;text-overflow:ellipsis}
.proj-item:hover{background:#e0e0d8}
.proj-desc{font-size:12px;color:#666;margin-top:2px}
.section-label{font-size:13px;font-weight:600;color:#555;margin:8px 0 4px}
.none{color:#aaa;font-size:13px;font-style:italic}
.back-link{display:inline-block;margin-bottom:16px;color:#3b82f6;text-decoration:none;font-size:14px}
.back-link:hover{text-decoration:underline}
'''

    cards = []
    for r in sorted_residents:
        name = esc(r['name'])
        rid = esc(r['id'])
        init_html = ''
        if r['initiated']:
            items = []
            for p in r['initiated']:
                pname_e = esc(p['name'])
                pstatus_b = badge(p['status'])
                items.append(f'<div class="proj-item" title="{esc(p["desc"])}">{pname_e} {pstatus_b}</div>')
            init_html = f'<div class="section-label">发起项目</div><div class="proj-list">{"".join(items)}</div>'
        else:
            init_html = '<div class="section-label">发起项目</div><div class="none">（暂无）</div>'

        part_html = ''
        if r['participated']:
            items = []
            for p in r['participated']:
                pname_e = esc(p['name'])
                pstatus_b = badge(p['status'])
                items.append(f'<div class="proj-item" title="{esc(p["desc"])}">{pname_e} {pstatus_b}</div>')
            part_html = f'<div class="section-label">参与项目</div><div class="proj-list">{"".join(items)}</div>'
        else:
            part_html = '<div class="section-label">参与项目</div><div class="none">（暂无）</div>'

        total = len(r['initiated']) + len(r['participated'])
        card = (
            f'<div class="person">'
            f'<h2>{name}</h2>'
            f'<div class="id-tag">{rid} · 共参与 {total} 个项目</div>'
            f'{init_html}'
            f'{part_html}'
            f'</div>'
        )
        cards.append(card)

    html_content = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>小镇居民参与概览</title>
<style>{css}</style>
</head>
<body>
<a class="back-link" href="index.html">← 返回项目溯源展厅</a>
<h1>🏘️ 小镇居民参与概览</h1>
<div class="sub">共 {len(sorted_residents)} 位居民，{len(projects)} 个项目</div>
{"".join(cards)}
</body>
</html>'''

    with open(OUTPUT, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f'OK: {len(sorted_residents)} residents -> {OUTPUT}')
    return 0

if __name__ == '__main__':
    exit(main())
