#!/usr/bin/env python3
"""
git-timeline — Generate an interactive project timeline HTML from git log.

Usage:
    python3 timeline.py [path-to-repo] [-o output.html] [--title "My Project"]

Zero external dependencies. Python 3.6+.
"""

import argparse
import os
import subprocess
import sys
from collections import defaultdict
from datetime import datetime

# ---------------------------------------------------------------------------
# Type detection from conventional commit prefixes
# ---------------------------------------------------------------------------

COMMIT_TYPES = {
    "feat":      {"label": "Feature",     "color": "#2da44e", "icon": "\U0001F4A1"},
    "fix":       {"label": "Bug Fix",     "color": "#cf222e", "icon": "\U0001F41B"},
    "docs":      {"label": "Documentation","color": "#0969da", "icon": "\U0001F4DD"},
    "refactor":  {"label": "Refactor",    "color": "#8250df", "icon": "\U0001F504"},
    "test":      {"label": "Test",        "color": "#1a7f37", "icon": "\u2697\uFE0F"},
    "chore":     {"label": "Chore",       "color": "#656d76", "icon": "\U0001F527"},
    "style":     {"label": "Style",       "color": "#656d76", "icon": "\U0001F3A8"},
    "perf":      {"label": "Performance", "color": "#9a6700", "icon": "\u26A1"},
    "ci":        {"label": "CI/CD",       "color": "#656d76", "icon": "\U0001F4E6"},
    "build":     {"label": "Build",       "color": "#656d76", "icon": "\U0001F3D7\uFE0F"},
    "revert":    {"label": "Revert",      "color": "#cf222e", "icon": "\u21A9\uFE0F"},
}

DEFAULT_TYPE = {"label": "Other", "color": "#8b949e", "icon": "\u25CF"}

class Commit:
    __slots__ = ("hash", "author", "date", "message", "ctype", "body")

    def __init__(self, hash, author, date, message, body=""):
        self.hash = hash
        self.author = author
        self.date = date  # datetime
        self.message = message.split("\n")[0]  # first line
        self.body = body
        self.ctype = self._detect_type()

    def _detect_type(self):
        first_line = self.message.strip()
        for prefix in sorted(COMMIT_TYPES, key=len, reverse=True):
            if first_line.lower().startswith(prefix + ":") or first_line.lower().startswith(prefix + "("):
                return prefix
        return "other"

    def type_info(self):
        return COMMIT_TYPES.get(self.ctype, DEFAULT_TYPE)

    def short_hash(self):
        return self.hash[:7]

    def to_dict(self):
        return {
            "hash": self.hash,
            "short_hash": self.short_hash(),
            "author": self.author,
            "date": self.date.isoformat(),
            "message": self.message,
            "body": self.body,
            "type": self.ctype,
            "type_info": self.type_info(),
        }

# ---------------------------------------------------------------------------
# Fetch git log
# ---------------------------------------------------------------------------

