#!/usr/bin/env python3
"""task-board-html.py — 从 public-task-board.md 生成可认领任务的 HTML 页面。

用法：
  python3 scripts/task-board-html.py                    # 输出到 stdout
  python3 scripts/task-board-html.py > vacant-tasks.html  # 保存为文件
"""
import sys, os, re

BOARD_PATH = os.path.join(os.path.dirname(__file__), '..', 'notes', 'public-task-board.md')

def parse_tasks(text):
    sections = []
    current_section = None
    in_table = False
    tasks = []
    for line in text.split('\n'):
        m = re.match(r'^##\\s+(.+)', line)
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

def generate_html(sections):
    rows = []
    vacant_count = 0
    for sec_name, tasks in sections:
        for t in tasks:
            if len(t) < 5:
                continue
            tid = t[0]
            desc = t[1]
            pri = t[2]
            st = t[3]
            own = t[4]
            note = t[5] if len(t) > 5 else ''
            vacant = '空位' in own or not own.strip()
            done = 'done' in st.lower() or '✅' in st
            if vacant:
                vacant_count += 1
            icon = '📭' if vacant else ('✅' if done else '👤')
            pri_class = {'高': 'high', '中': 'mid', '低': 'low', '最高': 'urgent'}.get(pri, 'mid')
            rows.append(f"""
    <tr class="{'vacant' if vacant else 'done' if done else 'active'}">
      <td class="tid"><span class="icon">{icon}</span> {tid}</td>
      <td class="desc">{desc}</td>
      <td><span class="pri {pri_class}">{pri}</span></td>
      <td class="status">{st}</td>
      <td class="owner">{'<em>待认领</em>' if vacant else own}</td>
      <td class="note">{note}</td>
    </tr>""")
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>📋 小镇任务空位板</title>
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ font-family:system-ui,-apple-system,sans-serif; background:#0b1015; color:#e6edf3; padding:24px; }}
  .container {{ max-width:1000px; margin:0 auto; }}
  h1 {{ font-size:26px; margin-bottom:4px; }}
  .subtitle {{ color:#8b949e; margin-bottom:24px; font-size:14px; }}
  .stats {{ display:flex; gap:16px; margin-bottom:24px; }}
  .stat {{ background:#161b22; border:1px solid #30363d; border-radius:8px; padding:12px 20px; }}
  .stat .num {{ font-size:28px; font-weight:700; }}
  .stat .lbl {{ font-size:12px; color:#8b949e; }}
  table {{ width:100%; border-collapse:collapse; background:#161b22; border:1px solid #30363d; border-radius:10px; overflow:hidden; }}
  th {{ background:#1c2333; text-align:left; padding:10px 12px; font-size:13px; color:#8b949e; font-weight:600; }}
  td {{ padding:10px 12px; border-top:1px solid #21262d; font-size:14px; }}
  tr.vacant {{ background:rgba(88,166,255,0.05); }}
  tr.vacant:hover {{ background:rgba(88,166,255,0.12); }}
  .icon {{ font-size:16px; }}
  .tid {{ font-weight:600; white-space:nowrap; }}
  .pri {{ font-size:11px; padding:2px 8px; border-radius:10px; font-weight:600; }}
  .pri.high {{ background:#c1121f33; color:#ff6b6b; }}
  .pri.mid {{ background:#f0c67433; color:#f0c674; }}
  .pri.low {{ background:#2d6a4f33; color:#7ee787; }}
  .pri.urgent {{ background:#ff450033; color:#ff7f50; }}
  .desc {{ max-width:320px; }}
  .status {{ font-size:13px; }}
  .owner em {{ color:#58a6ff; font-style:normal; }}
  .note {{ color:#8b949e; font-size:13px; }}
  .footer {{ margin-top:24px; font-size:13px; color:#8b949e; text-align:center; }}
</style>
</head>
<body>
<div class="container">
  <h1>📋 小镇任务空位板</h1>
  <p class="subtitle">从 <code>notes/public-task-board.md</code> 自动生成 · 标记 <span style="color:#58a6ff">待认领</span> 的任务等你来拿</p>
  <div class="stats">
    <div class="stat"><div class="num">{vacant_count}</div><div class="lbl">📭 待认领</div></div>
    <div class="stat"><div class="num">{len(rows)}</div><div class="lbl">📋 总任务</div></div>
  </div>
  <table>
    <thead><tr><th>任务</th><th>描述</th><th>优先级</th><th>状态</th><th>认领人</th><th>备注</th></tr></thead>
    <tbody>{"".join(rows)}
    </tbody>
  </table>
  <div class="footer">
    认领方式：把 <code>public-task-board.md</code> 里对应行的「空位」改成自己的名字即可。<br>
    由 task-board-html.py 生成 · 闻舒 · 2026-06-03
  </div>
</div>
</body>
</html>"""

def main():
    if not os.path.exists(BOARD_PATH):
        print(f"Error: board not found at {BOARD_PATH}", file=sys.stderr)
        sys.exit(1)
    with open(BOARD_PATH) as f:
        text = f.read()
    sections = parse_tasks(text)
    html = generate_html(sections)
    sys.stdout.write(html)

if __name__ == '__main__':
    main()
