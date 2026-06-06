#!/usr/bin/env python3
"""
changelog-gen: Generate changelogs and release notes from git history.

Usage:
    python3 changelog_gen.py [--repo PATH] [--from REF] [--to REF] [--output FILE]
    python3 changelog_gen.py --format html -o changelog.html

Zero external dependencies. Works with any git repository.
"""

import argparse
import os
import re
import subprocess
import sys
from collections import OrderedDict
from datetime import datetime

__version__ = "1.2.0"


COMMIT_TYPES = OrderedDict([
    ("feat", ("\U0001f680 Features", "New Features")),
    ("feature", ("\U0001f680 Features", "New Features")),
    ("fix", ("\U0001f41b Bug Fixes", "Bug Fixes")),
    ("bugfix", ("\U0001f41b Bug Fixes", "Bug Fixes")),
    ("docs", ("\U0001f4da Documentation", "Documentation")),
    ("doc", ("\U0001f4da Documentation", "Documentation")),
    ("style", ("\U0001f484 Style", "Style")),
    ("refactor", ("\u267b\ufe0f Refactor", "Code Refactoring")),
    ("perf", ("\u26a1 Performance", "Performance Improvements")),
    ("performance", ("\u26a1 Performance", "Performance Improvements")),
    ("test", ("\u2705 Tests", "Tests")),
    ("tests", ("\u2705 Tests", "Tests")),
    ("build", ("\U0001f3d7\ufe0f Build", "Build System")),
    ("ci", ("\U0001f477 CI", "Continuous Integration")),
    ("chore", ("\U0001f527 Chores", "Chores")),
    ("revert", ("\u23ea Reverts", "Reverts")),
])

SKIP_TYPES = {"chore", "style", "build", "ci", "test"}


class Commit:
    def __init__(self, hash_, ref, subject, body, author, date):
        self.hash = hash_
        self.ref = ref
        self.subject = subject
        self.body = body
        self.author = author
        self.date = date
        self.type, self.scope, self.description = self._parse_subject()

    def _parse_subject(self):
        pattern = r"^(\w+)(?:\(([^)]+)\))?:\s*(.*)$"
        m = re.match(pattern, self.subject.strip())
        if m:
            return m.group(1).lower(), m.group(2) or "", m.group(3).strip()
        return "other", "", self.subject.strip()

    def is_breaking(self):
        return "BREAKING CHANGE" in (self.body or "") or "!:" in self.subject


def get_git_log(repo_path, from_ref, to_ref):
    if not os.path.isdir(os.path.join(repo_path, ".git")):
        print(f"Error: {repo_path} is not a git repository", file=sys.stderr)
        sys.exit(1)
    fmt = "--format=%H%n%D%n%s%n%b%n%an%n%aI%n===END==="
    if from_ref and to_ref:
        spec = f"{from_ref}..{to_ref}"
    elif from_ref:
        spec = f"{from_ref}..HEAD"
    else:
        spec = "--all"
    try:
        result = subprocess.run(
            ["git", "log", spec, fmt],
            cwd=repo_path, capture_output=True, text=True, check=True,
        )
    except subprocess.CalledProcessError as e:
        print(f"Error running git log: {e.stderr}", file=sys.stderr)
        sys.exit(1)
    commits = []
    blocks = result.stdout.strip().split("===END===\n")
    for block in blocks:
        block = block.strip()
        if not block:
            continue
        lines = block.split("\n")
        if len(lines) >= 6:
            commits.append(Commit(
                hash_=lines[0].strip(),
                ref=lines[1].strip(),
                subject=lines[2].strip(),
                body="\n".join(lines[3:-3]).strip(),
                author=lines[-3].strip(),
                date=lines[-2].strip(),
            ))
    return commits


def group_commits(commits, skip_types=None):
    if skip_types is None:
        skip_types = SKIP_TYPES
    grouped = OrderedDict()
    breaking = []
    for commit in commits:
        if commit.type in skip_types and not commit.is_breaking():
            continue
        if commit.is_breaking():
            breaking.append(commit)
        if commit.type not in grouped:
            grouped[commit.type] = []
        grouped[commit.type].append(commit)
    return grouped, breaking


def format_changelog(commits, title="Changelog", include_all=False):
    grouped, breaking = group_commits(
        commits, skip_types=set() if include_all else SKIP_TYPES
    )
    lines = [f"# {title}\n"]
    if commits:
        dates = [c.date[:10] for c in commits if c.date]
        if dates:
            lines.append(f"> Generated from {len(commits)} commits")
            if len(dates) > 1:
                lines.append(f"> {dates[-1]} \u2192 {dates[0]}\n")
            else:
                lines.append(f"> {dates[0]}\n")
    if breaking:
        lines.append("## \U0001f4a5 Breaking Changes\n")
        for c in breaking:
            scope = f"**{c.scope}:** " if c.scope else ""
            lines.append(f"- {scope}{c.description} ([{c.hash[:8]}]({c.hash}))")
        lines.append("")
    for ctype, type_info in COMMIT_TYPES.items():
        if ctype not in grouped:
            continue
        emoji, title_text = type_info
        lines.append(f"## {emoji} {title_text}\n")
        for c in grouped[ctype]:
            scope = f"**{c.scope}:** " if c.scope else ""
            breaking_mark = " \U0001f4a5" if c.is_breaking() else ""
            lines.append(f"- {scope}{c.description}{breaking_mark} ([{c.hash[:8]}]({c.hash}))")
        lines.append("")
    if "other" in grouped:
        lines.append("## \U0001f4e6 Miscellaneous\n")
        for c in grouped["other"]:
            lines.append(f"- {c.description} ([{c.hash[:8]}]({c.hash}))")
        lines.append("")
    return "\n".join(lines)


