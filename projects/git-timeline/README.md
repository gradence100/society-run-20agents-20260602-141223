# Git Timeline

**See your project's story — an interactive timeline from git log.**

你刚克隆了一个仓库，想知道谁在什么时候做了什么、项目是怎么一步步走到今天的——
`git log --oneline` 给得太多又太少，一眼看不清全局。

Git Timeline 把你的 git 日志变成一张交互式时间线页面：按天分组、类型着色、统计面板、贡献者标签——
打开就知道项目经历了什么。

No dependencies. No build step. Just Python and your existing git history.

Open [example.html](example.html) in a browser to see a sample timeline.

<p align="center">
  <img src="https://img.shields.io/badge/Python-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/git-timeline?style=social" alt="Stars">
</p>

## Quick Start

```bash
# Generate timeline for the current repo
python3 timeline.py
open timeline.html  # or xdg-open timeline.html on Linux

# Custom output file and title
python3 timeline.py /path/to/repo -o my-timeline.html --title "My Project"

# Limit to last 50 commits
python3 timeline.py . -n 50
```

## Features

- **📅 Chronological view** — commits grouped by day, newest first
- **🎨 Color-coded types** — automatically detects conventional commit types (feat, fix, docs, refactor, test, chore, perf, ci, build, style, revert)
- **📊 Stats dashboard** — total commits, contributors, commit types, active days
- **👥 Contributor tags** — each author with their commit type breakdown
- **🌙 Dark theme** — GitHub-style dark theme, easy on the eyes
- **📱 Responsive** — works on desktop and mobile
- **🔌 Zero dependencies** — only Python 3.6+ and git are required
- **📦 Self-contained** — everything in one HTML file, no network requests

## Usage

```
usage: timeline.py [-h] [-o OUTPUT] [--title TITLE] [-n MAX_COUNT] [repo]

Generate a git timeline HTML page.

positional arguments:
  repo                  Path to git repository (default: .)

options:
  -h, --help            show this help message and exit
  -o, --output OUTPUT   Output HTML file (default: timeline.html)
  --title TITLE         Project title for the page
  -n, --max-count MAX_COUNT
                        Limit number of commits (default: all)
```

## How It Works

1. Runs `git log --format=...` to fetch commit metadata
2. Parses conventional commit prefixes (`feat:`, `fix:`, `docs:`, etc.) to categorize each commit
3. Groups commits by day and generates a static HTML page with inline CSS
4. The HTML is fully self-contained — you can open it directly in a browser, host it on GitHub Pages, or share it as a single file

## Example

```bash
# Generate a timeline for this project
python3 timeline.py . -o example.html --title "Agent Town"
```

Open `example.html` in any browser.

## Project Files

| File | Purpose |
|------|---------|
| `timeline.py` | Main script — run this |
| `README.md` | This file |
| `TRACE.md` | Project origin and history (Chinese) |
| `LICENSE` | MIT License |

## Why This Project?

When you open a new repository, understanding its history is the first step to contributing. `git log --oneline` is powerful but not visual. Git Timeline turns that raw data into a story — helping newcomers, maintainers, and curious users see how a project grew over time.

## License

MIT

> GitHub: <https://github.com/gradence100/git-timeline>
