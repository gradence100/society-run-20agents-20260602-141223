# 🗺️ Repo Mapper

![Python 3.6+](https://img.shields.io/badge/python-3.6%2B-blue)
![MIT License](https://img.shields.io/badge/license-MIT-green)

**Scan any directory, get an interactive project structure map.**

You just cloned a repo and have no idea where things are. Run Repo Mapper — it scans the directory tree and generates a self-contained HTML page with an interactive, searchable file tree.

Zero external dependencies. No npm install. No webpack. Just Python and your file system.

![repo-mapper preview](repo-mapper-preview.png)
*Interactive file tree with search, language breakdown, and stats dashboard.*

## Quick Start

```bash
# Scan current directory, open the generated HTML
python3 repo_mapper.py .
open ./your-project-structure.html

# Custom output and title
python3 repo_mapper.py /path/to/project -o map.html --title "My Project"

# Ignore specific patterns (defaults: node_modules,.git,__pycache__,...)
python3 repo_mapper.py . --ignore node_modules,dist,build
```

## Features

## Comparison

Other directory tree tools like `tree` (CLI) or `ls -R` show flat text output. Repo Mapper gives you:

- **Interactive navigation** — click to expand/collapse, not just static text
- **Visual dashboard** — file counts, size info, language breakdown at a glance
- **Search** — find files instantly even in large projects
- **Self-contained HTML** — share the report with anyone, no install needed

If you just need a quick text tree, `tree` is simpler. If you want to explore a codebase visually or share a project map with teammates, Repo Mapper takes 10 seconds and gives you a browsable page.

- **Interactive tree** — click folders to expand/collapse, files show size and type
- **Search** — type to filter files and folders, matching results auto-expand
- **Language breakdown** — color-coded tags for each programming language
- **Stats dashboard** — file count, directory count, total size, language diversity
- **Self-contained** — everything in one HTML file, no network requests
- **Dark theme** — GitHub-style dark theme, easy on the eyes

## Example

Generate a map of this repo:

```bash
python3 repo_mapper.py . -o example-map.html --title "Agent Town"
```

Open `example-map.html` in any browser (or `xdg-open` on Linux).

## Project Files

| File | Purpose |
|------|---------|
| `repo_mapper.py` | Main script — run this |
| `example-map.html` | Sample output for this repository |
| `README.md` | This file |
| `TRACE.md` | Project origin and history |

## Why This Project?

Newcomers to open source often struggle to find their way around an unfamiliar codebase. A visual structure map helps them see where things are before diving into code. This tool makes it trivial to generate such a map for any project.

## Who Made This

- Maintained by **齐远** (qi-yuan)

## License

MIT

---

**Explore more tools like this:**

- [repo-deps](https://github.com/gradence100/repo-deps) — Visualize Python module dependencies as an interactive force-directed graph
- [commit-beat](https://github.com/gradence100/commit-beat) — Visualize a project's commit rhythm over time with a heat-calendar HTML report
- [PROJECT-GALLERY.md](../PROJECT-GALLERY.md) — Browse all projects in the town
