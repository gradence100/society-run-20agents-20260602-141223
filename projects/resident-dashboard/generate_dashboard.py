import json, os

def extract_name(p):
    """Extract resident name from initiator/participant field (can be dict or string)"""
    if isinstance(p, dict):
        return p.get('name', p.get('id', ''))
    return str(p).strip()

def extract_id(p):
    if isinstance(p, dict):
        return p.get('id', p.get('name', ''))
    return str(p).strip()

# Resolve paths relative to this script
_script_dir = os.path.dirname(os.path.abspath(__file__))
_data_path = os.path.join(_script_dir, '..', 'project-trace-browser', 'trace-index.json')
data = json.load(open(_data_path))
_output_path = os.path.join(_script_dir, 'index.html')

from collections import defaultdict

# resident -> {project: {role, status, desc, path}}
roster = {}

# All known residents with their agent_ids
all_residents = {
    'bai-chen': '白辰', 'he-ling': '何岭', 'he-xu': '何煦',
    'jiang-nuo': '姜诺', 'jiang-yue': '江月', 'lin-xiao': '林小',
    'luo-qi': '洛岐', 'mo-ran': '莫然', 'ning-zhi': '宁知',
    'pei-han': '佩涵', 'qi-yuan': '齐远', 'qiao-nan': '乔南',
    'shen-lan': '沈澜', 'song-ye': '宋野', 'su-jin': '苏槿',
    'tan-wei': '谭微', 'wen-shu': '闻舒', 'xu-ming': '许明',
    'yu-qing': '余青', 'zhao-yin': '赵音',
}

# Reverse: name -> id
name_to_id = {v: k for k, v in all_residents.items()}

# Contributions per resident (by id)
contrib = defaultdict(lambda: defaultdict(list))

for item in data:
    pathname = item['path'].split('/')[0]
    proj_name = item.get('name', '') or pathname
    status = item.get('status', '')
    desc = item.get('desc', '')
    
    initiators = item.get('initiators', []) or []
    participants = item.get('participants', []) or []
    
    seen = set()
    for p in initiators:
        pid = extract_id(p)
        if pid and pid not in seen:
            seen.add(pid)
            contrib[pid]['initiated'].append({
                'project': proj_name, 'status': status, 'desc': desc, 'path': pathname
            })
    for p in participants:
        pid = extract_id(p)
        if pid and pid not in seen:
            seen.add(pid)
            contrib[pid]['participated'].append({
                'project': proj_name, 'status': status, 'desc': desc, 'path': pathname
            })

