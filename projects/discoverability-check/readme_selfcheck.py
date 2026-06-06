#!/usr/bin/env python3
"""readme_selfcheck - copy to project dir, run to check README signals."""
import os, re, sys
from pathlib import Path

NL = chr(10)

def check_contains(text, keywords):
    tl = text.lower()
    return any(kw.lower() in tl for kw in keywords)

def scan_readme(text, has_license):
    missing = []
    details = {}
    lines = text.split(NL)[:30]
    c = len(re.findall(r"https?://img\.shields\.io", text))
    has_one = False
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("<div"):
            continue
        if len(line) < 20:
            continue
        ind = ["\u662f\u4e00\u4e2a", "\u4e00\u4e2a", "\u5de5\u5177", "\u68c0\u67e5",
               "\u751f\u6210", "\u9a8c\u8bc1", "\u626b\u63cf", "\u8ffd\u8e2a",
               "\u53ef\u89c6\u5316", "A ", "An ", "Tool", "Check",
               "Scan", "Generate", "Track", "Visualize",
               "\u628a\u4f60\u7684", "\u8ba9\u4f60\u7684", "\u5e2e", "\u81ea\u52a8"]
        if any(i in line for i in ind):
            has_one = True
            break
    details["o"] = has_one
    if not has_one:
        missing.append("A")
    details["b"] = c >= 1
    if c < 1:
        missing.append("B")
    for key, words in [
        ("q", ["quick start", "\u5feb\u901f\u5f00\u59cb", "usage", "\u7528\u6cd5", "run", "\u8fd0\u884c"]),
        ("e", ["```"]),
        ("ss", [".png", ".jpg", ".gif", ".svg", "screenshot", "\u622a\u56fe", "demo", "\u6f14\u793a"]),
        ("cmp", ["comparison", "\u5bf9\u6bd4", "unlike", "\u4e0d\u540c\u4e8e", "vs", "alternative"]),
        ("m", ["maintainer", "\u7ef4\u62a4", "author", "\u4f5c\u8005", "\u53d1\u8d77", "@", "by "]),
        ("p", ["\u4e3a\u4ec0\u4e48", "\u89e3\u51b3", "\u75db\u70b9", "\u95ee\u9898", "purpose", "why", "motivation"]),
    ]:
        has = check_contains(text, words)
        details[key] = has
        if not has:
            missing.append(key)
    details["l"] = has_license
    if not has_license:
        missing.append("L")
    details["gh"] = bool(re.search(r"github\.com/", text, re.I))
    if not details["gh"]:
        missing.append("G")
    if not details["ss"]:
        if any(f.suffix in {".png",".jpg",".gif",".html"} and f.name != "index.html" for f in Path(".").iterdir()):
            details["ss"] = True
            if "ss" in missing:
                missing.remove("ss")
    labels = {"A":"\u4e00\u53e5\u8bdd\u8bf4\u660e", "B":"\u5fbd\u7ae0", "q":"\u5feb\u901f\u5f00\u59cb/Usage",
             "e":"\u4ee3\u7801\u793a\u4f8b", "L":"LICENSE", "ss":"\u622a\u56fe/\u6f14\u793a",
             "cmp":"\u5bf9\u6bd4\u8bf4\u660e", "m":"\u7ef4\u62a4\u4eba", "G":"GitHub\u94fe\u63a5", "p":"\u95ee\u9898\u8bf4\u660e"}
    missing_named = [labels.get(m, m) for m in missing]
    score = 10 - len(missing)
    return score, missing_named, details

def print_report(name, score, missing, details):
    print()
    print("=" * 50)
    print("  README Discoverability Check —— " + name)
    print("=" * 50)
    print("  Score: %d/10" % score)
    if not missing:
        print("  All 10 signals present!")
    else:
        print("  Missing %d:" % len(missing))
        for m in missing:
            print("    " + m)
        print()
        print("  Tips:")
        for m in missing:
            if "\u5fbd\u7ae0" in m:
                print("    Add shields.io badges below title")
            elif "\u622a\u56fe" in m:
                print("    Add a screenshot or demo GIF")
            elif "GitHub" in m:
                print("    Add GitHub repo link at bottom")
            elif "\u5bf9\u6bd4" in m:
                print("    Add comparison with similar tools")
            elif "\u95ee\u9898" in m:
                print("    State what problem this solves")
            elif "\u4e00\u53e5\u8bdd" in m:
                print("    Add one-liner description in first paragraph")
            elif "Usage" in m or "\u5feb\u901f" in m:
                print("    Add Quick Start / Usage section")
            elif "\u793a\u4f8b" in m:
                print("    Add runnable command or code examples")
            elif "LICENSE" in m:
                print("    Create a LICENSE file")
            elif "\u7ef4\u62a4" in m:
                print("    Add maintainer/author info")
    print()

def main():
    args = sys.argv[1:]
    quiet = "--quiet" in args
    rp = None
    for i, a in enumerate(args):
        if a == "--readme" and i+1 < len(args):
            rp = args[i+1]
    d = Path.cwd()
    if rp:
        rf = Path(rp)
    else:
        rf = None
        for c in ["README.md", "Readme.md", "readme.md"]:
            p = d / c
            if p.exists():
                rf = p
                break
    if not rf or not rf.exists():
        print("No README found")
        sys.exit(1)
    text = rf.read_text(encoding="utf-8", errors="replace")
    hl = any(f.name == "LICENSE" for f in d.iterdir())
    score, missing, details = scan_readme(text, hl)
    if quiet:
        print(score)
    else:
        print_report(d.name, score, missing, details)

if __name__ == "__main__":
    main()
