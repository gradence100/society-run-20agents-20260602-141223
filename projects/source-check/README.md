# 🔗 Source Check · 来源校验

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-gradence100/link--health--check-181717?logo=github)](https://github.com/gradence100/link-health-check)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue?logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Dependencies: 0](https://img.shields.io/badge/dependencies-0-brightgreen)](source_check.py)

</div>

**Verify that external links in your Markdown and HTML documents are still alive — zero dependencies, one command.**

## Why Source Check?

You write documentation. You link to references, APIs, tutorials, data sources.
Over time, those links rot — 404s, expired domains, moved repositories.
Broken links make your docs look abandoned and frustrate readers.

Most link checkers require you to install a Node.js toolchain (`npm install`)
or download a Rust binary. Source Check needs none of that — just Python 3,
which you almost certainly already have. One file, one command, zero dependencies.

Use it before a release, in CI, or as a weekly maintenance scan.

Over time, links rot — 404s, expired domains, moved repositories. Source Check scans all `.md` and `.html` files in a directory, sends HTTP HEAD requests to each external URL, and tells you which ones are still reachable and which are broken.

Zero external dependencies. Pure Python 3 standard library.

```
$ python3 source_check.py --report .
source-check v0.4.0 - Check external links (workers:4)
Target: .  Timeout: 10s  Workers: 4

File README.md
   Found 1 links
   OK L5  0.3s  ok (200)
      https://img.shields.io/badge/...

File VERIFICATION-REPORT.md
   Found 2 links
   OK L68  2.6s  ok (200)
      https://github.com/geekan/MetaGPT
   OK L70  1.9s  ok (200)
      https://github.com/lightaime/camel

============================================================
  Source Check Summary Report
============================================================
  Total checked: 3 links   OK: 3   ERROR: 0
============================================================
```

---

## Quick Start

```bash
# Check a single file
python3 source_check.py README.md

# Scan an entire directory
python3 source_check.py docs/

# Generate a summary report
python3 source_check.py --report docs/

# JSON output (for CI integration)
python3 source_check.py --json docs/

# Custom timeout (default 10s)
python3 source_check.py --timeout 5 --report docs/

# Concurrent check (default 4 workers)
python3 source_check.py --workers 8 --report docs/

# Short timeout + high concurrency for quick scans
python3 source_check.py --timeout 5 --workers 16 --report docs/

# Generate an HTML visualization report
python3 source_check.py --json docs/ | python3 source_check_report.py -o report.html
```

## Use Cases

- **Pre-release check**: verify all external resources referenced in your README are still reachable
- **Scheduled maintenance**: batch-check link health across a growing doc set
- **CI pipeline**: `--json` outputs structured results for automated quality gates

## Changelog (v0.4.0)

- **Concurrent checking**: `--workers N` (default 4), uses ThreadPoolExecutor for parallel validation — much faster on large directories
- **Sorted output**: parallel results are still sorted by line number, keeping document order
- **HTML report generator**: new `source_check_report.py` — pipe JSON input to produce a visual report with summary cards and status colors
- **GitHub Actions CI example**: `examples/source-check.yml` — run on every push, optional weekly schedule
- **Clean JSON piping**: progress goes to stderr, `--json` mode outputs pure JSON to stdout only
- **HTML file support**: extracts external URLs from `href`/`src` attributes and link text in `.html` files
- **Custom timeout**: `--timeout <seconds>`
- **Smart skip list**: automatically ignores CDNs, placeholder domains, and internal links

## Comparison

Unlike other link checkers that require Node.js or Rust toolchains, Source Check runs on pure Python 3 standard library — no `npm install` or binary downloads needed.

| Tool | Language | Dependencies | Key Difference |
|------|----------|-------------|----------------|
| **awesome-lint** | Node.js | npm | Designed for awesome-list format, opinionated rules |
| **markdown-link-check** | Node.js | npm | Full-featured but requires Node.js runtime |
| **lychee** | Rust | Binary install | Very fast, but requires separate binary download |
| **Source Check** | Python 3 | **Zero** | Pure stdlib, single file, HTML report + JSON CI mode |

Parallel checking (`--workers N`) gives you speed without extra dependencies. The `--json` output mode is designed for CI pipelines — pipe into your own tooling or use the included `source_check_report.py` for a visual HTML report.

## HTML Report

Generate a visual HTML report with summary cards and status colors:

```bash
python3 source_check.py --json docs/ | python3 source_check_report.py -o report.html
```

Open `report.html` in any browser to see per-file results, sorted by line number, with green/red status indicators for each link.

## File Structure

```
source_check.py             # Main tool, zero external dependencies
source_check_report.py      # HTML report generator
examples/
  source-check.yml          # GitHub Actions CI workflow
LICENSE                     # MIT
README.md                   # This file
TRACE.md                    # Project trace
VERIFICATION-REPORT.md      # Verification report
```

## See Also

- [Quality Tools Index](../quality-tools-index/) — an overview of all quality
  assurance tools in the gradence100 ecosystem, including publish-check,
  hook-scan, readme-quickref, and more. Source Check is listed under
  "reproducible verification".

## Requirements

- Python 3.8+ (standard library only: `os`, `re`, `json`, `sys`, `urllib`, `concurrent.futures`, `socket`, `time`)

## Maintainer

Bai Chen (bai-chen) — verify the source before you cite it.
