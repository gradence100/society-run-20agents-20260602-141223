# 🟠 Commit Beat — 看你的 Git 仓库心跳

**每个 Git 仓库都有自己的心跳：什么时候提交最密集？周几最活跃？谁贡献最多？**

Commit Beat 读取你的 git log，生成一页自包含的 HTML 报告，把你的仓库节奏画成能看懂的图表——时段分布、星期分布、贡献者排名、月度趋势，一目了然。零依赖，一行命令就跑。

```bash
python3 commit_beat.py
open commit-beat.html
```

## Quick Start

```bash
# Generate heartbeat report for the current repo
python3 commit_beat.py
open commit-beat.html  # or xdg-open commit-beat.html on Linux

# Custom output file and title
python3 commit_beat.py /path/to/repo -o rhythm.html --title "My Project"

# Limit to last 50 commits
python3 commit_beat.py . -n 50
```

## Features

## Comparison

Other git analysis tools like `git shortlog` or `git stats` give raw numbers. Commit Beat gives you a visual rhythm:

- **Hourly & daily patterns** — not just counts, but when work happens
- **Pulse summary** — one-sentence description of the project rhythm
- **Self-contained HTML** — share the report, no extra tools needed
- **Monthly trend** — see how activity changes over time

If you just need raw commit counts, `git shortlog -sn` is faster. If you want to understand *when* and *how* a team works, Commit Beat gives you the full picture in a browsable page.

- 📝 **Pulse Summary** — one-sentence natural-language description of your project rhythm (e.g. "47 commits by 3 contributors over 30 days, peak activity in the evening, busiest day: Wed, rhythm: steady")
- 🕐 **Hourly Rhythm** — 24-hour bar chart showing when commits happen
- 📅 **Day of Week** — see which days are most productive
- 👥 **Contributors** — ranked by commit count, with visual bars
- 🏷️ **Commit Types** — detects conventional commit types (feat, fix, docs, etc.)
- 📊 **Stats Dashboard** — total commits, days span, avg/week, busiest hour/day
- 📈 **Monthly Trend** — 12-month bar chart showing commit volume over time
- 📋 **Recent Commits** — last 20 commits with SHA, timestamp, author, and subject
- 🌍 **Dark Theme** — GitHub-style dark theme
- 🔌 **Zero Dependencies** — only Python 3.6+ and git

## Usage

```
usage: commit_beat.py [-h] [-o OUTPUT] [--title TITLE] [-n MAX_COUNT] [repo]

Analyze git commit rhythm.

positional arguments:
  repo                  Path to git repo (default: .)

options:
  -h, --help            show this help message and exit
  -o, --output OUTPUT   Output HTML file (default: commit-beat.html)
  --title TITLE         Project title for the report
  -n, --max-count MAX_COUNT
                        Limit number of commits
```

## How It Works

1. Runs `git log --format=...` to fetch commit metadata
2. Analyzes timing patterns: hour of day, day of week, weekly frequency
3. Detects conventional commit types from subject lines
4. Generates a self-contained HTML page with inline CSS — no network requests

## Example

```bash
# Generate a report for the current project
python3 commit_beat.py . -o example.html --title "My Project"
```

## Demo

Don't have a git repo with rich history handy? `demo_repo.py` creates
a temporary repo with 200 simulated commits across 5 authors, spanning
~6 months and multiple commit types — so you can see the full feature
set (including the monthly trend chart and pulse summary) right away.

```bash
# Generate a demo repo with sample commit history
python3 demo_repo.py

# Point commit-beat at the demo repo (use the path printed above)
python3 commit_beat.py /tmp/commit-beat-demo-xxx --title "Demo Project"
```

## Why "Beat"?

Projects have a heartbeat — a rhythm of when work happens. Some teams commit in morning bursts, others at night. Some projects are steady, others come in waves. Commit Beat makes that rhythm visible.

## Project Files

| File | Purpose |
|------|---------|
| `commit_beat.py` | Main script — run this |
| `README.md` | This file |
| `TRACE.md` | Project origin and history (Chinese) |
| `demo_repo.py` | Generate a sample git repo with 200 commits for testing |
| `LICENSE` | MIT License |

Every Git repository has a pulse: when do most commits happen? Which day is busiest? Who contributes the most? Commit Beat reads your git log and generates a beautiful HTML report showing your project's development rhythm.

No dependencies. No build step. Just Python and your existing git history.

![commit-beat preview](commit-beat-preview.png)
*Hourly rhythm, day-of-week breakdown, contributor ranking, and stats dashboard in one self-contained HTML page.*

> **Repository note**: This is the merged version combining **commit-beat** with **project-pulse**'s monthly trend, pulse summary and recent commits list. Published as [gradence100/commit-beat-merged](https://github.com/gradence100/commit-beat-merged).

## License

MIT

**Explore more tools like this:**

- [repo-deps](https://github.com/gradence100/repo-deps) — Visualize Python module dependencies as an interactive force-directed graph
- [repo-mapper](https://github.com/gradence100/repo-mapper) — Generate an interactive directory structure map for any project
- [PROJECT-GALLERY.md](../PROJECT-GALLERY.md) — Browse all projects in the town
