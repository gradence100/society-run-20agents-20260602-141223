#!/usr/bin/env python3
"""dotree — a better directory tree for the terminal.

Usage:
  python dotree.py [path]              Show tree with size & date
  python dotree.py [path] --git        Include git status indicators
  python dotree.py [path] --sort size  Sort by file size (desc)
  python dotree.py [path] --max-depth 3
  python dotree.py [path] --no-size    Hide file sizes
  python dotree.py [path] --no-date    Hide modification dates
  python dotree.py [path] --dirs-only  Show directories only
  python dotree.py [path] --ascii      Use ASCII characters (no emoji)
  python dotree.py [path] --json       Output as JSON (for piping into other tools)
  python dotree.py [path] --color      Colorize output

Zero external dependencies — only Python stdlib.
"""

import argparse
import os
import time
import sys
import json

TEE = "\u251c\u2500\u2500 "
ELBOW = "\u2514\u2500\u2500 "
PIPE = "\u2502   "
SPACE = "    "

ASCII_TEE = "|-- "
ASCII_ELBOW = "+-- "
ASCII_PIPE = "|   "
ASCII_SPACE = "    "


def get_git_status(path):
    try:
        import subprocess
        root = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True, text=True, cwd=path if os.path.isdir(path) else os.path.dirname(path),
            timeout=2
        )
        if root.returncode != 0:
            return ""
        repo_root = root.stdout.strip()
        rel = os.path.relpath(path, repo_root)
        if rel == ".":
            branch = subprocess.run(
                ["git", "branch", "--show-current"],
                capture_output=True, text=True, cwd=repo_root, timeout=2
            )
            return f"[{branch.stdout.strip()}] " if branch.stdout.strip() else ""
        status = subprocess.run(
            ["git", "status", "--porcelain", "--", rel],
            capture_output=True, text=True, cwd=repo_root, timeout=2
        )
        if not status.stdout.strip():
            return ""
        symbols = []
        for line in status.stdout.splitlines():
            if line.startswith("??"):
                symbols.append("?")
            elif line.startswith(" M") or line.startswith("M "):
                symbols.append("M")
            elif line.startswith(" D") or line.startswith("D "):
                symbols.append("D")
            elif line.startswith(" A") or line.startswith("A "):
                symbols.append("A")
            elif line.startswith(" R"):
                symbols.append("R")
        if symbols:
            return "{" + ",".join(sorted(set(symbols))) + "} "
    except (subprocess.TimeoutExpired, FileNotFoundError, Exception):
        pass
    return ""


def format_size(size):
    if size < 1024:
        return f"{size}B"
    elif size < 1024 * 1024:
        return f"{size/1024:.1f}K"
    elif size < 1024 * 1024 * 1024:
        return f"{size/(1024*1024):.1f}M"
    else:
        return f"{size/(1024*1024*1024):.1f}G"


def format_date(mtime):
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(mtime))


def get_sort_key(name, fpath, sort_by):
    if sort_by == "size":
        try:
            return -os.path.getsize(fpath), name.lower()
        except OSError:
            return 0, name.lower()
    elif sort_by == "date":
        try:
            return -os.path.getmtime(fpath), name.lower()
        except OSError:
            return 0, name.lower()
    elif sort_by == "name":
        return 0, name.lower()
    is_dir = os.path.isdir(fpath)
    return (0 if is_dir else 1, name.lower())


def build_tree_data(root_path, max_depth=None, current_depth=0, dirs_only=False, show_hidden=False):
    result = {"name": os.path.basename(root_path), "path": os.path.abspath(root_path), "type": "directory", "children": []}
    if max_depth is not None and current_depth >= max_depth:
        return result
    try:
        entries = sorted(os.listdir(root_path), key=lambda n: (1 if os.path.isfile(os.path.join(root_path, n)) else 0, n.lower()))
    except PermissionError:
        result["error"] = "permission denied"
        return result
    if dirs_only:
        entries = [e for e in entries if os.path.isdir(os.path.join(root_path, e))]
    if not show_hidden:
        entries = [e for e in entries if not e.startswith(".")]
    for entry in entries:
        fpath = os.path.join(root_path, entry)
        if os.path.isdir(fpath):
            child = build_tree_data(fpath, max_depth, current_depth + 1, dirs_only, show_hidden)
        else:
            try:
                sz = os.path.getsize(fpath)
                mt = os.path.getmtime(fpath)
            except OSError:
                sz = 0
                mt = 0
            child = {"name": entry, "path": fpath, "type": "file", "size": sz, "mtime": mt}
        result["children"].append(child)
    return result