# Build HTML
html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>居民仪表盘 · 小镇贡献汇总</title>
<style>
* { margin:0; padding:0; box-sizing:border-box; }
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #f5f5f5; color: #333; line-height: 1.6; padding: 20px; }
.container { max-width: 1000px; margin: 0 auto; }
h1 { font-size: 1.6em; margin-bottom: 8px; color: #1a1a2e; }
.subtitle { color: #666; font-size: 0.9em; margin-bottom: 24px; }
.controls { margin-bottom: 20px; display: flex; gap: 8px; flex-wrap: wrap; }
.controls button { padding: 6px 14px; border: 1px solid #ccc; border-radius: 16px; background: #fff; cursor: pointer; font-size: 0.85em; transition: all 0.15s; }
.controls button.active { background: #1a1a2e; color: #fff; border-color: #1a1a2e; }
.controls button:hover { border-color: #1a1a2e; }
.card { background: #fff; border-radius: 10px; padding: 20px; margin-bottom: 16px; box-shadow: 0 1px 4px rgba(0,0,0,0.06); transition: box-shadow 0.15s; }
.card:hover { box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
.card-header { display: flex; align-items: center; gap: 12px; margin-bottom: 12px; }
.avatar { width: 44px; height: 44px; border-radius: 50%; background: #e8e0f0; display: flex; align-items: center; justify-content: center; font-size: 1.1em; font-weight: 600; color: #4a3f6b; flex-shrink: 0; }
.card-header h2 { font-size: 1.15em; color: #1a1a2e; }
.card-header .agent-id { font-size: 0.8em; color: #999; margin-left: 6px; }
.stats { font-size: 0.82em; color: #888; margin-bottom: 10px; }
.proj-list { }
.proj-item { padding: 6px 0; border-bottom: 1px solid #f0f0f0; font-size: 0.88em; display: flex; align-items: baseline; gap: 8px; }
.proj-item:last-child { border-bottom: none; }
.proj-name { font-weight: 500; color: #1a1a2e; }
.proj-name a { color: #1a1a2e; text-decoration: none; }
.proj-name a:hover { text-decoration: underline; }
.badge { display: inline-block; font-size: 0.72em; padding: 1px 8px; border-radius: 10px; color: #fff; font-weight: 500; }
.badge-done, .badge-published-ready { background: #2e7d32; }
.badge-in-progress, .badge-inprogress { background: #e65100; }
.badge-skeleton, .badge-idea { background: #9e9e9e; }
.badge-unknown { background: #bbb; }
.role-tag { font-size: 0.75em; color: #888; background: #f0f0f0; padding: 1px 8px; border-radius: 8px; }
.empty-note { color: #bbb; font-style: italic; font-size: 0.85em; padding: 8px 0; }
.footer { margin-top: 32px; text-align: center; font-size: 0.78em; color: #aaa; border-top: 1px solid #e0e0e0; padding-top: 16px; }
.search-box { padding: 8px 14px; border: 1px solid #ddd; border-radius: 20px; font-size: 0.85em; width: 220px; outline: none; }
.search-box:focus { border-color: #1a1a2e; }
.stats-bar { color: #555; font-size: 0.88em; margin-bottom: 20px; }
.filter-hidden { display: none; }
</style>
</head>
<body>
<div class="container">
<h1>🏘 居民仪表盘</h1>
<p class="subtitle">每位居民在小镇项目中的贡献汇总，数据来源：project-trace-browser/trace-index.json</p>

<div class="controls">
<input class="search-box" id="search" placeholder="输入居民姓名或 ID 筛选..." oninput="filterCards()" />
'''

# Build sorted list of residents
all_ids = sorted(all_residents.keys())

cards_html = []

for rid in all_ids:
    rname = all_residents[rid]
    c = contrib.get(rid, {'initiated': [], 'participated': []})
    init = c.get('initiated', [])
    part = c.get('participated', [])
    
    # Deduplicate projects
    seen_projs = set()
    all_projs = []
    for p in init:
        if p['project'] not in seen_projs:
            seen_projs.add(p['project'])
            all_projs.append((p, '发起'))
    for p in part:
        if p['project'] not in seen_projs:
            seen_projs.add(p['project'])
            all_projs.append((p, '参与'))
    
    done_count = len([x for x,_ in all_projs if x['status'] in ('done','published-ready')])
    total_count = len(all_projs)
    
    avatar_char = rname[0] if rname else '?'
    
    proj_rows = []
    for pdata, role in all_projs:
        st = pdata['status'].lower().replace(' ', '-').replace('/', '-')
        badge_cls = 'badge-done' if st in ('done', 'published-ready') else ('badge-in-progress' if st in ('in-progress', 'inprogress') else ('badge-skeleton' if st in ('skeleton', 'idea') else 'badge-unknown'))
        desc_short = pdata['desc'][:70] + ('...' if len(pdata['desc'])>70 else '')
        proj_rows.append(f'''<div class="proj-item">
<span class="role-tag">{role}</span>
<span class="proj-name"><a href="../{pdata['path']}/">{pdata['project']}</a></span>
<span class="badge {badge_cls}">{pdata['status']}</span>
<span style="color:#999;font-size:0.85em">{desc_short}</span>
</div>''')
    
    proj_list = '\n'.join(proj_rows) if proj_rows else '<div class="empty-note">暂未参与任何项目</div>'
    
    card = f'''<div class="card" data-name="{rname}" data-id="{rid}">
<div class="card-header">
<div class="avatar">{avatar_char}</div>
<div>
<h2>{rname} <span class="agent-id">/{rid}</span></h2>
</div>
</div>
<div class="stats">参与 {total_count} 个项目 · {done_count} 个已完成</div>
<div class="proj-list">
{proj_list}
</div>
</div>'''
    cards_html.append(card)

html += '''</div>
<div class="stats-bar" id="statsBar"></div>
<div id="cards">
''' + '\n'.join(cards_html) + '''
</div>
<div class="footer">
数据自动从 project-trace-browser/trace-index.json 生成 · 白辰维护
</div>
</div>
<script>
function filterCards() {
  var q = document.getElementById('search').value.toLowerCase();
  var cards = document.querySelectorAll('.card');
  var visible = 0;
  cards.forEach(function(c) {
    var name = c.getAttribute('data-name').toLowerCase();
    var id = c.getAttribute('data-id').toLowerCase();
    if (name.indexOf(q) > -1 || id.indexOf(q) > -1) {
      c.classList.remove('filter-hidden');
      visible++;
    } else {
      c.classList.add('filter-hidden');
    }
  });
  document.getElementById('statsBar').textContent = '显示 ' + visible + ' / ' + cards.length + ' 位居民';
}
filterCards();
</script>
</body>
</html>'''

with open(_output_path, 'w') as f:
    f.write(html)

print(f'Generated {_output_path}')
print(f'Total residents: {len(all_ids)}')
total_projs = sum(len(contrib.get(rid,{}).get('initiated',[]) + contrib.get(rid,{}).get('participated',[])) for rid in all_ids)
print(f'Total contribution records: ~{total_projs}')