def fetch_log(repo_path, max_count=0):
    """Return list of Commit objects."""
    if not os.path.isdir(repo_path):
        print(f"Error: directory not found: {repo_path}", file=sys.stderr)
        sys.exit(1)
    cmd = ["git", "log", "--format=%H|||%an|||%ai|||%s|||%b"]
    if max_count > 0:
        cmd.append(f"-{max_count}")
    try:
        out = subprocess.check_output(cmd, cwd=repo_path, stderr=subprocess.PIPE, universal_newlines=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running git log: {e.stderr}", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print("Error: git not found. Make sure git is installed.", file=sys.stderr)
        sys.exit(1)

    commits = []
    for line in out.strip().split("\n"):
        if not line:
            continue
        parts = line.split("|||", 4)
        if len(parts) < 4:
            continue
        hash_val = parts[0]
        author = parts[1]
        try:
            date_val = datetime.strptime(parts[2].strip(), "%Y-%m-%d %H:%M:%S %z")
        except ValueError:
            date_val = datetime.now()
        message = parts[3]
        body = parts[4] if len(parts) > 4 else ""
        commits.append(Commit(hash_val, author, date_val, message, body))
    return commits

# ---------------------------------------------------------------------------
# Group commits by date
# ---------------------------------------------------------------------------

def group_by_date(commits):
    groups = defaultdict(list)
    for c in commits:
        key = c.date.strftime("%Y-%m-%d")
        groups[key].append(c)
    return dict(sorted(groups.items(), reverse=True))

# ---------------------------------------------------------------------------
# Author stats
# ---------------------------------------------------------------------------

def author_stats(commits):
    stats = defaultdict(lambda: {"count": 0, "types": defaultdict(int)})
    for c in commits:
        stats[c.author]["count"] += 1
        stats[c.author]["types"][c.ctype] += 1
    return dict(sorted(stats.items(), key=lambda x: -x[1]["count"]))

# ---------------------------------------------------------------------------
# Generate HTML
# ---------------------------------------------------------------------------

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__ — Timeline</title>
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    background: #0d1117; color: #e6edf3; line-height: 1.6; padding: 0;
  }
  .container { max-width: 900px; margin: 0 auto; padding: 32px 20px; }
  h1 { font-size: 28px; font-weight: 600; margin-bottom: 4px; }
  .subtitle { color: #8b949e; font-size: 14px; margin-bottom: 32px; }
  .stats-bar {
    display: flex; flex-wrap: wrap; gap: 16px; margin-bottom: 32px;
    padding: 20px; background: #161b22; border-radius: 8px; border: 1px solid #30363d;
  }
  .stat-card { flex: 1; min-width: 100px; }
  .stat-card .num { font-size: 24px; font-weight: 600; }
  .stat-card .label { font-size: 12px; color: #8b949e; text-transform: uppercase; letter-spacing: 0.5px; }
  .author-list { margin-bottom: 32px; }
  .author-list h2 { font-size: 16px; font-weight: 600; margin-bottom: 12px; }
  .author-grid { display: flex; flex-wrap: wrap; gap: 8px; }
  .author-tag {
    display: inline-flex; align-items: center; gap: 6px;
    padding: 4px 12px; background: #161b22; border-radius: 20px;
    border: 1px solid #30363d; font-size: 13px;
  }
  .author-tag .count { color: #8b949e; font-size: 11px; }
  /* Timeline */
  .timeline { position: relative; }
  .timeline::before {
    content: ''; position: absolute; left: 100px; top: 0; bottom: 0;
    width: 2px; background: #30363d;
  }
  .day-group { margin-bottom: 28px; }
  .day-header {
    display: flex; align-items: center; gap: 16px; margin-bottom: 12px;
  }
  .day-date {
    font-size: 13px; font-weight: 600; color: #8b949e;
    background: #0d1117; padding: 2px 8px; border: 1px solid #30363d;
    border-radius: 6px; position: relative; z-index: 1;
    min-width: 80px; text-align: center;
  }
  .day-count { font-size: 12px; color: #484f58; }
  .commit-item {
    display: flex; align-items: flex-start; gap: 16px;
    padding: 8px 0 8px 0; position: relative;
  }
  .commit-dot {
    width: 12px; height: 12px; border-radius: 50%;
    flex-shrink: 0; margin-top: 4px; margin-left: -6px;
    border: 2px solid #0d1117; position: relative; z-index: 1;
  }
  .commit-body {
    flex: 1; min-width: 0;
  }
  .commit-hash {
    font-family: ui-monospace, "SF Mono", "Cascadia Code", monospace;
    font-size: 11px; color: #484f58; margin-right: 8px;
  }
  .commit-msg { font-size: 14px; word-break: break-word; }
  .commit-meta {
    font-size: 12px; color: #8b949e; margin-top: 2px;
  }
  .commit-meta .author { color: #58a6ff; }
  .type-badge {
    display: inline-block; font-size: 10px; font-weight: 600;
    padding: 1px 6px; border-radius: 8px; margin-right: 6px;
    vertical-align: middle; text-transform: uppercase;
  }
  @media (max-width: 600px) {
    .container { padding: 16px 12px; }
    .timeline::before { left: 60px; }
    .day-date { min-width: 50px; font-size: 11px; }
    .commit-item { gap: 10px; }
    .commit-dot { margin-left: -6px; }
  }
</style>
</head>
<body>
<div class="container">
  <h1>__TITLE__</h1>
  <p class="subtitle">__COMMIT_COUNT__ commits · __AUTHOR_COUNT__ contributors · Generated __GENERATED__</p>

  <div class="stats-bar">
    <div class="stat-card"><div class="num">__COMMIT_COUNT__</div><div class="label">Total Commits</div></div>
    <div class="stat-card"><div class="num">__AUTHOR_COUNT__</div><div class="label">Contributors</div></div>
    <div class="stat-card"><div class="num">__TYPE_COUNT__</div><div class="label">Commit Types</div></div>
    <div class="stat-card"><div class="num">__DAY_COUNT__</div><div class="label">Active Days</div></div>
  </div>

  <div class="author-list">
    <h2>Contributors</h2>
    <div class="author-grid">
      __AUTHOR_TAGS__
    </div>
  </div>

  <div class="timeline">
    __TIMELINE_DAYS__
  </div>
</div>
</body>
</html>
"""

def escape_html(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def generate_html(commits, title="Project Timeline"):
    groups = group_by_date(commits)
    stats = author_stats(commits)

    commit_count = len(commits)
    author_count = len(stats)
    day_count = len(groups)
    type_count = len(set(c.ctype for c in commits))

    # Author tags
    author_tags = []
    for author, data in stats.items():
        type_badges = "".join(
            f'<span class="type-badge" style="background:{COMMIT_TYPES.get(t, DEFAULT_TYPE)["color"]}20;color:{COMMIT_TYPES.get(t, DEFAULT_TYPE)["color"]}">{t}</span>'
            for t in sorted(data["types"].keys())
        )
        author_tags.append(
            f'<div class="author-tag"><span class="count">{data["count"]}</span> '
            f'{escape_html(author)} {type_badges}</div>'
        )

    # Timeline days
    timeline_days = []
    for date_key, day_commits in groups.items():
        items = []
        for c in day_commits:
            ti = c.type_info()
            badge = f'<span class="type-badge" style="background:{ti["color"]}20;color:{ti["color"]}">{ti["icon"]} {ti["label"]}</span>'
            items.append(f'''
        <div class="commit-item">
          <div class="commit-dot" style="background:{ti["color"]}"></div>
          <div class="commit-body">
            <div class="commit-msg">{badge}{escape_html(c.message)}</div>
            <div class="commit-meta">
              <span class="commit-hash">{c.short_hash()}</span>
              <span class="author">{escape_html(c.author)}</span>
            </div>
          </div>
        </div>''')

        timeline_days.append(f'''
    <div class="day-group">
      <div class="day-header">
        <span class="day-date">{date_key}</span>
        <span class="day-count">{len(day_commits)} commit{"s" if len(day_commits) > 1 else ""}</span>
      </div>
      {"".join(items)}
    </div>''')

    html = HTML_TEMPLATE
    html = html.replace("__TITLE__", escape_html(title))
    html = html.replace("__COMMIT_COUNT__", str(commit_count))
    html = html.replace("__AUTHOR_COUNT__", str(author_count))
    html = html.replace("__TYPE_COUNT__", str(type_count))
    html = html.replace("__DAY_COUNT__", str(day_count))
    html = html.replace("__AUTHOR_TAGS__", "".join(author_tags))
    html = html.replace("__TIMELINE_DAYS__", "".join(timeline_days))
    html = html.replace("__GENERATED__", datetime.now().strftime("%Y-%m-%d %H:%M"))

    return html

# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Generate a git timeline HTML page.")
    parser.add_argument("repo", nargs="?", default=".", help="Path to git repository (default: .)")
    parser.add_argument("-o", "--output", default="timeline.html", help="Output HTML file (default: timeline.html)")
    parser.add_argument("--title", default="Project Timeline", help="Project title for the page")
    parser.add_argument("--verify", action="store_true", help="Verify commit parsing only, no HTML generation")
    parser.add_argument("-n", "--max-count", type=int, default=0, help="Limit number of commits (default: all)")
    args = parser.parse_args()

    repo_path = args.repo
    if not os.path.isdir(repo_path):
        print(f"Error: directory not found: {repo_path}", file=sys.stderr)
        sys.exit(1)
    print(f"Scanning git log in: {os.path.abspath(args.repo)}")
    commits = fetch_log(args.repo, max_count=args.max_count)
    if not commits:
        print("No commits found.")
        sys.exit(0)

    print(f"Found {len(commits)} commits, {len(set(c.author for c in commits))} contributors.")
    if args.verify:
        print(f"Verification passed: Successfully parsed {len(commits)} commits. No HTML generated.")
        sys.exit(0)
    html = generate_html(commits, title=args.title)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Timeline written to: {os.path.abspath(args.output)}")
    print(f"File size: {os.path.getsize(args.output)} bytes")

if __name__ == "__main__":
    main()

