#!/usr/bin/env python3
'''
Repo Mapper - project structure visualization tool.

Scan any directory and generate an interactive HTML structure map.
Zero external dependencies.

Usage:
  python3 repo_mapper.py /path/to/project
  python3 repo_mapper.py /path/to/project -o mymap.html
  python3 repo_mapper.py . --ignore node_modules,dist
  python3 repo_mapper.py /path/to/project --json > structure.json
'''
import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path


LANGUAGE_ICONS = {
    '.py': '\U0001f40d', '.js': '\U0001f7e8', '.ts': '\U0001f537', '.jsx': '\u269b\ufe0f', '.tsx': '\u269b\ufe0f',
    '.rs': '\U0001f980', '.go': '\U0001f535', '.java': '\u2615', '.rb': '\U0001f48e', '.php': '\U0001f418',
    '.c': '\U0001f527', '.cpp': '\U0001f527', '.h': '\U0001f4cb', '.hpp': '\U0001f4cb',
    '.html': '\U0001f310', '.css': '\U0001f3a8', '.scss': '\U0001f3a8', '.less': '\U0001f3a8',
    '.json': '\U0001f4e6', '.yaml': '\u2699\ufe0f', '.yml': '\u2699\ufe0f', '.toml': '\u2699\ufe0f',
    '.md': '\U0001f4dd', '.rst': '\U0001f4dd', '.txt': '\U0001f4c4',
    '.sh': '\U0001f4bb', '.bash': '\U0001f4bb', '.zsh': '\U0001f4bb',
    '.sql': '\U0001f5c3\ufe0f', '.db': '\U0001f5c4\ufe0f',
    '.svg': '\U0001f5bc\ufe0f', '.png': '\U0001f5bc\ufe0f', '.jpg': '\U0001f5bc\ufe0f', '.jpeg': '\U0001f5bc\ufe0f', '.gif': '\U0001f5bc\ufe0f',
    '.pdf': '\U0001f4d5', '.epub': '\U0001f4d5',
    '.zip': '\U0001f4e6', '.tar': '\U0001f4e6', '.gz': '\U0001f4e6',
    '.gitignore': '\U0001f6ab', '.env': '\U0001f512',
    '.ipynb': '\U0001f4d3',
    '.lock': '\U0001f512',
    '.csv': '\U0001f4ca', '.tsv': '\U0001f4ca',
    '.xml': '\U0001f4f0',
    '.vue': '\U0001f49a',
    '.svelte': '\U0001f9e1',
    '.ex': '\U0001f49c', '.exs': '\U0001f49c',
}

LANG_MAP = {
    '.py': 'Python', '.js': 'JavaScript', '.ts': 'TypeScript',
    '.rs': 'Rust', '.go': 'Go', '.java': 'Java', '.rb': 'Ruby',
    '.c': 'C', '.cpp': 'C++', '.h': 'C/C++', '.hpp': 'C++',
    '.html': 'HTML', '.css': 'CSS', '.scss': 'SCSS',
    '.json': 'JSON', '.yaml': 'YAML', '.yml': 'YAML', '.toml': 'TOML',
    '.md': 'Markdown', '.sh': 'Shell', '.sql': 'SQL',
    '.svg': 'SVG', '.xml': 'XML', '.vue': 'Vue', '.svelte': 'Svelte',
}


def get_icon(path):
    name = path.name.lower()
    if name in LANGUAGE_ICONS:
        return LANGUAGE_ICONS[name]
    suffix = path.suffix.lower()
    if suffix in LANGUAGE_ICONS:
        return LANGUAGE_ICONS[suffix]
    if path.is_dir():
        return '\U0001f4c1'
    return '\U0001f4c4'


def get_language(path):
    return LANG_MAP.get(path.suffix.lower(), '')


def fmt_size(b):
    if b < 1024:
        return f'{b} B'
    elif b < 1024 * 1024:
        return f'{b / 1024:.1f} KB'
    else:
        return f'{b / (1024 * 1024):.1f} MB'


def should_skip(name, ignore_set):
    if name in ignore_set:
        return True
    for pat in ignore_set:
        if pat.endswith('*') and name.startswith(pat[:-1]):
            return True
        if pat.startswith('*') and name.endswith(pat[1:]):
            return True
    return False