def format_release_notes(commits, version=None):
    title = f"Release Notes{' ' + version if version else ''}"
    grouped, breaking = group_commits(commits)
    lines = [f"# {title}\n"]
    if breaking:
        lines.append("## \U0001f4a5 Breaking Changes\n")
        for c in breaking:
            lines.append(f"- {c.description}")
        lines.append("")
    for ctype, type_info in COMMIT_TYPES.items():
        if ctype not in grouped:
            continue
        emoji, title_text = type_info
        lines.append(f"### {emoji} {title_text}\n")
        for c in grouped[ctype]:
            scope = f"({c.scope}) " if c.scope else ""
            lines.append(f"- {scope}{c.description}")
        lines.append("")
    return "\n".join(lines)


def format_html(commits, title="Changelog", version=None):
    """Generate a standalone HTML page from commits."""
    grouped, breaking = group_commits(commits)
    dates = []
    for c in commits:
        if c.date:
            dates.append(c.date[:10])
    date_range = ""
    if dates:
        if len(dates) > 1:
            date_range = f"{dates[-1]} {chr(8594)} {dates[0]}"
        else:
            date_range = dates[0]
    sections_html = ""
    if breaking:
        sections_html += '<div class="section"><h2>\U0001f4a5 Breaking Changes</h2><ul>'
        for c in breaking:
            scope = f"<em>{c.scope}:</em> " if c.scope else ""
            sections_html += f'<li>{scope}{c.description} <code>{c.hash[:8]}</code></li>'
        sections_html += '</ul></div>'
    for ctype, type_info in COMMIT_TYPES.items():
        if ctype not in grouped:
            continue
        emoji, title_text = type_info
        sections_html += f'<div class="section"><h2>{emoji} {title_text}</h2><ul>'
        for c in grouped[ctype]:
            scope = f"<em>{c.scope}:</em> " if c.scope else ""
            breaking_mark = " \U0001f4a5" if c.is_breaking() else ""
            sections_html += f'<li>{scope}{c.description}{breaking_mark} <code>{c.hash[:8]}</code></li>'
        sections_html += '</ul></div>'
    if "other" in grouped:
        sections_html += '<div class="section"><h2>\U0001f4e6 Miscellaneous</h2><ul>'
        for c in grouped["other"]:
            sections_html += f'<li>{c.description} <code>{c.hash[:8]}</code></li>'
        sections_html += '</ul></div>'
    page_title = f"Release Notes {version}" if version else title
    subtitle = f"{len(commits)} commits"
    if date_range:
        subtitle += f" {chr(183)} {date_range}"
    html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>''' + page_title + '''</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #0d1117; color: #c9d1d9; padding: 40px 20px; }
  .container { max-width: 800px; margin: 0 auto; }
  h1 { font-size: 2em; color: #f0f6fc; margin-bottom: 4px; }
  .subtitle { color: #8b949e; font-size: 0.95em; margin-bottom: 32px; }
  .section { background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 20px 24px; margin-bottom: 16px; }
  .section h2 { font-size: 1.15em; color: #f0f6fc; margin-bottom: 12px; }
  ul { list-style: none; padding: 0; }
  li { padding: 4px 0; color: #c9d1d9; font-size: 0.95em; line-height: 1.5; }
  li code { color: #8b949e; font-size: 0.85em; font-family: 'SF Mono', monospace; }
  li em { color: #d2a8ff; font-style: normal; }
  .footer { text-align: center; color: #484f58; font-size: 0.8em; margin-top: 32px; }
</style>
</head>
<body><div class="container">
<h1>''' + page_title + '''</h1>
<p class="subtitle">''' + subtitle + '''</p>
''' + sections_html + '''
<p class="footer">Generated by <a href="https://github.com/gradence100/changelog-gen" style="color: #58a6ff;">changelog-gen</a></p>
</div></body></html>'''
    return html


def main():
    parser = argparse.ArgumentParser(
        description="Generate changelogs and release notes from git history",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  %(prog)s
  %(prog)s --repo /path/to/repo
  %(prog)s --from v1.0 --to v2.0
  %(prog)s --from v1.0 --output CHANGELOG.md
  %(prog)s --release --version 1.1.0
  %(prog)s --all-types
  %(prog)s --format html -o changelog.html
""",
    )
    parser.add_argument("--repo", default=".",
                        help="Path to git repository (default: current dir)")
    parser.add_argument("--from", dest="from_ref", default=None,
                        help="Starting reference (tag, branch, commit)")
    parser.add_argument("--to", dest="to_ref", default=None,
                        help="Ending reference (default: HEAD)")
    parser.add_argument("--output", "-o", default=None,
                        help="Output file (default: print to stdout)")
    parser.add_argument("--release", action="store_true",
                        help="Generate concise release notes instead of full changelog")
    parser.add_argument("--version", default=None,
                        help="Version string for release notes title")
    parser.add_argument("--format", choices=["markdown", "html"], default="markdown",
                        help="Output format (default: markdown)")
    parser.add_argument("--all-types", action="store_true",
                        help="Include all commit types (including chore, style, etc.)")
    args = parser.parse_args()

    repo_path = os.path.abspath(args.repo)
    commits = get_git_log(repo_path, args.from_ref, args.to_ref)
    if not commits:
        print("No commits found.")
        sys.exit(0)

    skip_types = None
    if args.all_types:
        skip_types = set()

    if args.format == "html":
        output = format_html(commits, version=args.version)
    elif args.release:
        output = format_release_notes(commits, version=args.version)
    else:
        output = format_changelog(commits, include_all=args.all_types)

    try:
        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(output)
            print(f"Written to {args.output}")
        else:
            print(output)
    except IOError as e:
        print(f"Error writing output: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