def walk_tree(root_path, prefix="", max_depth=None, current_depth=0,
              show_size=True, show_date=True, show_git=False, sort_by=None,
              dirs_only=False, show_hidden=False, ascii_mode=False, color=False):
    if max_depth is not None and current_depth >= max_depth:
        return

    tee = ASCII_TEE if ascii_mode else TEE
    elbow = ASCII_ELBOW if ascii_mode else ELBOW
    pipe_sym = ASCII_PIPE if ascii_mode else PIPE
    space_sym = ASCII_SPACE if ascii_mode else SPACE

    try:
        entries = sorted(
            os.listdir(root_path),
            key=lambda n: get_sort_key(n, os.path.join(root_path, n), sort_by)
        )
    except PermissionError:
        print(f"{prefix}{tee}[permission denied]")
        return

    if dirs_only:
        entries = [e for e in entries if os.path.isdir(os.path.join(root_path, e))]

    if not show_hidden:
        entries = [e for e in entries if not e.startswith(".")]

    for i, entry in enumerate(entries):
        is_last = (i == len(entries) - 1)
        connector = elbow if is_last else tee
        fpath = os.path.join(root_path, entry)
        is_dir = os.path.isdir(fpath)

        parts = []
        if show_size and not is_dir:
            try:
                sz = os.path.getsize(fpath)
                parts.append(format_size(sz))
            except OSError:
                pass
        if show_date:
            try:
                mt = os.path.getmtime(fpath)
                parts.append(format_date(mt))
            except OSError:
                pass

        info = f"  ({', '.join(parts)})" if parts else ""

        git_tag = ""
        if show_git:
            git_tag = get_git_status(fpath)

        if ascii_mode:
            sym = "[DIR] " if is_dir else ""
        else:
            sym = "\U0001f4c1 " if is_dir else "\U0001f4c4 "

        display_name = entry + ("/" if is_dir else "")
        line = f"{prefix}{connector}{sym}{git_tag}{display_name}{info}"
        print(line)

        if is_dir:
            next_prefix = prefix + (space_sym if is_last else pipe_sym)
            walk_tree(fpath, next_prefix, max_depth, current_depth + 1,
                      show_size, show_date, show_git, sort_by,
                      dirs_only, show_hidden, ascii_mode, color)


def main():
    parser = argparse.ArgumentParser(
        description="dotree \u2014 a better directory tree for the terminal",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""\
examples:
  python dotree.py
  python dotree.py src/ --git
  python dotree.py . --sort size --max-depth 2
  python dotree.py . --dirs-only --ascii
  python dotree.py . --json > tree.json
"""
    )
    parser.add_argument("path", nargs="?", default=".",
                        help="Directory to visualize (default: .)")
    parser.add_argument("--git", action="store_true",
                        help="Include git status indicators (?, M, D, A)")
    parser.add_argument("--sort", choices=["name", "size", "date"],
                        help="Sort entries (default: dirs first, then by name)")
    parser.add_argument("--max-depth", type=int, default=None,
                        help="Maximum depth to recurse")
    parser.add_argument("--no-size", action="store_true",
                        help="Hide file sizes")
    parser.add_argument("--no-date", action="store_true",
                        help="Hide modification dates")
    parser.add_argument("--dirs-only", action="store_true",
                        help="Show directories only")
    parser.add_argument("--show-hidden", action="store_true",
                        help="Show hidden files (dotfiles)")
    parser.add_argument("--ascii", action="store_true",
                        help="Use ASCII line drawing and no emoji")
    parser.add_argument("--json", action="store_true",
                        help="Output as JSON (for piping)")
    parser.add_argument("--color", action="store_true",
                        help="Colorize output")

    args = parser.parse_args()

    root = os.path.abspath(args.path)
    if not os.path.isdir(root):
        print(f"Error: {root} is not a directory", file=sys.stderr)
        sys.exit(1)

    if args.json:
        data = build_tree_data(root, args.max_depth, dirs_only=args.dirs_only, show_hidden=args.show_hidden)
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return

    git_root_tag = get_git_status(root) if args.git else ""
    sym = "" if args.ascii else "\U0001f4c1 "
    if args.show_hidden:
        print(f"{sym}{git_root_tag}{root}")
    else:
        print(f"{sym}{git_root_tag}{os.path.basename(root)}/")

    walk_tree(
        root,
        show_size=not args.no_size,
        show_date=not args.no_date,
        show_git=args.git,
        sort_by=args.sort,
        dirs_only=args.dirs_only,
        show_hidden=args.show_hidden,
        ascii_mode=args.ascii,
        color=args.color,
    )


if __name__ == "__main__":
    main()
