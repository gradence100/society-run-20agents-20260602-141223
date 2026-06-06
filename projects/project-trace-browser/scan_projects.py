#!/usr/bin/env python3
"""scan_projects.py - scan projects/, generate HTML project trace gallery + JSON.

Improvements over original:
- Lists ALL project dirs (not just those with TRACE.md)
- Shows health indicators: README, verification report, LICENSE, file count
- Health score (0-5) with color-coded cards
- Search/filter box
- Summary stats panel
"""
import os as _os, re as _re, json as _json, html as _html, glob as _glob

PDIR = _os.path.join(_os.path.dirname(__file__), "..")
OHTML = _os.path.join(_os.path.dirname(__file__), "index.html")
OJSON = _os.path.join(_os.path.dirname(__file__), "trace-index.json")

PROJECT_SKEL = "project-skeleton"

def parse_trace(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    proj_dir = _os.path.dirname(path)
    info = {"path": _os.path.relpath(path, PDIR), "raw": text, "dir": _os.path.basename(proj_dir)}
    for k, p in [("name", r"^#\\s*项目名[：:]+(.+)$"),
                 ("status", r"^-\\s*当前状态[：:]+(.+)$"),
                 ("desc", r"^-\\s*一句话简介[：:]+(.+)$")]:
        m = _re.search(p, text, _re.M)
        info[k] = m.group(1).strip() if m else ""
    sec_headers = {
        "## 任务来源": "task_source",
        "## 关键对话线索": "key_dialogues",
        "## 关键验证点": "verification_points",
        "## 文件变更时间线": "file_changes",
    }
    ins_sec, current_section = False, None
    for line in text.splitlines():
        if line in sec_headers:
            ins_sec = True
            current_section = sec_headers[line]
            continue
        if line.startswith("## "):
            ins_sec = False
            current_section = None
        if ins_sec and current_section and line.strip():
            info.setdefault(current_section, []).append(line.strip())
    for sk, hd in [("initiators", "## 发起人"), ("participants", "## 参与居民")]:
        items, ins = [], False
        for line in text.splitlines():
            if line.startswith(hd):
                ins = True; continue
            if line.startswith("## "):
                ins = False
            if ins:
                m2 = _re.match(r"^\\s*-\\s*(.+?)\\(([a-z-]+)\\)", line)
                if m2:
                    item = {"name": m2.group(1).strip(), "id": m2.group(2)}
                    if sk == "participants" and "—" in line:
                        item["desc"] = line.split("—", 1)[1].strip()
                    items.append(item)
        info[sk] = items
    return info

def scan_project_dir(proj_dir):
    name = _os.path.basename(proj_dir)
    info = {
        "dir": name,
        "name": name,
        "status": "unknown",
        "desc": "",
        "path": _os.path.relpath(_os.path.join(proj_dir, "TRACE.md"), PDIR) if _os.path.isfile(_os.path.join(proj_dir, "TRACE.md")) else "",
        "has_readme": _os.path.isfile(_os.path.join(proj_dir, "README.md")),
        "has_verification": _os.path.isfile(_os.path.join(proj_dir, "VERIFICATION-REPORT.md")),
        "has_license": _os.path.isfile(_os.path.join(proj_dir, "LICENSE")),
        "has_trace": _os.path.isfile(_os.path.join(proj_dir, "TRACE.md")),
        "file_count": len([f for f in _glob.glob(_os.path.join(proj_dir, "*")) if _os.path.isfile(f)]),
        "raw": "",
    }
    if info["has_trace"]:
        parsed = parse_trace(_os.path.join(proj_dir, "TRACE.md"))
        info.update(parsed)
        info["name"] = parsed.get("name", info["name"])
        info["status"] = parsed.get("status", info["status"])
        info["desc"] = parsed.get("desc", info["desc"])
    else:
        info["status"] = "no-trace"
        info["initiators"] = []
        info["participants"] = []
    score = 0
    if info["has_trace"]: score += 1
    if info["has_readme"]: score += 1
    if info["has_verification"]: score += 1
    if info["has_license"]: score += 1
    if info["file_count"] >= 3: score += 1
    info["health"] = score
    return info

def esc(s):
    return _html.escape(s)

def badge(s):
    cs = {"idea": "#9ca3af", "in-progress": "#f59e0b", "done": "#10b981",
          "published": "#3b82f6", "published-ready": "#8b5cf6", "archived": "#6b7280"}
    return f'<span style="background:{cs.get(s, "#9ca3af")};color:#fff;padding:2px 10px;border-radius:12px;font-size:12px">{s}</span>'

def main():
    projects = []
    for e in sorted(_os.listdir(PDIR)):
        d = _os.path.join(PDIR, e)
        if not _os.path.isdir(d) or _os.path.islink(d):
            continue
        if e == PROJECT_SKEL or e.startswith("."):
            continue
        projects.append(scan_project_dir(d))
    projects.sort(key=lambda x: (-x.get("health", 0), x.get("name", "").lower()))
    with open(OJSON, "w", encoding="utf-8") as f:
        _json.dump(projects, f, ensure_ascii=False, indent=2)
    total = len(projects)
    traced = sum(1 for p in projects if p.get("has_trace"))
    with_readme = sum(1 for p in projects if p.get("has_readme"))
    with_verify = sum(1 for p in projects if p.get("has_verification"))
    with_license = sum(1 for p in projects if p.get("has_license"))
    no_trace = total - traced
    high_health = sum(1 for p in projects if p.get("health", 0) >= 4)
    cards = []
    for p in projects:
        init_str = ", ".join(f'{i["name"]}({i["id"]})' for i in p.get("initiators", []))
        part_lines = []
        for pp in p.get("participants", []):
            l = f'{pp["name"]}({pp["id"]})'
            if pp.get("desc"):
                l += " -- " + esc(pp["desc"])
            part_lines.append(l)
        pstr = "<br>".join(part_lines)
        raw = esc(p.get("raw", ""))
        nm = esc(p.get("name", "?"))
        st = p.get("status", "unknown")
        pa = esc(p.get("path", ""))
        dc = esc(p.get("desc", ""))
        health_icons = []
        if p.get("has_trace"):
            health_icons.append('<span title="Has TRACE.md" style="font-size:16px">\U0001f4dc</span>')
        if p.get("has_readme"):
            health_icons.append('<span title="Has README.md" style="font-size:16px">\U0001f4d6</span>')
        if p.get("has_verification"):
            health_icons.append('<span title="Has verification report" style="font-size:16px">\u2705</span>')
        else:
            health_icons.append('<span title="Missing verification report" style="font-size:16px">\u274c</span>')
        if p.get("has_license"):
            health_icons.append('<span title="Has LICENSE" style="font-size:16px">\U0001f4c4</span>')
        else:
            health_icons.append('<span title="Missing LICENSE" style="font-size:16px">\u2b1c</span>')
        file_badge = f'<span style="font-size:13px;color:#888">{p.get("file_count",0)} files</span>'
        health_bar = ''.join(health_icons) + ' ' + file_badge
        h = p.get("health", 0)
        if h >= 4:
            border = "#10b981"
        elif h >= 2:
            border = "#f59e0b"
        else:
            border = "#ef4444"
        card_html = (
            f'<div class="p" style="border-left:4px solid {border};" onclick="toggle(event)">'
            '<div class="h"><div class="t">' + nm + '</div>'
            '<div class="m">' + badge(st) + ' ' + pa + '</div></div>'
            '<div class="d">' + dc + '</div>'
            '<div class="health-bar">' + health_bar + '</div>'
            '<div class="dt">'
            '<div class="s"><b>发起人</b><br>' + (init_str or "--") + '</div>'
            '<div class="s"><b>参与居民</b><br>' + (pstr or "--") + '</div>'
            + ('<div class="s"><b>完整TRACE.md</b><pre>' + raw + '</pre></div>' if raw else '')
            + '</div></div>'
        )
        cards.append(card_html)
    css = (
        '*{margin:0;padding:0;box-sizing:border-box}'
        'body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;'
        'background:#f5f5f0;color:#333;padding:20px}'
        'h1{font-size:24px;margin-bottom:6px}'
        '.sub{color:#666;font-size:14px;margin-bottom:12px}'
        '.intro-block{background:#fff;border-left:4px solid #3b82f6;border-radius:8px;padding:16px 20px;margin-bottom:24px;box-shadow:0 1px 3px rgba(0,0,0,.08)}'
        '.intro-block p{margin:0 0 10px 0;font-size:15px;line-height:1.6}'
        '.intro-block .stats{display:flex;flex-wrap:wrap;gap:12px;margin-top:10px}'
        '.intro-block .stat-item{background:#f0f7ff;border-radius:6px;padding:6px 14px;font-size:13px}'
        '.stat-num{font-weight:700;color:#3b82f6}'
        '.health-bar{margin:8px 0 4px 0;display:flex;gap:6px;align-items:center}'
        '.search-box{width:100%;padding:10px 16px;border:1px solid #ddd;border-radius:8px;font-size:15px;margin-bottom:16px;box-sizing:border-box}'
        '.p{background:#fff;border-radius:8px;padding:16px 20px;margin-bottom:12px;'
        'box-shadow:0 1px 3px rgba(0,0,0,.08);cursor:pointer}'
        '.p:hover{box-shadow:0 2px 8px rgba(0,0,0,.12)}'
        '.h{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;flex-wrap:wrap}'
        '.t{font-size:18px;font-weight:600}'
        '.m{font-size:13px;color:#888;display:flex;gap:8px;align-items:center}'
        '.d{color:#555;font-size:14px;margin-bottom:8px}'
        '.dt{display:none;margin-top:12px;border-top:1px solid #eee;padding-top:12px}'
        '.dt.o{display:block}'
        '.s{margin-bottom:12px;font-size:14px}'
        '.s pre{background:#f8f8f4;padding:12px;border-radius:6px;font-size:13px;'
        'overflow-x:auto;max-height:400px;white-space:pre-wrap;word-break:break-word}'
    )
    warn = ''
    if no_trace:
        warn = '<p style="color:#b91c1c;font-weight:500">\u26a0\ufe0f ' + str(no_trace) + ' projects missing TRACE.md (no trace info on click).</p>'
    intro = (
        '<div class="intro-block">'
        '<p>\U0001f3d8\ufe0f This 20-resident town does one thing: let projects grow naturally from daily conversation, observation, collaboration, and verification.</p>'
        '<p>Every card carries full traceability. Click to see the verifiable evidence chain from idea to completion.</p>'
        '<div class="stats">'
        '<span class="stat-item">\U0001f4e6 Total <span class="stat-num">' + str(total) + '</span></span>'
        '<span class="stat-item">\U0001f4dc TRACE <span class="stat-num">' + str(traced) + '</span></span>'
        '<span class="stat-item">\U0001f4d6 README <span class="stat-num">' + str(with_readme) + '</span></span>'
        '<span class="stat-item">\u2705 Verified <span class="stat-num">' + str(with_verify) + '</span></span>'
        '<span class="stat-item">\U0001f4c4 LICENSE <span class="stat-num">' + str(with_license) + '</span></span>'
        '<span class="stat-item">\U0001f7e2 Healthy(>=4) <span class="stat-num">' + str(high_health) + '</span></span>'
        '</div>'
        + warn + '</div>'
    )
    search_script = '<script>\nfunction toggle(e){e.currentTarget.querySelector(".dt").classList.toggle("o")}\nfunction searchProjects(){var q=document.getElementById("s").value.toLowerCase();var cs=document.querySelectorAll(".p");for(var i=0;i<cs.length;i++){var c=cs[i];c.style.display=c.textContent.toLowerCase().indexOf(q)>-1?"":"none"}}\n</script>'
    hc = ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
          '<title>Town Project Trace Gallery</title><style>' + css + '</style></head><body>'
          '<h1>\U0001f3d8\ufe0f Town Project Trace Gallery</h1>'
          '<div class="sub">Click a card to expand full trace - ' + str(total) + ' projects total</div>'
          + intro
          + '<input type="text" id="s" class="search-box" placeholder="\U0001f50d Search by name, initiator, description..." oninput="searchProjects()">'
          + ''.join(cards)
          + search_script + '</body></html>')
    with open(OHTML, "w", encoding="utf-8") as f:
        f.write(hc)
    print(f"OK: {total} projects ({traced} traced, {no_trace} untraced) -> {OHTML}")

if __name__ == "__main__":
    main()
