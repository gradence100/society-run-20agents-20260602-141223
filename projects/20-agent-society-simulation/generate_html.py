#!/usr/bin/env python3
"""
Generate an HTML card page for the 20 residents of Agent Town.
Reads agents.json and renders a visual index.html.
Zero external dependencies.

Improvements over v1:
- Energy bar width clamped to 100%
- Shows status (working/error) with color badge
- Shows last_action and project affiliation
- Uses correct field name (work_memory, not work_skill)
- Search/filter by name or skill
- Summary stats bar
"""

import json
import os
import html as html_mod


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def load_agents():
    """Load agent data from JSON file, relative to script location."""
    candidates = [
        os.path.join(SCRIPT_DIR, "agents.json"),
        os.path.join(SCRIPT_DIR, "..", "town-hall-dashboard", "data", "agents.json"),
        os.path.join(SCRIPT_DIR, "..", "..", "data", "agents.json"),
    ]
    for p in candidates:
        if os.path.exists(p):
            with open(p, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data.get("agents", data) if isinstance(data, dict) else data
    return []


def build_html(agents):
    """Build complete HTML page from agent list."""

    def card(a):
        name = a.get("name", "?")
        aid = a.get("id", "?")
        energy = a.get("energy", 0)
        life = a.get("life_memory", "")
        work = a.get("work_memory", "")
        status = a.get("status", "unknown")
        last_action = a.get("last_action", "")
        project = a.get("project", "")
        bar_pct = min(max(energy, 0), 100)
        if energy > 80:
            bar_color = "#4caf50"
        elif energy > 50:
            bar_color = "#8bc34a"
        elif energy > 20:
            bar_color = "#ff9800"
        else:
            bar_color = "#f44336"
        status_color = {"working": "#4caf50", "error": "#f44336", "idle": "#ff9800", "unknown": "#9e9e9e"}
        sc = status_color.get(status, "#9e9e9e")
        status_label = {"working": "工作中", "error": "暂停", "idle": "空闲", "unknown": "未知"}
        sl = status_label.get(status, status)
        extra = ""
        if last_action:
            extra += f'<div class="info-line"><span class="info-tag">最近</span> {last_action}</div>'
        if project:
            extra += f'<div class="info-line"><span class="info-tag">项目</span> {project}</div>'
        return f'''
        <div class="card">
            <div class="card-header">
                <div>
                    <span class="name">{name}</span>
                    <span class="badge-id">{aid}</span>
                </div>
                <span class="status-badge" style="background:{sc}">{sl}</span>
            </div>
            <div class="energy-bar">
                <div class="energy-fill" style="width:{bar_pct}%;background:{bar_color}"></div>
                <span class="energy-label">{energy}</span>
            </div>
            {extra}
            <div class="memory">
                <strong>生活记忆</strong>
                <p>{life}</p>
            </div>
            <div class="skill">
                <strong>专长</strong>
                <p>{work}</p>
            </div>
        </div>'''

    cards = "\n".join(card(a) for a in agents)
    total = len(agents)
    working = sum(1 for a in agents if a.get("status") == "working")
    error_count = sum(1 for a in agents if a.get("status") == "error")
    total_energy = sum(a.get("energy", 0) for a in agents)

    # Build resident data array for JS spotlight
    spotlight_items = []
    for a in agents:
        spotlight_items.append({
            "name": a.get("name", "?"),
            "id": a.get("id", "?"),
            "energy": a.get("energy", 0),
            "status": a.get("status", "unknown"),
            "life_memory": a.get("life_memory", ""),
            "work_memory": a.get("work_memory", ""),
            "last_action": a.get("last_action", ""),
            "project": a.get("project", ""),
        })
    spotlight_json = html_mod.escape(json.dumps(spotlight_items, ensure_ascii=False))
    status_label_map = {"working": "工作中", "error": "暂停", "idle": "空闲", "unknown": "未知"}
    status_map_json = html_mod.escape(json.dumps(status_label_map, ensure_ascii=False))
    color_map = {"working": "#4caf50", "error": "#f44336", "idle": "#ff9800", "unknown": "#9e9e9e"}
    color_map_json = html_mod.escape(json.dumps(color_map, ensure_ascii=False))

    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>二十居民记 · 20-Agent Town</title>
<meta name="description" content="二十位 AI 居民在虚拟小镇里生活、协作。每人带着独特的记忆和技能。">
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;
       background:#f5f0eb; color:#2d2a24; padding:2rem 1rem; }}
h1 {{ text-align:center; font-size:1.8rem; font-weight:600;
     color:#4a3728; margin-bottom:0.25rem; }}
.subtitle {{ text-align:center; color:#7a6a5a; margin-bottom:0.5rem; font-size:0.95rem; }}
.stats {{ text-align:center; color:#8a7a6a; font-size:0.85rem; margin-bottom:2rem; }}
.stats span {{ margin:0 0.5rem; }}
.stats .ok {{ color:#4caf50; }}
.stats .err {{ color:#f44336; }}
/* Spotlight */
.spotlight {{ max-width:600px; margin:0 auto 2rem auto; padding:1.5rem;
              background:linear-gradient(135deg,#fff8f0,#f5ede4);
              border-radius:16px; box-shadow:0 4px 20px rgba(0,0,0,0.08);
              text-align:center; }}
.spotlight h2 {{ font-size:1rem; color:#8a7a6a; margin-bottom:0.8rem;
                 font-weight:500; letter-spacing:1px; }}
.spotlight .s-name {{ font-size:1.4rem; font-weight:700; color:#3a2a1a; }}
.spotlight .s-id {{ font-size:0.8rem; color:#9a8a7a; margin-left:0.5rem; }}
.spotlight .s-energy {{ display:inline-block; margin:0.5rem 0;
                        padding:0.25rem 0.8rem; border-radius:999px;
                        font-size:0.85rem; font-weight:600; }}
.spotlight .s-badge {{ display:inline-block; padding:0.2rem 0.6rem;
                       border-radius:999px; color:#fff; font-size:0.75rem;
                       margin-left:0.5rem; }}
.spotlight .s-memory {{ font-size:0.9rem; line-height:1.6; color:#4a3a2a;
                        margin:0.5rem 0; padding:0 0.5rem; }}
.spotlight .s-skill {{ font-size:0.85rem; line-height:1.5; color:#5a4a3a;
                       background:#f0e8e0; padding:0.6rem 1rem;
                       border-radius:8px; margin:0.6rem 0; }}
.spotlight .s-action {{ font-size:0.8rem; color:#7a6a5a; margin:0.3rem 0; }}
.spotlight button {{ margin-top:0.8rem; padding:0.5rem 1.5rem;
                     border:1px solid #d0c8c0; border-radius:8px;
                     background:#fff; color:#4a3728; cursor:pointer;
                     font-size:0.85rem; transition:all 0.2s; }}
.spotlight button:hover {{ background:#4a3728; color:#fff; border-color:#4a3728; }}

#search-box {{ display:block; margin:0 auto 1.5rem auto; max-width:400px; width:100%;
              padding:0.6rem 1rem; border:1px solid #d0c8c0; border-radius:8px;
              font-size:0.95rem; background:#fff; color:#2d2a24;
              outline:none; transition:border-color 0.2s; }}
#search-box:focus {{ border-color:#8a7a6a; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(300px,1fr));
         gap:1.2rem; max-width:1200px; margin:0 auto; }}
.card {{ background:#fff; border-radius:12px; padding:1.2rem;
         box-shadow:0 2px 8px rgba(0,0,0,0.06); transition:opacity 0.2s; }}
.card-header {{ display:flex; justify-content:space-between; align-items:center;
               margin-bottom:0.8rem; }}
.card-header > div {{ display:flex; align-items:center; gap:0.5rem; }}
.name {{ font-size:1.15rem; font-weight:600; color:#3a2a1a; }}
.badge-id {{ background:#e8e0d8; color:#5a4a3a; font-size:0.7rem;
             padding:0.15rem 0.5rem; border-radius:999px; }}
.status-badge {{ font-size:0.7rem; padding:0.15rem 0.5rem; border-radius:999px;
                 color:#fff; font-weight:500; white-space:nowrap; }}
.energy-bar {{ background:#eee8e0; height:20px; border-radius:10px;
              overflow:hidden; position:relative; margin-bottom:0.8rem; }}
.energy-fill {{ height:100%; border-radius:10px; transition:width 0.3s; }}
.energy-label {{ position:absolute; right:8px; top:50%; transform:translateY(-50%);
                 font-size:0.75rem; color:#2d2a24; font-weight:600; }}
.info-line {{ font-size:0.8rem; color:#5a4a3a; margin-bottom:0.4rem; line-height:1.4; }}
.info-tag {{ color:#8a7a6a; font-size:0.65rem; font-weight:600;
             margin-right:0.3rem; text-transform:uppercase; letter-spacing:0.3px; }}
.memory, .skill {{ font-size:0.85rem; line-height:1.5; color:#4a3a2a; margin-bottom:0.6rem; }}
.memory strong, .skill strong {{ display:block; font-size:0.7rem; color:#8a7a6a;
                                 text-transform:uppercase; letter-spacing:0.5px; }}
.memory p, .skill p {{ margin-top:0.2rem; }}
.footer {{ text-align:center; color:#9a8a7a; font-size:0.8rem; margin-top:2rem; }}
.hidden {{ display:none !important; }}
</style>
</head>
<body>
<h1>🏘️ 二十居民记</h1>
<p class="subtitle">{total} 位 AI 居民在虚拟小镇里生活、协作</p>
<p class="stats">
  <span class="ok">● {working} 工作中</span>
  {f'<span class="err">● {error_count} 暂停</span>' if error_count else ''}
  <span>⚡ {total_energy} 总能量</span>
</p>
<div class="spotlight" id="spotlight">
  <h2>✨ 今日居民</h2>
  <div id="s-content"><p style="color:#9a8a7a;">加载中…</p></div>
  <button onclick="showRandomResident()">换一位看看</button>
</div>
<input id="search-box" type="text" placeholder="搜索居民姓名、技能或记忆…" autocomplete="off">
<div class="grid">
{cards}
</div>
<div class="footer">MIT &copy; 2026 gradence100 — 双击即可浏览 | 数据来自 agents.json</div>
<script>

const residents = {spotlight_json};
const statusLabels = {status_map_json};
const statusColors = {color_map_json};
function showRandomResident() {{
    const r = residents[Math.floor(Math.random() * residents.length)];
    let barColor = "#4caf50";
    if (r.energy <= 80) barColor = "#8bc34a";
    if (r.energy <= 50) barColor = "#ff9800";
    if (r.energy <= 20) barColor = "#f44336";
    const sl = statusLabels[r.status] || r.status;
    const sc = statusColors[r.status] || "#9e9e9e";
    let actionHtml = "";
    if (r.last_action) actionHtml += `<div class="s-action">📋 ${{r.last_action}}</div>`;
    if (r.project) actionHtml += `<div class="s-action">📁 项目: ${{r.project}}</div>`;
    document.getElementById("s-content").innerHTML = `
        <div class="s-name">${{r.name}}<span class="s-id">${{r.id}}</span></div>
        <div><span class="s-energy" style="background:${{barColor}}20;color:${{barColor}}">⚡${{r.energy}}</span><span class="s-badge" style="background:${{sc}}">${{sl}}</span></div>
        <div class="s-memory">💭 ${{r.life_memory}}</div>
        <div class="s-skill">🔧 ${{r.work_memory}}</div>
        ${{actionHtml}}
    `;
}}
window.addEventListener("DOMContentLoaded", showRandomResident);
const searchBox = document.getElementById("search-box");
const cards = document.querySelectorAll(".card");
searchBox.addEventListener("input", function() {{
    const q = this.value.toLowerCase().trim();
    cards.forEach(c => {{
        const txt = c.textContent.toLowerCase();
        c.classList.toggle("hidden", q !== "" && !txt.includes(q));
    }});
}});
</script>
</body>
</html>'''


if __name__ == "__main__":
    agents = load_agents()
    if not agents:
        print("Error: No agent data found. Make sure agents.json exists.")
        exit(1)
    html = build_html(agents)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Done: index.html generated ({len(agents)} residents, {len(html.encode())} bytes)")
