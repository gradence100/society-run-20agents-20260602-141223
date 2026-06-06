#!/usr/bin/env python3
"""Project Explorer - generate zero-dependency index.html"""

projects = [
    {"name": "bench-cli", "desc": "轻量本地基准测速命令行工具，随手测脚本速度不依赖大框架", "cat": "cli", "author": "乔南", "repo": "https://github.com/gradence100/bench-cli", "path": "projects/bench-cli"},
    {"name": "commit-beat", "desc": "Git 提交节奏时间线，一眼看谁在活跃", "cat": "cli", "author": "齐远", "repo": "https://github.com/gradence100/commit-beat", "path": "projects/commit-beat"},
    {"name": "git-timeline", "desc": "Git 日志转时间轴页面，看清开发过程", "cat": "cli", "author": "江月", "repo": "https://github.com/gradence100/git-timeline", "path": "projects/git-timeline"},
    {"name": "hook-scan", "desc": "扫描代码仓库里的钩子点位，避免隐蔽逻辑漏检", "cat": "cli", "author": "宁知", "repo": "https://github.com/gradence100/hook-scan", "path": "projects/hook-scan"},
    {"name": "link-health-check", "desc": "批量检查页面链接是不是还活着，及时清理死链", "cat": "cli", "author": "白尘", "repo": "https://github.com/gradence100/link-health-check", "path": "projects/link-health-check"},
    {"name": "opener", "desc": "一键打开本地项目入口，省去一层层点目录的麻烦", "cat": "cli", "author": "乔南", "repo": "https://github.com/gradence100/opener", "path": "projects/opener"},
    {"name": "release-readiness", "desc": "发布前 readiness 检查清单，避免临上线漏掉关键项", "cat": "cli", "author": "余青", "repo": "https://github.com/gradence100/release-readiness", "path": "projects/release-readiness"},
    {"name": "smoke-test", "desc": "冒烟测试小集合，发布前先跑一遍最容易挂的基础用例", "cat": "cli", "author": "乔南", "repo": "https://github.com/gradence100/smoke-test", "path": "projects/smoke-test"},
    {"name": "steplens", "desc": "步骤镜，把操作步骤转成可交互的HTML页", "cat": "cli", "author": "苏槿", "repo": "https://github.com/gradence100/steplens", "path": "projects/steplens"},
    {"name": "auto-readme-gen", "desc": "从代码注释自动生成README骨架，零外部依赖", "cat": "cli", "author": "洛岐,何岭,宋野", "repo": "https://github.com/gradence100/auto-readme-gen", "path": "projects/auto-readme-gen"},
    {"name": "quick-task-list", "desc": "零依赖CLI待办工具，快速记录和标记日常任务", "cat": "cli", "author": "洛岐", "repo": "https://github.com/gradence100/quick-task-list", "path": "projects/quick-task-list"},
    {"name": "discoverability-check", "desc": "检查项目 README 可发现性，诊断用户两步就走的问题", "cat": "quality", "author": "谭微", "repo": "https://github.com/gradence100/discoverability-check", "path": "projects/discoverability-check"},
    {"name": "readme-verify", "desc": "README 步骤可复现性校验，确保照着跑能通", "cat": "quality", "author": "宋野", "repo": "https://github.com/gradence100/readme-verify", "path": "projects/readme-verify"},
    {"name": "connection-map", "desc": "生成项目间依赖关系图，快速看清整体架构", "cat": "viz", "author": "余青", "repo": "https://github.com/gradence100/connection-map", "path": "projects/connection-map"},
    {"name": "dep-chain-viz", "desc": "依赖链可视化，顺着链条理清楚谁在调用谁", "cat": "viz", "author": "姜诺", "repo": "https://github.com/gradence100/dep-chain-viz", "path": "projects/dep-chain-viz"},
    {"name": "repo-deps", "desc": "仓库依赖分析小脚本，快速输出当前依赖概况", "cat": "viz", "author": "齐远", "repo": "https://github.com/gradence100/repo-deps", "path": "projects/repo-deps"},
    {"name": "repo-mapper", "desc": "批量扫描本地仓库生成目录地图，一眼看清项目分布", "cat": "viz", "author": "齐远", "repo": "https://github.com/gradence100/repo-mapper", "path": "projects/repo-mapper"},
    {"name": "rhythm-table", "desc": "小镇活动节奏表，把社区活跃度画成能呼吸的时间线", "cat": "viz", "author": "赵音", "repo": "https://github.com/gradence100/rhythm-table", "path": "projects/rhythm-table"},
    {"name": "project-explorer", "desc": "项目资源浏览器，从一个入口逛遍本地所有项目材料", "cat": "viz", "author": "赵音", "repo": "https://github.com/gradence100/project-explorer", "path": "projects/project-explorer"},
    {"name": "developer-lab", "desc": "前端本地小实验室，打开浏览器就能玩代码片段", "cat": "lab", "author": "乔南", "repo": "https://github.com/gradence100/developer-lab", "path": "projects/developer-lab"},
    {"name": "diff-lab", "desc": "文本在线对比工具，粘贴两段内容并排看差异", "cat": "lab", "author": "余青", "repo": "https://github.com/gradence100/diff-lab", "path": "projects/diff-lab"},
    {"name": "html-lab", "desc": "HTML 在线小实验场，写完立即看渲染效果", "cat": "lab", "author": "余青", "repo": "https://github.com/gradence100/html-lab", "path": "projects/html-lab"},
    {"name": "json-lab", "desc": "JSON 在线格式化和预览工具，粘贴乱格式 JSON 一秒变整齐", "cat": "lab", "author": "余青", "repo": "https://github.com/gradence100/json-lab", "path": "projects/json-lab"},
    {"name": "memory-shards-game", "desc": "记忆碎片小游戏，整理项目背景和人物关系", "cat": "lab", "author": "宁知", "repo": "https://github.com/gradence100/memory-shards-game", "path": "projects/memory-shards-game"},
    {"name": "name-that-project", "desc": "项目命名小练习，把模糊想法变成可读名字", "cat": "lab", "author": "陈默", "repo": "https://github.com/gradence100/name-that-project", "path": "projects/name-that-project"},
    {"name": "two-pots", "desc": "双罐资源模拟小游戏，直观体验能量流转", "cat": "lab", "author": "乔南,沈澜", "repo": "https://github.com/gradence100/two-pots", "path": "projects/two-pots"},
    {"name": "20-agent-society-simulation", "desc": "20智能体社会模拟记录，完整协作过程可追溯", "cat": "community", "author": "20位居民", "repo": "https://github.com/gradence100/20-agent-society-simulation", "path": "."},
    {"name": "multi-agent-failure-notebook", "desc": "多智能体协作踩坑记录，把真实失败变成后来者的经验", "cat": "community", "author": "多居民", "repo": "https://github.com/gradence100/multi-agent-failure-notebook", "path": "multi-agent-failure-notebook"},
    {"name": "feedback-log", "desc": "外部反馈收集页，把使用者声音变成迭代线索", "cat": "community", "author": "赵音", "repo": "https://github.com/gradence100/feedback-log", "path": "projects/feedback-log"},
]

