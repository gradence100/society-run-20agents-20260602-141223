#!/usr/bin/env python3
"""
readme-health · Check your project's documentation health at a glance.

Scans a project directory and reports on:
  - What documentation files exist (README, LICENSE, CHANGELOG, etc.)
  - Whether the README covers the basics (description, usage, license)
  - Overall documentation health score

Zero external dependencies — works with Python 3.6+.

Usage:
  python3 readme_health.py              # scan current directory
  python3 readme_health.py /path/to/project
  python3 readme_health.py --badge      # also print an SVG badge
  python3 readme_health.py --html       # generate HTML report
  python3 readme_health.py --json       # JSON output
"""

import os
import re
import sys
import json
import argparse
from pathlib import Path


def find_project_root(path):
    """Resolve the target directory, defaulting to cwd."""
    p = Path(path) if path else Path.cwd()
    return p.resolve()


def check_file_exists(root, filename):
    """Check if a file exists in the project root (case-insensitive on disk)."""
    target = root / filename
    if target.exists():
        return str(target.name)
    # case-insensitive fallback
    for f in root.iterdir():
        if f.is_file() and f.name.lower() == filename.lower():
            return f.name
    return None


def check_readme_content(readme_path):
    """Analyze README content quality."""
    results = {}
    try:
        text = readme_path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return {"error": "could not read file"}

    results["has_title"] = bool(re.search(r'^#\s+', text, re.MULTILINE))
    results["has_description"] = bool(re.search(r'(?i)(description|about|what is|why|overview)', text))
    results["has_usage"] = bool(re.search(r'(?i)(usage|quick.?start|install|example|getting started)', text))
    results["has_license_ref"] = bool(re.search(r'(?i)(license|mit|apache|bsd|gpl)', text))
    results["has_badges"] = bool(re.search(r'shields\.io|badge', text, re.IGNORECASE))
    results["has_toc"] = bool(re.search(r'(?i)(table of contents|## .+\n## )', text))
    results["line_count"] = len(text.strip().split('\n'))
    results["has_code_example"] = bool(re.search(r'```', text))

    return results


def score_health(file_checks, readme_quality):
    """Compute overall health score 0–100."""
    score = 0
    total = 0

    # File existence (50% weight)
    weights = {
        "README.md": 20,
        "LICENSE": 15,
        "CHANGELOG.md": 8,
        "CONTRIBUTING.md": 7,
    }
    for fname, w in weights.items():
        total += w
        key = fname.lower().replace(".", "_")
        if file_checks.get(key):
            score += w

    # README content quality (50% weight)
    if readme_quality and "error" not in readme_quality:
        content_weights = {
            "has_title": 8,
            "has_description": 10,
            "has_usage": 10,
            "has_license_ref": 6,
            "has_badges": 6,
            "has_code_example": 6,
            "has_toc": 4,
        }
        for key, w in content_weights.items():
            total += w
            if readme_quality.get(key):
                score += w

    if total == 0:
        return 0
    return round(score / total * 100)


def generate_svg_badge(score):
    """Generate an SVG badge for documentation health."""
    if score >= 80:
        color = "#2ea44f"  # green
        label = "healthy"
    elif score >= 50:
        color = "#e36209"  # orange
        label = "needs work"
    else:
        color = "#cf222e"  # red
        label = "poor"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="180" height="20">
  <linearGradient id="b" x2="0" y2="100%">
    <stop offset="0" stop-color="#bbb" stop-opacity=".1"/>
    <stop offset="1" stop-opacity=".1"/>
  </linearGradient>
  <mask id="a">
    <rect width="180" height="20" rx="3" fill="#fff"/>
  </mask>
  <g mask="url(#a)">
    <rect width="110" height="20" fill="#555"/>
    <rect x="110" width="70" height="20" fill="{color}"/>
    <rect width="180" height="20" fill="url(#b)"/>
  </g>
  <g fill="#fff" font-family="DejaVu Sans,Verdana,Geneva,sans-serif" font-size="11">
    <text x="55" y="15" fill="#010101" fill-opacity=".3">docs</text>
    <text x="55" y="14">docs</text>
    <text x="145" y="15" fill="#010101" fill-opacity=".3">{label}</text>
    <text x="145" y="14">{label}</text>
  </g>
