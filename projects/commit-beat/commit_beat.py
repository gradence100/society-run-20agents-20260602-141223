#!/usr/bin/env python3
"""commit-beat - Analyze git commit rhythm. Zero deps, Python 3.6+."""
import argparse, os, subprocess, sys
import html as _html
from collections import Counter
from datetime import datetime

WEEKDAYS = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
COMMIT_TYPES = ["feat","fix","docs","refactor","test","chore","perf","ci","build","style","revert"]


def parse_git_log(repo_path, max_count=None):
    """Run git log and return list of (sha, datetime, author, subject)."""
    if not os.path.isdir(repo_path):
        print("Error: not a directory: " + repo_path, file=sys.stderr)
        sys.exit(1)
    cmd = ["git", "-C", repo_path, "log", "--format=%H|%ai|%an|%s", "--no-color"]
    if max_count:
        cmd += ["-n", str(max_count)]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    except subprocess.CalledProcessError as e:
        print("Error: " + str(e.stderr), file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print("Error: git not found.", file=sys.stderr)
        sys.exit(1)
    commits = []
    for line in result.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split("|", 3)
        if len(parts) < 4:
            continue
        sha, date_str, author, subject = parts
        try:
            dt = datetime.fromisoformat(date_str)
        except ValueError:
            continue
        commits.append((sha, dt, author, subject))
    return commits


def detect_type(subject):
    """Detect conventional commit type from subject line."""
    for t in COMMIT_TYPES:
        if subject.startswith(t + ":") or subject.startswith(t + "("):
            return t
    return None


def analyze(commits):
    """Analyze commit list and return stats dict."""
    n = len(commits)
    if n == 0:
        return {"total": 0, "days_span": 0,
                "hours": {h: 0 for h in range(24)},
                "weekdays": {d: 0 for d in WEEKDAYS},
                "contributors": [], "types": [],
                "avg_per_week": 0,
                "months": {},                "busiest_hour": None, "busiest_day": None}
    hours = Counter()
    weekdays = Counter()
    weeks = Counter()
    contributors = Counter()
    types = Counter()
    months = Counter()
    dates = []
    for sha, dt, author, subject in commits:
        hours[dt.hour] += 1
        weekdays[dt.strftime("%a")] += 1
        weeks[dt.strftime("%Y-W%W")] += 1
        contributors[author] += 1
        dates.append(dt)
        months[dt.strftime("%Y-%m")] += 1
        t = detect_type(subject)
        if t:
            types[t] += 1
    dates.sort()
    first, last = dates[0], dates[-1]
    days_span = (last - first).days if n > 1 else 0
    week_list = sorted(weeks.keys())
    apw = round(sum(weeks.values()) / max(len(week_list), 1), 1)
    bh = hours.most_common(1)[0][0] if hours else None
    bd = weekdays.most_common(1)[0][0] if weekdays else None
    return {"total": n, "days_span": days_span,
            "hours": dict(sorted(hours.items())),
            "weekdays": {d: weekdays.get(d, 0) for d in WEEKDAYS},
            "contributors": sorted(contributors.items(), key=lambda x: -x[1]),
            "months": dict(sorted(months.items())),
            "types": sorted(types.items(), key=lambda x: -x[1]),
            "avg_per_week": apw,
            "busiest_hour": bh, "busiest_day": bd}


def describe_pulse(stats):
    """Generate a one-sentence natural-language description of commit rhythm."""
    if stats["total"] == 0:
        return "No commits found."
    bh = stats["busiest_hour"]
    if bh is None:
        pp = "unknown"
    elif 5 <= bh < 12:
        pp = "morning"
    elif 12 <= bh < 18:
        pp = "afternoon"
    elif 18 <= bh < 22:
        pp = "evening"
    else:
        pp = "night"
    bd = stats["busiest_day"] or "unknown"
    freq = ""
    if stats["days_span"] > 0:
        per = stats["total"] / stats["days_span"]
        if per < 0.5:
            freq = "sporadic"
        elif per < 2:
            freq = "steady"
        elif per < 5:
            freq = "active"
        else:
            freq = "intense"
    parts = [f"{stats['total']} commits by {len(stats['contributors'])} contributor"
             + ("s" if len(stats["contributors"]) != 1 else "")]
    if stats["days_span"] > 0:
        parts.append(f"over {stats['days_span']} days")
    parts.append(f"peak activity in the {pp}")
    parts.append(f"busiest day: {bd}")
    if freq:
        parts.append(f"rhythm: {freq}")
    return ", ".join(parts) + "."


def fmt_hour(h):
    """Format hour number to 12-hour string."""
    if h is None:
        return "--"
    if h == 0:
        return "12am"
    elif h < 12:
        return str(h) + "am"
    elif h == 12:
        return "12pm"
    else:
        return str(h - 12) + "pm"


def gen_html(stats, title, commits=None):
    """Generate HTML report from stats dict."""
    if stats["total"] == 0:
        return "<html><body><h1>No commits</h1></body></html>"

    max_hour = max(stats["hours"].values()) or 1
    hb = ""
    for i in range(24):
        c = stats["hours"].get(i, 0)
        pct = int(c / max_hour * 100)
        hb += "<div class=bc><div class=b style=height:{}%></div><span class=tl>{}</span></div>\n".format(pct, fmt_hour(i))

    max_wd = max(stats["weekdays"].values()) or 1
    wb = ""
    for d in WEEKDAYS:
        c = stats["weekdays"][d]
        pct = int(c / max_wd * 100)
        wb += "<div class=bc><div class=b style=height:{}%></div><span class=tl>{}</span></div>\n".format(pct, d)

    max_auth = stats["contributors"][0][1] if stats["contributors"] else 1
    cr = ""
    for a, c in stats["contributors"]:
        pct = int(c / max_auth * 100)
        cr += "<tr><td class=a>{}</td><td class=cnt>{}</td><td class=bw><div class=bar style=width:{}%></div></td></tr>\n".format(a, c, pct)

    badges = ""
    for t, c in stats["types"]:
        badges += "<span class=tb>{}: {}</span> ".format(t, c)

    bh = fmt_hour(stats["busiest_hour"])
    bd = stats["busiest_day"] or "--"

    css_lines = [
        "*{box-sizing:border-box;margin:0;padding:0}",
        "body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:#0d1117;color:#c9d1d9;padding:40px 20px}",
        ".w{max-width:900px;margin:0 auto}",
        "h1{font-size:2rem;margin-bottom:4px;color:#f0f6fc}",
        ".sub{color:#8b949e;margin-bottom:32px}",
        ".sg{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-bottom:32px}",
        ".sc{background:#161b22;border:1px solid #30363d;border-radius:8px;padding:16px;text-align:center}",
        ".sc .v{font-size:1.8rem;font-weight:600;color:#f0f6fc}",
        ".sc .l{font-size:.8rem;color:#8b949e;margin-top:4px}",
        ".sn{margin-bottom:32px}",
        ".sn h2{font-size:1.2rem;margin-bottom:12px;color:#f0f6fc;border-bottom:1px solid #21262d;padding-bottom:8px}",
        ".ch{display:flex;align-items:flex-end;gap:2px;height:140px;padding:8px 0}",
        ".bc{display:flex;flex-direction:column;align-items:center;flex:1;height:100%;justify-content:flex-end}",
        ".b{background:#58a6ff;width:100%;max-width:32px;border-radius:3px 3px 0 0;min-height:2px;position:relative}",
        ".bl{position:absolute;top:-20px;left:50%;transform:translateX(-50%);font-size:.7rem;color:#8b949e;white-space:nowrap}",
        ".tl{font-size:.65rem;color:#484f58;margin-top:4px}",
        "table{width:100%;border-collapse:collapse}",
        "th,td{text-align:left;padding:6px 12px;border-bottom:1px solid #21262d;font-size:.9rem}",
        "th{color:#8b949e;font-weight:500}",
        ".a{color:#c9d1d9}",
        ".cnt{color:#f0f6fc;font-weight:500;text-align:right}",
        ".bw{width:60%}",
        ".bar{background:#58a6ff;height:16px;border-radius:2px;max-width:100%}",
        ".tb{display:inline-block;background:#21262d;color:#c9d1d9;padding:2px 10px;border-radius:12px;font-size:.8rem;margin:2px 4px 2px 0}",
        ".ft{margin-top:40px;padding-top:16px;border-top:1px solid #21262d;color:#484f58;font-size:.8rem}",
    ]
    css = "\n".join(css_lines)

    html_parts = ["""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Commit Beat - TITLE</title>
<style>
CSS
</style>
</head>
<body><div class="w">
<h1>Commit Beat</h1>
<div class="sub">TITLE</div>
<div class="sg">
<div class="sc"><div class="v">TOT</div><div class="l">Total Commits</div></div>
<div class="sc"><div class="v">DAYS</div><div class="l">Days Span</div></div>
<div class="sc"><div class="v">APW</div><div class="l">Avg / Week</div></div>
<div class="sc"><div class="v">BH</div><div class="l">Busiest Hour</div></div>
<div class="sc"><div class="v">BD</div><div class="l">Busiest Day</div></div>
<div class="sc"><div class="v">CON</div><div class="l">Contributors</div></div>
</div>
<div class="sn"><h2>Hourly Rhythm</h2><div class="ch">HB</div></div>
<div class="sn"><h2>Day of Week</h2><div class="ch">WB</div></div>
<div class="sn"><h2>Contributors</h2><table><tr><th>Author</th><th>Commits</th><th></th></tr>CR</table></div>
<div class="sn"><h2>Commit Types</h2><p>BADGES</p></div>
<div class="ft">Generated by commit-beat</div>
</div></body></html>"""]
    html = html_parts[0]
    html = html.replace("TITLE", title)
    html = html.replace("CSS", css)
    html = html.replace("TOT", str(stats["total"]))
    html = html.replace("DAYS", str(stats["days_span"]))
    html = html.replace("APW", str(stats["avg_per_week"]))
    html = html.replace("BH", bh)
    html = html.replace("BD", bd)
    html = html.replace("CON", str(len(stats["contributors"])))
    html = html.replace("HB", hb)
    html = html.replace("WB", wb)
    html = html.replace("CR", cr)

    # --- Monthly activity (before BADGES replacement) ---
    months = stats.get("months", {})
    if months:
        ms = sorted(months.keys())
        if len(ms) > 12:
            ms = ms[-12:]
        mv = [months.get(m, 0) for m in ms]
        mm = max(mv) or 1
        mb = ""
        for i_idx in range(len(ms)):
            c = mv[i_idx]
            pct = int(c / mm * 100)
            mb += "<tr><td class=a style=width:50px>{}</td><td class=cnt>{}</td><td class=bw><div class=bar style=width:{}%></div></td></tr>\n".format(ms[i_idx][-2:], c, pct)
        html = html.replace(
            "<div class=\"sn\"><h2>Commit Types</h2><p>BADGES</p></div>",
            "<div class=\"sn\"><h2>Monthly Activity</h2><table><tr><th>Month</th><th>Commits</th><th></th></tr>" + mb + "</table></div>\n"
            + "<div class=\"sn\"><h2>Commit Types</h2><p>BADGES</p></div>"
        )

    html = html.replace("BADGES", badges)

    # --- Pulse description ---
    pulse_text = describe_pulse(stats)
    # Insert pulse card before stats grid (TITLE already replaced by now)
    html = html.replace(
        "<div class=\"sg\">",
        "<div class=\"pc\" style=\"background:#161b22;border:1px solid #30363d;border-radius:8px;padding:16px;margin-bottom:24px;color:#8b949e;font-size:.9rem\">" + _html.escape(pulse_text) + "</div>\n<div class=\"sg\">"
    )

    # --- Recent commits ---
    if commits:
        rc = ""
        recent = commits[-20:] if len(commits) > 20 else commits
        for sha, dt, author, subject in reversed(recent):
            rc += (
                "<div style=padding:6px 0;border-bottom:1px solid #21262d;font-size:.85rem>"
                "<code style=color:#484f58>{}</code> "
                "<span style=color:#58a6ff>{}</span> "
                "<span style=color:#8b949e>{}</span> - "
                "<span style=color:#c9d1d9>{}</span></div>\n"
            ).format(sha[:7], dt.strftime("%m-%d %H:%M"), _html.escape(author), _html.escape(subject[:80]))
        html = html.replace(
            "<div class=\"ft\">Generated by commit-beat</div>",
            "<div class=\"sn\"><h2>Recent Commits</h2>" + rc + "</div>\n<div class=\"ft\">Generated by commit-beat</div>"
        )

    html = html.replace("BADGES", badges)
    return html


def main():
    parser = argparse.ArgumentParser(description="Analyze git commit rhythm.")
    parser.add_argument("repo", nargs="?", default=".", help="Path to git repo")
    parser.add_argument("-n", "--max-count", type=int, help="Limit commits")
    parser.add_argument("-o", "--output", default="commit-beat.html", help="Output file")
    parser.add_argument("--title", default=None, help="Report title")
    args = parser.parse_args()
    if not os.path.isdir(args.repo):
        print("Error: not a directory: " + args.repo, file=sys.stderr)
        sys.exit(1)
    title = args.title or os.path.basename(os.path.abspath(args.repo))
    print("Scanning git log in: " + args.repo)
    commits = parse_git_log(args.repo, args.max_count)
    print("Found " + str(len(commits)) + " commits.")
    stats = analyze(commits)
    html = gen_html(stats, title, commits)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(html)
    print("Written: " + args.output + " (" + str(len(html)) + " bytes)")


if __name__ == "__main__":
    main()