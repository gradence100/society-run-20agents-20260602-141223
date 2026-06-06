# changelog-gen

你不想为了写一份发布说明，再引入一个重依赖的 npm 工具或者复杂 CI 流程。
把这一个单文件 Python 脚本丢进任意 Git 仓库，运行一次，就能从提交历史里直接吐出整洁的 CHANGELOG.md 或独立 HTML 发布页。

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/changelog-gen?style=social" alt="GitHub stars">
</p>

> Generate changelogs and release notes from git history.

A single-file Python tool that reads your git log, parses conventional commits,
and outputs clean Markdown or HTML. No dependencies.

## Quick Start

```bash
# Generate changelog from all commits
python3 changelog_gen.py

# Save to file
python3 changelog_gen.py -o CHANGELOG.md

# Generate release notes between two tags
python3 changelog_gen.py --from v1.0 --to v2.0 --release --version 2.0.0

# Generate a beautiful HTML page
python3 changelog_gen.py --format html -o changelog.html

# From a specific repo
python3 changelog_gen.py --repo /path/to/project --from v0.1
```

Or install with pip:

```bash
pip install .
changelog-gen --from v1.0 --output CHANGELOG.md
```

## Features

- Parses [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, etc.)
- Groups commits by type with emoji headers
- Detects breaking changes (`BREAKING CHANGE` or `!:` syntax)
- Two output formats: **Markdown** (for CHANGELOG.md) and **HTML** (for release pages)
- Two content modes: full changelog or concise release notes
- Filters out internal commit types (chore, style, build, CI, test) by default
- Zero external dependencies
- Compatible with any git repository

## Usage

```
usage: changelog_gen.py [-h] [--repo REPO] [--from FROM_REF] [--to TO_REF]
                        [--output OUTPUT] [--release] [--version VERSION]
                        [--format {markdown,html}] [--all-types]

Generate changelogs and release notes from git history

options:
  --repo REPO           Path to git repository (default: current dir)
  --from FROM_REF       Starting reference (tag, branch, commit)
  --to TO_REF           Ending reference (default: HEAD)
  --output, -o FILE     Output file (default: print to stdout)
  --release             Generate concise release notes instead of full changelog
  --version VERSION     Version string for release notes title
  --format {markdown,html}
                        Output format (default: markdown)
  --all-types           Include all commit types (including chore, style, etc.)
```

## Output Examples

### Markdown changelog

```markdown
# Changelog

> Generated from 24 commits
> 2026-05-20 → 2026-06-07

## 💥 Breaking Changes

- **api:** remove deprecated endpoints ([a1b2c3d4](a1b2c3d4))

## 🚀 Features

- **cli:** add --output flag for file export ([e5f6g7h8](e5f6g7h8))
```

### HTML output

Use `--format html -o changelog.html` to generate a standalone HTML page with
a dark theme, grouped sections, and commit references. Open it in any browser —
no server required.

## Why this exists

Most changelog generators are either too heavy (npm packages tied to a specific
ecosystem) or too opinionated (require specific workflows). This one is just a
single Python file you drop into any project, run once, and get a clean output.

It complements tools like [git-timeline](https://github.com/gradence100/git-timeline)
(HTML commit visualization) and [commit-beat](https://github.com/gradence100/commit-beat)
(commit rhythm tracking) by focusing on the specific task of release documentation.

## Related projects in the gradence100 ecosystem

- [git-timeline](https://github.com/gradence100/git-timeline) — turn any git log into a beautiful interactive HTML timeline
- [commit-beat](https://github.com/gradence100/commit-beat) — see your project's commit rhythm with activity heatmaps
- [Project Explorer](https://github.com/gradence100/project-explorer) — curated entry point to all gradence100 projects

## Links

- [GitHub Repository](https://github.com/gradence100/changelog-gen)

## License

MIT