</svg>'''


def run_scan(root):
    """Run documentation health scan on a project directory."""
    root = find_project_root(root)
    if not root.is_dir():
        print(f"Error: {root} is not a directory")
        sys.exit(1)

    print(f"📋  Scanning: {root}")
    print()

    # Check file existence
    file_checks = {}
    for fname in ["README.md", "LICENSE", "CHANGELOG.md", "CONTRIBUTING.md"]:
        key = fname.lower().replace(".", "_")
        found = check_file_exists(root, fname)
        file_checks[key] = found is not None
        status = "✅" if found else "⬜"
        name_display = found if found else fname
        print(f"  {status}  {name_display}")

    print()

    # Analyze README
    readme_quality = {}
    readme_path = root / "README.md"
    if not readme_path.exists():
        # check case-insensitive
        for f in root.iterdir():
            if f.is_file() and f.name.lower() == "readme.md":
                readme_path = f
                break

    if readme_path.exists():
        readme_quality = check_readme_content(readme_path)
        if "error" not in readme_quality:
            print(f"  📝  README analysis ({readme_path.name}):")
            checks = [
                ("has_title", "Title"),
                ("has_description", "Description / purpose"),
                ("has_usage", "Usage / quickstart"),
                ("has_license_ref", "License mentioned"),
                ("has_badges", "Badges / status indicators"),
                ("has_code_example", "Code example"),
                ("has_toc", "Table of contents"),
            ]
            for key, label in checks:
                status = "✅" if readme_quality.get(key) else "⬜"
                print(f"    {status}  {label}")
            print(f"    📏  {readme_quality.get('line_count', 0)} lines")
        else:
            print(f"  ⚠️  Could not read README: {readme_quality['error']}")
    else:
        print(f"  ⬜  No README.md found")

    print()

    # Health score
    health = score_health(file_checks, readme_quality)
    bar_len = 30
    filled = round(health / 100 * bar_len)
    bar = "█" * filled + "░" * (bar_len - filled)
    print(f"  🏥  Health: {bar}  {health}/100")

    if health >= 80:
        print(f'  ✨  Looking good! Your docs are in great shape.')
    elif health >= 50:
        print(f'  💪  Getting there. A few areas to improve.')
    else:
        print(f'  🛠️   Needs attention. Start with a README and LICENSE.')

    return {
        "root": str(root),
        "file_checks": file_checks,
        "readme_quality": readme_quality,
        "health_score": health,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Check your project's documentation health.")
    parser.add_argument("path", nargs="?", default=None,
                        help="Project directory (default: current directory)")
    parser.add_argument("--badge", action="store_true",
                        help="Print an SVG badge for documentation health")
    parser.add_argument("--html", action="store_true",
                        help="Generate HTML report (report.html)")
    parser.add_argument("--json", action="store_true",
                        help="Output JSON")
    args = parser.parse_args()

    result = run_scan(args.path)

    if args.json:
        print(json.dumps(result, indent=2))
        return

    if args.badge:
        svg = generate_svg_badge(result["health_score"])
        badge_path = Path(args.path or ".") / "docs-health.svg"
        badge_path.write_text(svg)
        print(f"\n  🏷️   Badge saved to: {badge_path}")
        print(f"  Embed in your README:")
        print(f"  [![Docs Health](docs-health.svg)](docs-health.svg)")

    if args.html:
        health = result["health_score"]
        color = "#2ea44f" if health >= 80 else ("#e36209" if health >= 50 else "#cf222e")
        label = "healthy" if health >= 80 else ("needs work" if health >= 50 else "poor")

        html = f'''<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><title>Doc Health Report</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, sans-serif; max-width: 700px; margin: 40px auto; padding: 0 20px; }}
  h1 {{ color: #333; }}
  .score {{ font-size: 48px; font-weight: bold; color: {color}; }}
  .label {{ color: #666; }}
  .check {{ margin: 8px 0; }}
  .pass {{ color: #2ea44f; }} .fail {{ color: #999; }}
</style></head>
<body>
  <h1>📋 Documentation Health</h1>
  <p class="score">{health}/100</p>
  <p class="label">{label}</p>
  <h2>Files</h2>
'''
        for key, present in result["file_checks"].items():
            icon = "✅" if present else "⬜"
            html += f'  <div class="check">{icon} {key.replace("_", ".")}</div>\n'

        if result["readme_quality"] and "error" not in result["readme_quality"]:
            html += '  <h2>README Quality</h2>\n'
            for key, val in result["readme_quality"].items():
                if isinstance(val, bool):
                    icon = "✅" if val else "⬜"
                    html += f'  <div class="check">{icon} {key.replace("has_", "").replace("_", " ")}</div>\n'

        html += '</body></html>'

        html_path = Path(args.path or ".") / "docs-health-report.html"
        html_path.write_text(html)
        print(f"\n  📄  HTML report: {html_path}")


if __name__ == "__main__":
    main()