def parse_gitignore(gitignore_path):
    '''Parse .gitignore file and return list of basename patterns.'''
    patterns = []
    try:
        text = gitignore_path.read_text(encoding='utf-8', errors='replace')
    except (OSError, UnicodeDecodeError):
        return patterns
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('!'):
            continue
        # strip leading slash (anchored to repo root)
        if line.startswith('/'):
            line = line[1:]
        # only keep simple basename patterns (no path separators except trailing slash)
        clean = line.rstrip('/')
        if '/' not in clean:
            patterns.append(clean)
    return patterns


def merge_ignore_lists(target_dir, cli_arg):
    '''Merge CLI --ignore with .gitignore rules from target directory.'''
    ignores = set(p.strip() for p in cli_arg.split(',') if p.strip())
    gitignore_path = target_dir / '.gitignore'
    if gitignore_path.is_file():
        for p in parse_gitignore(gitignore_path):
            ignores.add(p)
    return ignores


def scan_dir(root, ignore_set):
    if not root.exists():
        return None
    result = {
        'type': 'directory', 'name': root.name, 'path': '.',
        'children': [], 'file_count': 0, 'dir_count': 0, 'total_size': 0,
    }
    try:
        entries = sorted(root.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
    except PermissionError:
        return result
    for entry in entries:
        if should_skip(entry.name, ignore_set):
            continue
        rel = str(entry.relative_to(root))
        if entry.is_dir():
            sub = scan_dir(entry, ignore_set)
            if sub and sub.get('children'):
                result['children'].append(sub)
                result['file_count'] += sub['file_count']
                result['dir_count'] += sub['dir_count'] + 1
                result['total_size'] += sub['total_size']
        else:
            try:
                sz = entry.stat().st_size
            except OSError:
                sz = 0
            node = {
                'type': 'file', 'name': entry.name, 'path': rel,
                'size': sz, 'ext': entry.suffix.lower(),
                'icon': get_icon(entry), 'language': get_language(entry),
                'size_fmt': fmt_size(sz),
            }
            result['children'].append(node)
            result['file_count'] += 1
            result['total_size'] += sz
    return result


def lang_counts(tree):
    counts = {}
    def walk(n):
        if n['type'] == 'file':
            l = n.get('language', '') or 'Other'
            counts[l] = counts.get(l, 0) + 1
        else:
            for c in n.get('children', []):
                walk(c)
    walk(tree)
    return dict(sorted(counts.items(), key=lambda x: -x[1]))


def gen_html(tree, src_path, title=None):
    if title is None:
        title = os.path.basename(src_path.rstrip('/\\')) or 'Project Structure'
    tree_json = json.dumps(tree, ensure_ascii=False, indent=1)
    lc = lang_counts(tree)
    lang_json = json.dumps(lc, ensure_ascii=False)
    now = datetime.now().strftime('%Y-%m-%d %H:%M')
    n_files = tree['file_count']
    n_dirs = tree['dir_count'] + 1
    total_sz = fmt_size(tree['total_size'])
    n_langs = len(lc)

    html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__ · Repo Mapper</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:#0d1117;color:#e6edf3;line-height:1.6}
.header{background:linear-gradient(135deg,#161b22,#0d1117);border-bottom:1px solid #30363d;padding:2rem 1.5rem}
.header h1{font-size:1.6rem;color:#f0f6fc}
.header .sub{color:#8b949e;font-size:.9rem;margin-top:.3rem}
.stats{display:flex;gap:1rem;padding:1rem 1.5rem;background:#161b22;border-bottom:1px solid #21262d;flex-wrap:wrap}
.stat-card{background:#0d1117;border:1px solid #30363d;border-radius:8px;padding:.8rem 1.2rem;min-width:120px}
.stat-card .num{font-size:1.5rem;font-weight:700;color:#58a6ff}
.stat-card .label{font-size:.75rem;color:#8b949e;text-transform:uppercase;letter-spacing:.5px}
.lang-bar{display:flex;flex-wrap:wrap;gap:.5rem;padding:.8rem 1.5rem;background:#161b22;border-bottom:1px solid #21262d}
.lang-tag{background:#21262d;border:1px solid #30363d;border-radius:20px;padding:.25rem .8rem;font-size:.8rem;color:#c9d1d9}
.lang-tag .ct{color:#58a6ff;font-weight:600;margin-left:.3rem}
.tree-wrap{padding:1rem 1.5rem 2rem;max-width:100%;overflow-x:auto}
.tree{font-family:'JetBrains Mono','Fira Code','Courier New',monospace;font-size:.85rem;line-height:1.8}
.tn{cursor:pointer;display:flex;align-items:center;gap:.4rem;padding:.1rem 0;border-radius:3px;transition:background .1s;white-space:nowrap}
.tn:hover{background:#1c2128}
.ic{width:1.4rem;text-align:center;flex-shrink:0}
.nm{color:#e6edf3}
.mt{color:#8b949e;font-size:.75rem;margin-left:.5rem}
.ex{color:#58a6ff80;font-size:.7rem;margin-left:.3rem}
.fd{color:#d2a8ff}
.tg{color:#484f58;cursor:pointer;user-select:none;width:1rem;flex-shrink:0;text-align:center}
.tg:hover{color:#8b949e}
.ch{margin-left:1.5rem;border-left:1px solid #21262d;padding-left:.5rem}
.ch.cd{display:none}
.sb{margin:0 1.5rem;padding:.5rem 0}
.sb input{width:100%;padding:.5rem .8rem;background:#0d1117;border:1px solid #30363d;border-radius:6px;color:#e6edf3;font-size:.9rem;outline:none}
.sb input:focus{border-color:#58a6ff}
.tn.mtch{background:#1c2128;border-left:2px solid #58a6ff}
.ft{text-align:center;padding:1.5rem;color:#484f58;font-size:.8rem;border-top:1px solid #21262d}
.ft a{color:#58a6ff;text-decoration:none}
@media(max-width:600px){.stats{flex-direction:column}.stat-card{min-width:auto}}
</style>
</head>
<body>
<div class="header">
<h1>__ICON__ __TITLE__</h1>
<div class="sub">Scanned __NOW__ · __SRCPATH__</div>
</div>
<div class="stats">
<div class="stat-card"><div class="num">__NFILES__</div><div class="label">Files</div></div>
<div class="stat-card"><div class="num">__NDIRS__</div><div class="label">Directories</div></div>
<div class="stat-card"><div class="num">__TSIZE__</div><div class="label">Total Size</div></div>
<div class="stat-card"><div class="num">__NLANGS__</div><div class="label">Languages</div></div>
</div>
<div class="lang-bar" id="langBar"></div>
<div class="sb"><input type="text" id="search" placeholder="Search files and folders..." oninput="fltr(this.value)"></div>
<div class="tree-wrap"><div class="tree" id="treeRoot"></div></div>
<div class="ft">Generated by <a href="https://github.com/gradence100/agent-town">Repo Mapper</a> &middot; Zero-dependency static HTML</div>
<script>
var TD = __TREEJSON__;
var LD = __LANGJSON__;
(function(){
var b=document.getElementById('langBar');
for(var k in LD){var t=document.createElement('span');t.className='lang-tag';t.innerHTML=k+' <span class="ct">'+LD[k]+'</span>';b.appendChild(t)}
})();
function rn(n,d){
d=d||0;
var c=document.createElement('div');
if(n.type==='directory'&&d>0){
var l=document.createElement('div');l.className='tn';
var tg=document.createElement('span');tg.className='tg';tg.textContent='\u25be';l.appendChild(tg);
var ic=document.createElement('span');ic.className='ic';ic.textContent=n.children&&n.children.length?'\U0001f4c2':'\U0001f4c1';l.appendChild(ic);
var nm=document.createElement('span');nm.className='nm fd';nm.textContent=n.name;l.appendChild(nm);
var mt=document.createElement('span');mt.className='mt';mt.textContent=(n.file_count||0)+' files';l.appendChild(mt);
c.appendChild(l);
if(n.children&&n.children.length){
var cc=document.createElement('div');cc.className='ch';
for(var i=0;i<n.children.length;i++)cc.appendChild(rn(n.children[i],d+1));
c.appendChild(cc);
tg.addEventListener('click',(function(tog,con){return function(){con.classList.toggle('cd');tog.textContent=con.classList.contains('cd')?'\u25b8':'\u25be'}})(tg,cc));
}
}else if(n.type==='directory'&&d===0){
if(n.children)for(var i=0;i<n.children.length;i++)c.appendChild(rn(n.children[i],d+1));
}else{
var l=document.createElement('div');l.className='tn';
var sp=document.createElement('span');sp.style.width='1.8rem';sp.style.flexShrink='0';l.appendChild(sp);
var ic=document.createElement('span');ic.className='ic';ic.textContent=n.icon||'\U0001f4c4';l.appendChild(ic);
var nm=document.createElement('span');nm.className='nm';nm.textContent=n.name;l.appendChild(nm);
if(n.ext){var ex=document.createElement('span');ex.className='ex';ex.textContent=n.ext;l.appendChild(ex)}
if(n.size_fmt){var mt=document.createElement('span');mt.className='mt';mt.textContent=n.size_fmt;l.appendChild(mt)}
c.appendChild(l);
}
return c;
}
function fltr(q){
q=q.toLowerCase().trim();
var al=document.querySelectorAll('.tn');
if(!q){al.forEach(function(e){e.classList.remove('mtch');e.style.display='flex';var p=e.closest('.ch');if(p)p.classList.remove('cd');var t=e.querySelector('.tg');if(t)t.textContent='\u25be'});return}
al.forEach(function(e){var nm=e.querySelector('.nm');var m=nm&&nm.textContent.toLowerCase().includes(q);e.classList.toggle('mtch',m);e.style.display=m?'flex':'none'});
document.querySelectorAll('.mtch').forEach(function(e){var p=e.parentElement;while(p){if(p.classList.contains('ch')){p.classList.remove('cd');var t=p.previousElementSibling&&p.previousElementSibling.querySelector('.tg');if(t)t.textContent='\u25be'}p=p.parentElement}});
}
document.getElementById('treeRoot').appendChild(rn(TD));
</script>
</body>
</html>'''

    html = html.replace('__TITLE__', title)
    html = html.replace('__NOW__', now)
    html = html.replace('__SRCPATH__', src_path)
    html = html.replace('__NFILES__', str(n_files))
    html = html.replace('__NDIRS__', str(n_dirs))
    html = html.replace('__TSIZE__', total_sz)
    html = html.replace('__NLANGS__', str(n_langs))
    html = html.replace('__TREEJSON__', tree_json)
    html = html.replace('__LANGJSON__', lang_json)
    html = html.replace('__ICON__', '\U0001f4c2')
    return html


def main():
    ap = argparse.ArgumentParser(description='Repo Mapper')
    ap.add_argument('path', help='Directory to scan')
    ap.add_argument('-o', '--output', help='Output file path (default: <name>-structure.html)')
    ap.add_argument('--title', help='Page title')
    ap.add_argument('--ignore', default='node_modules,.git,__pycache__,.venv,venv,dist,build,.egg-info,.DS_Store')
    ap.add_argument('--json', action='store_true', help='Output JSON instead of HTML (to stdout)')
    ap.add_argument('--no-gitignore', action='store_true', help='Skip auto-reading .gitignore from target')
    args = ap.parse_args()

    root = Path(args.path).resolve()
    if not root.exists():
        print(f'Path not found: {root}', file=sys.stderr)
        sys.exit(1)

    if args.no_gitignore:
        ignores = set(p.strip() for p in args.ignore.split(',') if p.strip())
    else:
        ignores = merge_ignore_lists(root, args.ignore)
    out = sys.stderr if args.json else sys.stdout
    print(f'Scanning: {root}', file=out)
    print(f'Ignoring ({len(ignores)} patterns)', file=out)

    tree = scan_dir(root, ignores)
    if not tree:
        print('Scan failed', file=sys.stderr)
        sys.exit(1)

    if args.json:
        json.dump(tree, sys.stdout, ensure_ascii=False, indent=1)
        sys.stdout.write('\n')
        return

    title = args.title or root.name
    html = gen_html(tree, str(root), title)

    out = Path(args.output) if args.output else root / f'{root.name}-structure.html'
    out.write_text(html, encoding='utf-8')

    out_f = sys.stderr if args.json else sys.stdout
    print(f'Done: {out}', file=out_f)
    print(f'Stats: {tree["file_count"]} files, {tree["dir_count"] + 1} dirs', file=out_f)


if __name__ == '__main__':
    main()