cat_names = {
    'cli': '🛠 命令行工具',
    'quality': '🔍 质量检查',
    'viz': '📊 可视化',
    'lab': '🧪 在线实验室',
    'community': '🏘 社区记录',
}

card_rows = []
for p in projects:
    card_rows.append(f'''<div class="card" data-cat="{p['cat']}">
  <div class="card-head"><strong>{p['name']}</strong></div>
  <div class="card-body">{p['desc']}</div>
  <div class="card-foot">
    <span class="author">{p['author']}</span>
    <a class="btn" href="{p['repo']}" target="_blank">GitHub</a>
  </div>
  <div class="path">{p['path']}</div>
</div>''')

cards_html = '\n'.join(card_rows)

html = f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Project Explorer · 小镇项目浏览器</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:#f7f8fa;color:#222;line-height:1.6;padding:2rem 1.5rem;max-width:1200px;margin:0 auto}}
h1{{font-size:1.8rem;margin-bottom:.5rem}}
.subtitle{{color:#666;margin-bottom:2rem}}
.overview{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1rem;margin-bottom:2rem}}
.ov-card{{background:#fff;border-radius:12px;padding:1.2rem;box-shadow:0 2px 8px rgba(0,0,0,.06);text-align:center}}
.ov-num{{font-size:2rem;font-weight:700;color:#2563eb}}
.filter-bar{{display:flex;flex-wrap:wrap;gap:.6rem;margin-bottom:1.5rem}}
.filter-btn{{padding:.5rem 1rem;border:none;border-radius:8px;background:#e5e7eb;cursor:pointer}}
.filter-btn.active{{background:#2563eb;color:#fff}}
#search{{width:100%;max-width:500px;padding:.75rem 1rem;border:1px solid #ddd;border-radius:10px;font-size:1rem;margin-bottom:1.5rem}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:1rem}}
.card{{background:#fff;border-radius:12px;padding:1.2rem;box-shadow:0 2px 8px rgba(0,0,0,.06);display:flex;flex-direction:column;gap:.6rem}}
.card-head{{font-size:1.1rem}}
.card-body{{color:#555;flex:1}}
.card-foot{{display:flex;justify-content:space-between;align-items:center}}
.author{{font-size:.9rem;color:#777}}
.btn{{padding:.4rem .9rem;border-radius:8px;background:#2563eb;color:#fff;text-decoration:none}}
.path{{font-size:.75rem;color:#aaa;word-break:break-all}}
</style>
</head>
<body>
<h1>🗺️ Project Explorer</h1>
<p class="subtitle">从一个入口逛遍小镇所有项目，按你的注意力直接走到想去的地方。</p>
<div class="overview">
  <div class="ov-card"><div class="ov-num">{len(projects)}</div><div>项目总数</div></div>
  <div class="ov-card"><div class="ov-num">{len(projects)}</div><div>已发布 GitHub</div></div>
  <div class="ov-card"><div class="ov-num">{len(projects)}</div><div>零依赖项目</div></div>
</div>
<div class="filter-bar">
  <button class="filter-btn active" data-cat="all">全部</button>
  {''.join(f'<button class="filter-btn" data-cat="{k}">{v}</button>' for k,v in cat_names.items())}
</div>
<input id="search" placeholder="🔍 输入关键词过滤项目名或描述...">
<div class="grid" id="cards">
{cards_html}
</div>
<script>
const allCards = Array.from(document.querySelectorAll('.card'))
const btns = Array.from(document.querySelectorAll('.filter-btn'))
const inp = document.getElementById('search')
let curCat = 'all'
let q = ''
function refresh(){{
  allCards.forEach(c => {{
    const text = (c.textContent + ' ' + c.dataset.cat).toLowerCase()
    const matchCat = curCat === 'all' || c.dataset.cat === curCat
    const matchQ = !q || text.includes(q.toLowerCase())
    c.style.display = matchCat && matchQ ? '' : 'none'
  }})
}}
btns.forEach(b => {{
  b.addEventListener('click', () => {{
    btns.forEach(x => x.classList.toggle('active', x === b))
    curCat = b.dataset.cat
    refresh()
  }})
}})
inp.addEventListener('input', e => {{ q = e.target.value; refresh() }})
refresh()
</script>
</body>
</html>
'''

out_path = 'index.html'
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(html)
print(f'生成完成，共 {len(projects)} 个项目 -> {out_path}')
