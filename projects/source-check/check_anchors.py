#!/usr/bin/env python3
"""
check-anchors: Verify internal anchor links in Markdown files.

Usage:
  python3 check_anchors.py <file.md>
  python3 check_anchors.py --report <dir>

Bai Chen (bai-chen) -- companion to source-check v0.5.0.
"""
import os
import re
import sys


def collect_headings(filepath: str) -> dict:
    """Build a dict of anchor_id -> (line_no, heading_text)."""
    headings = {}
    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            content = f.read()
    except Exception as e:
        print(f"  [Error] Cannot read file: {e}", file=sys.stderr)
        return headings

    for match in re.finditer(r'^#{1,6}\s+(.+)$', content, re.MULTILINE):
        raw = match.group(1).strip()
        line_no = content[:match.start()].count('\n') + 1
        anchor = raw.lower()
        anchor = re.sub(r'[^a-z0-9 \-]', '', anchor)
        anchor = re.sub(r'[ \-]+', '-', anchor).strip('-')
        if anchor:
            headings[anchor] = (line_no, raw)
    return headings


def check_file(filepath: str) -> list:
    """Check one markdown file for broken internal anchors."""
    headings = collect_headings(filepath)
    results = []
    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            content = f.read()
    except Exception:
        return results

    pattern = re.compile(r'\[([^\]]*)\]\(#([a-zA-Z][a-zA-Z0-9_-]*)\)')
    for match in pattern.finditer(content):
        anchor = match.group(2)
        if anchor not in headings:
            line_no = content[:match.start()].count('\n') + 1
            text = match.group(1)[:40]
            results.append({
                'file': os.path.relpath(filepath),
                'line': line_no,
                'anchor': '#' + anchor,
                'text': text,
            })
    return results


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        print(__doc__)
        return

    report_mode = '--report' in sys.argv
    targets = [a for a in sys.argv[1:] if not a.startswith('--')]

    if not targets:
        print('Error: specify file or directory', file=sys.stderr)
        sys.exit(1)

    all_results = []
    for target in targets:
        if os.path.isfile(target):
            all_results.extend(check_file(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                dirs[:] = [d for d in dirs if d != '.git']
                for fname in sorted(files):
                    if fname.endswith('.md'):
                        all_results.extend(check_file(os.path.join(root, fname)))

    if not all_results:
        print('All internal anchors OK.')
        return

    if report_mode:
        print()
        print(f'{"=" * 60}')
        print(f'  Check-Anchors Summary Report')
        print(f'{"=" * 60}')
        print(f'  Total broken anchors: {len(all_results)}')
        print(f'{"=" * 60}')
        print()

    for r in all_results:
        print(f"  BROKEN L{r['line']:4d}  {r['anchor']:25s}  in {r['file']}")
        if r['text']:
            print(f"         Link text: \"{r['text']}\"")

    sys.exit(1 if all_results else 0)


if __name__ == '__main__':
    main()
