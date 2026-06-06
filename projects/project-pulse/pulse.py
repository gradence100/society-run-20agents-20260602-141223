#!/usr/bin/env python3
"""project-pulse - analyze git commit rhythm and generate visual HTML report."""
import argparse, html, os, subprocess, sys
from collections import Counter
from datetime import datetime

def run_git_log(repo_path, max_count=500):
    cmd = ["git", "-C", repo_path, "log", f"--max-count={max_count}", "--format=%H|%ai|%an|%ae|%s"]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error: {e.stderr}", file=sys.stderr); sys.exit(1)
    except FileNotFoundError:
        print("Error: git not found", file=sys.stderr); sys.exit(1)
    commits = []
    for line in result.stdout.strip().split("\n"):
        if not line: continue
        parts = line.split("|", 4)
        if len(parts) < 5: continue
        sha, dt_str, author, email, msg = parts
        try:
            dt = datetime.fromisoformat(dt_str)
        except ValueError:
            continue
        commits.append({"sha": sha, "datetime": dt, "author": author,
                        "email": email, "message": msg, "hour": dt.hour,
                        "weekday": dt.weekday(),
                        "date": dt.date().isoformat(),
                        "month": dt.strftime("%Y-%m")})
    return commits

def compute_stats(commits):
    total = len(commits)
    if total == 0:
        return {"total": 0, "authors": {}, "hours": Counter(),
                "weekdays": Counter(), "months": Counter(),
                "dates": Counter(), "msg_lengths": [],
                "first_commit": None, "last_commit": None, "span_days": 0}
    authors = Counter(); hours = Counter(); weekdays = Counter()
    months = Counter(); dates = Counter(); msg_lengths = []
    for c in commits:
        authors[c["author"]] += 1; hours[c["hour"]] += 1
        weekdays[c["weekday"]] += 1; months[c["month"]] += 1
        dates[c["date"]] += 1; msg_lengths.append(len(c["message"]))
    ds = sorted(dates.keys())
    span = 0
    if len(ds) > 1:
        span = (datetime.fromisoformat(ds[-1]) -
                datetime.fromisoformat(ds[0])).days
    return {"total": total, "authors": authors, "hours": hours,
            "weekdays": weekdays, "months": months,
            "dates": dates, "msg_lengths": msg_lengths,
            "first_commit": ds[0] if ds else None,
            "last_commit": ds[-1] if ds else None, "span_days": span}

def describe_pulse(s):
    if s["total"] == 0: return "No commits found."
    ph = s["hours"].most_common(1)[0][0]
    if 5 <= ph < 12: pp = "morning"
    elif 12 <= ph < 18: pp = "afternoon"
    elif 18 <= ph < 22: pp = "evening"
    else: pp = "night"
    wdn = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
    pd = wdn[s["weekdays"].most_common(1)[0][0]]
    freq = ""
    if s["span_days"] > 0:
        per = s["total"] / s["span_days"]
        if per < 0.5: freq = "sporadic"
        elif per < 2: freq = "steady"
        elif per < 5: freq = "active"
        else: freq = "intense"
    p = [f"{s['total']} commits by {len(s['authors'])} contributor"
         + ("s" if len(s["authors"]) != 1 else "")]
    if s["span_days"] > 0:
        p.append(f"over {s['span_days']} days")
    p.append(f"peak activity in the {pp}")
    p.append(f"busiest day: {pd}")
    if freq: p.append(f"rhythm: {freq}")
    return ", ".join(p) + "."

def gen_html(s, commits, title):
    pd = describe_pulse(s)
    hd = [s["hours"].get(h,0) for h in range(24)]
    mh = max(hd) if max(hd)>0 else 1
    wdn = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
    wd = [s["weekdays"].get(d,0) for d in range(7)]
    mw = max(wd) if max(wd)>0 else 1
    ms = sorted(s["months"].keys())
    if len(ms) > 12: ms = ms[-12:]
    mv = [s["months"].get(m,0) for m in ms]
    mm = max(mv) if mv else 1
    ta = s["authors"].most_common(10)
    ma = ta[0][1] if ta else 1
    am = round(sum(s["msg_lengths"])/len(s["msg_lengths"])) if s["msg_lengths"] else 0
    h = []
    h.append("<!DOCTYPE html><html lang=en><head><meta charset=utf-8>"
             "<meta name=viewport content='width=device-width,initial-scale=1'>")
    h.append(f"<title>Project Pulse - {html.escape(title)}</title><style>")
    h.append("*{box-sizing:border-box;margin:0;padding:0}")
    h.append("body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:#0f172a;color:#e2e8f0;line-height:1.6;padding:2rem 1rem}")
    h.append(".w{max-width:800px;margin:0 auto}")
    h.append("h1{font-size:2rem;font-weight:700;background:linear-gradient(135deg,#60a5fa,#a78bfa);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:.3rem}")
    h.append(".s{color:#94a3b8;margin-bottom:2rem}")
    h.append(".pc{background:#1e293b;border:1px solid #334155;border-radius:10px;padding:1.2rem;margin-bottom:1.5rem;color:#cbd5e1;font-size:.95rem}")
    h.append(".sr{display:flex;gap:1rem;flex-wrap:wrap;margin-bottom:1.5rem}")
    h.append(".sb{flex:1;min-width:120px;background:#1e293b;border:1px solid #334155;border-radius:8px;padding:1rem;text-align:center}")
    h.append(".sb .n{font-size:2rem;font-weight:700;color:#60a5fa}")
    h.append(".sb .l{font-size:.75rem;color:#64748b;text-transform:uppercase;letter-spacing:.05em}")
    h.append("h2{font-size:1.1rem;font-weight:600;margin:1.5rem 0 .8rem;color:#f1f5f9}")
    h.append(".b{display:flex;align-items:center;margin-bottom:3px;font-size:.82rem}")
    h.append(".b .bl{width:50px;color:#94a3b8;text-align:right;padding-right:8px;flex-shrink:0}")
    h.append(".b .bf{height:16px;border-radius:4px;background:linear-gradient(90deg,#60a5fa,#818cf8);transition:width .3s;min-width:2px}")
    h.append(".b .bc{color:#64748b;margin-left:6px;font-size:.75rem}")
    h.append(".g{display:grid;grid-template-columns:repeat(12,1fr);gap:3px;margin-bottom:1rem}")
    h.append(".gc{text-align:center;font-size:.7rem;padding:6px 2px;border-radius:4px;color:#cbd5e1}")
    h.append(".gl{color:#64748b;font-size:.65rem;text-align:center}")
    h.append("footer{text-align:center;color:#475569;font-size:.8rem;margin-top:2rem;padding-top:1rem;border-top:1px solid #1e293b}")
    h.append("</style></head><body><div class=w>")
    h.append(f"<h1>{html.escape(title)}</h1>")
    h.append(f"<p class=s>Git commit rhythm &middot; {s['total']} commits</p>")
    h.append(f"<div class=pc>{html.escape(pd)}</div>")
    h.append(f"<div class=sr><div class=sb><div class=n>{s['total']}</div>"
             f"<div class=l>Commits</div></div>"
             f"<div class=sb><div class=n>{len(s['authors'])}</div>"
             f"<div class=l>Contributors</div></div>"
             f"<div class=sb><div class=n>{s['span_days']}</div>"
             f"<div class=l>Days</div></div>"
             f"<div class=sb><div class=n>{am}</div>"
             f"<div class=l>Avg Msg</div></div></div>")
    h.append("<h2>Commits by Hour</h2><div class=g>")
    for hr in range(24):
        c = s["hours"].get(hr,0); i = c/mh if mh>0 else 0
        r = int(15+80*i); g2 = int(25+70*(1-i)); b = int(55+100*(1-i))
        h.append(f"<div class=gc style=background:rgb({r},{g2},{b})>{c}</div>")
    h.append("</div><div class=g style=margin-top:0>")
    for hr in range(24): h.append(f"<div class=gl>{hr:02d}</div>")
    h.append("</div>")
    h.append("<h2>Commits by Day</h2>")
    for i in range(7):
        c = wd[i]; pct = c/mw*100 if mw>0 else 0
        h.append(f"<div class=b><span class=bl>{wdn[i]}</span>"
                 f"<div class=bf style=width:{pct}%></div>"
                 f"<span class=bc>{c}</span></div>")
    if mv:
        h.append("<h2>Monthly Activity</h2>")
        for i in range(len(ms)):
            c = mv[i]; pct = c/mm*100 if mm>0 else 0
            h.append(f"<div class=b><span class=bl>{ms[i][-2:]}</span>"
                     f"<div class=bf style=width:{pct}%></div>"
                     f"<span class=bc>{c}</span></div>")
    if ta:
        h.append("<h2>Top Contributors</h2>")
        for name, count in ta:
            pct = count/ma*100 if ma>0 else 0
            h.append(f"<div class=b><span class=bl style=width:120px>"
                     f"{html.escape(name[:20])}</span>"
                     f"<div class=bf style=width:{pct}%></div>"
                     f"<span class=bc>{count}</span></div>")
    h.append("<h2>Recent Commits</h2>"
             "<div style=font-size:.82rem;color:#94a3b8>")
    recent = commits[-20:] if len(commits)>20 else commits
    for c in reversed(recent):
        h.append(f"<div style=padding:4px 0;border-bottom:1px solid #1e293b>"
                 f"<code style=color:#64748b>{c['sha'][:7]}</code> "
                 f"<span style=color:#60a5fa>{c['datetime'].strftime('%m-%d %H:%M')}</span> "
                 f"<span style=color:#94a3b8>{html.escape(c['author'])}</span> "
                 f"- {html.escape(c['message'][:80])}</div>")
    h.append("</div>")
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    h.append(f"<footer>Generated {now} &middot; "
             f"<a href='https://github.com/gradence100/project-pulse' "
             f"style=color:#475569>gradence100/project-pulse</a></footer>")
    h.append("</div></body></html>")
    return "\n".join(h)

def main():
    ap = argparse.ArgumentParser(description="Git commit rhythm analyzer.")
    ap.add_argument("repo", nargs="?", default=".",
                    help="Path to git repo (default: .)")
    ap.add_argument("-o", "--output", default="pulse.html",
                    help="Output HTML file")
    ap.add_argument("-n", "--max-count", type=int, default=500,
                    help="Max commits to analyze")
    ap.add_argument("--title", default="Project Pulse",
                    help="Report title")
    args = ap.parse_args()
    rp = os.path.abspath(args.repo)
    if not os.path.isdir(rp):
        print(f"Error: {rp} not a directory", file=sys.stderr)
        sys.exit(1)
    print(f"Analyzing {rp}...")
    commits = run_git_log(rp, args.max_count)
    print(f"Found {len(commits)} commits")
    if not commits:
        print("No commits found", file=sys.stderr)
        sys.exit(1)
    html_content = gen_html(compute_stats(commits), commits, args.title)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Wrote {args.output}")

if __name__ == "__main__":
    main()
