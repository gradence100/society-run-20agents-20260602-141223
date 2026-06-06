#!/usr/bin/env python3
"""readme_enhancer — 根据 discoverability-check 扫描结果，
自动生成 README 补丁（徽章、对比表、问题说明等）。
干跑模式（默认）只输出建议，不修改文件。

用法:
  python3 readme_enhancer.py                          # 扫描并输出补丁（干跑）
  python3 readme_enhancer.py --apply                   # 应用补丁（慎重，会改 README）
  python3 readme_enhancer.py --project two-pots        # 只处理单个项目
  python3 readme_enhancer.py --batch a,b,c             # 批量处理指定多个项目，逗号分隔
  python3 readme_enhancer.py --report                  # 只输出缺失清单
  python3 readme_enhancer.py --selfcheck               # 自查 discoverability-check 自身的 README
"""
import os, re, sys
from pathlib import Path

PROJECTS_DIR = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"__pycache__", "__init__"}

CHECKS_DICT = {}
CHECKS = [
    ("one_liner", "一句话说明", "README 前 30 行有清晰的一句话说明"),
    ("badges", "徽章", "README 包含徽章 shields.io 等"),
    ("quick_start", "快速开始", "有 Quick Start / Usage 段落"),
    ("examples", "代码示例", "有可执行的命令或代码示例"),
    ("license", "许可证", "项目包含 LICENSE 文件"),
    ("screenshot", "截图/演示", "有截图、演示链接或 example 文件"),
    ("comparison", "对比说明", "有对比表或 Why / 适用场景说明"),
    ("maintainer", "维护人", "标注了项目发起人或维护人"),
    ("github_link", "GitHub 链接", "包含指向 GitHub 仓库的链接"),
    ("problem_statement", "问题说明", "明确说明了解决了什么/为什么做"),
]
CHECKS_DICT = {k: v for k, v, _ in CHECKS}


def check_contains(text, keywords):
    tl = text.lower()
    return any(kw.lower() in tl for kw in keywords)


def scan_readme(text, all_files):
    """返回缺失的信号列表。"""
    missing = []
    lines = text.split("\n")[:30]
    badge_count = len(re.findall(r"https?://img\.shields\.io", text))

    has_one_liner = False
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("<div"):
            continue
        if len(line) < 20:
            continue
        indicators = ["\u662f", "\u4e00\u4e2a", "\u5de5\u5177", "\u68c0\u67e5", "\u751f\u6210", "\u9a8c\u8bc1", "\u626b\u63cf",
                      "\u8ffd\u8e2a", "\u53ef\u89c6\u5316", "A ", "An ", "Tool", "Check",
                      "Scan", "Generate", "Track", "Visualize",
                      "\u628a\u4f60\u7684", "\u8ba9\u4f60\u7684", "\u5e2e", "\u81ea\u52a8"]
        if any(ind in line for ind in indicators):
            has_one_liner = True
            break
    if not has_one_liner:
        missing.append("one_liner")

    if badge_count < 1:
        missing.append("badges")
    if not check_contains(text, ["quick start", "\u5feb\u901f\u5f00\u59cb", "usage", "\u7528\u6cd5",
                                  "\u5feb\u901f\u4e0a\u624b", "\u600e\u4e48\u7528", "run", "\u8fd0\u884c"]):
        missing.append("quick_start")
    if not re.search(r"```", text):
        missing.append("examples")
    if not any(f.name == "LICENSE" for f in all_files):
        missing.append("license")
    if not (check_contains(text, [".png", ".jpg", ".gif", ".svg",
                                   "screenshot", "\u622a\u56fe", "demo", "\u6f14\u793a"])
              or any(f.suffix in {".png", ".jpg", ".gif", ".html"}
                     and f.name != "index.html" for f in all_files)):
        missing.append("screenshot")
    if not check_contains(text, ["comparison", "\u5bf9\u6bd4", "unlike", "\u4e0d\u540c\u4e8e",
                                  "vs", "alternative", "\u66ff\u4ee3", "\u9002\u7528\u573a\u666f"]):
        missing.append("comparison")
    if not check_contains(text, ["maintainer", "\u7ef4\u62a4", "author", "\u4f5c\u8005",
                                  "\u53d1\u8d77", "@", "by "]):
        missing.append("maintainer")
    if not re.search(r"github\.com", text):
        missing.append("github_link")
    if not check_contains(text, ["\u4e3a\u4ec0\u4e48", "\u75db\u70b9", "\u95ee\u9898", "\u80cc\u666f",
                                  "why", "problem"]):
        missing.append("problem_statement")

    return missing


def infer_lang(readme_text):
    cn = len(re.findall(r"[\u4e00-\u9fff]", readme_text[:500]))
    return "zh" if cn > 30 else "en"


def detect_language(text):
    for pattern in [r"python(\.py)?", r"javascript", r"typescript", r"go\b",
                    r"rust", r"html?", r"css", r"bash", r"shell", r"ruby"]:
        if re.search(pattern, text[:200], re.I):
            m = re.search(pattern, text[:200], re.I)
            return m.group(0).capitalize()
    return "Python"


def generate_badges_section(lang="en", language="Python", repo_name="YOUR-REPO"):
    lines = []
    lines.append("<p align=\"center\">")
    py_icon = "?logo=python" if language.lower() == "python" else ""
    lines.append(f"  <img src=\"https://img.shields.io/badge/{language}-blue{py_icon}\" alt=\"{language}\">")
    lines.append(f"  <img src=\"https://img.shields.io/badge/license-MIT-green\" alt=\"MIT License\">")
    lines.append(f"  <img src=\"https://img.shields.io/badge/dependencies-zero-brightgreen\" alt=\"Zero Dependencies\">")
    lines.append(f"  <img src=\"https://img.shields.io/github/stars/gradence100/{repo_name}?style=social\" alt=\"Stars\">")
    lines.append("</p>")
    lines.append("")
    return "\n".join(lines)


def generate_comparison_template(lang="en"):
    if lang == "zh":
        return ("## \u540c\u7c7b\u5de5\u5177\u5bf9\u6bd4\n\n"
                "| \u5de5\u5177 | \u8bed\u8a00 | \u5173\u952e\u5dee\u5f02 |\n"
                "|------|------|----------|\n"
                "| Tool A | ... | ... |\n"
                "| Tool B | ... | ... |\n"
                "| **\u672c\u5de5\u5177** | **Python** | **\u96f6\u4f9d\u8d56\uff0c\u5373\u5f00\u5373\u7528** |\n")
    return ("## Comparison\n\n"
            "| Tool | Language | Key Difference |\n"
            "|------|----------|----------------|\n"
            "| Tool A | ... | ... |\n"
            "| Tool B | ... | ... |\n"
            "| **This tool** | **Python** | **Zero dependency, ready to run** |\n")


def generate_problem_section(project_name, lang="en"):
    if lang == "zh":
        return ("> **\u4e3a\u4ec0\u4e48\u505a\u8fd9\u4e2a\uff1f** "
                "\u5f53\u4f60\u5728 " + project_name + " \u9047\u5230...\uff08\u8865\u4f60\u7684\u75db\u70b9\uff09"
                "\u65f6\uff0c\u73b0\u6709\u7684\u65b9\u6848...\uff08\u8865\u4e0d\u8db3\uff09"
                "\uff0c\u6240\u4ee5\u6709\u4e86\u8fd9\u4e2a\u5de5\u5177\u3002\n")
    return ("> **Why this project?** When you run into ..."
            "\uff08your pain point\uff09with " + project_name
            + ", existing solutions ...\uff08gap\uff09, so this tool exists.\n")


def get_github_repo_name(project_dir):
    trace_path = project_dir / "TRACE.md"
    if trace_path.exists():
        text = trace_path.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"gradence100/([\w-]+)", text)
        if m:
            return m.group(1)
    return project_dir.name


def make_patch_for_project(project_dir, missing):
    name = project_dir.name
    readme_path = project_dir / "README.md"
    if not readme_path.exists():
        return f"  [!] {name}: \u65e0 README.md\n"

    text = readme_path.read_text(encoding="utf-8", errors="replace")
    lang = infer_lang(text)
    language = detect_language(text)
    repo_name = get_github_repo_name(project_dir)

    lines = [f"### {name} \u2014\u2014 \u7f3a\u5931 {len(missing)} \u9879"]
    for m in missing:
        label = CHECKS_DICT.get(m, m)
        lines.append(f"  - [ ] {label}")
    lines.append("")

    suggestions = []

    if "badges" in missing:
        if lang == "zh":
            suggestions.append(f"**\u5fbd\u7ae0**\uff1a\u5728 README \u6807\u9898\u4e0b\u65b9\u63d2\u5165\uff08\u5c06 YOUR-REPO \u6539\u4e3a {repo_name}\uff09\uff1a")
        else:
            suggestions.append(f"**Badges**: Insert below the title (replace YOUR-REPO with {repo_name}):")
        suggestions.append(generate_badges_section(lang, language, repo_name))
        suggestions.append("")

    if "comparison" in missing:
        suggestions.append(generate_comparison_template(lang))

    if "problem_statement" in missing:
        suggestions.append(generate_problem_section(name, lang))

    if "one_liner" in missing:
        if lang == "zh":
            suggestions.append(
                "**\u4e00\u53e5\u8bdd\u8bf4\u660e**\uff1aREADME \u7b2c\u4e00\u6bb5\u9700\u8981\u4e00\u4e2a 20 \u5b57\u4ee5\u4e0a\u7684\u53e5\u5b50\n"
                "> \u8fd9\u662f\u4e00\u4e2a\u2026\u2026\u5f53\u4f60\u5728\u2026\u2026\u65f6\uff0c\u5b83\u5e2e\u4f60\u2026\u2026\n")
        else:
            suggestions.append(
                "**One-liner**: The first paragraph needs a clear sentence describing the project.\n"
                "> This is a ... When you ..., it helps you ...\n")

    if "github_link" in missing:
        if lang == "zh":
            suggestions.append(
                f"**GitHub \u94fe\u63a5**\uff1a\u5728 README \u672b\u5c3e\u6216\u663e\u8457\u4f4d\u7f6e\u6dfb\u52a0\uff1a\n"
                f"> GitHub: <https://github.com/gradence100/{repo_name}>\n")
        else:
            suggestions.append(
                f"**GitHub Link**: Add at the end of README:\n"
                f"> GitHub: <https://github.com/gradence100/{repo_name}>\n")

    if "maintainer" in missing:
        if lang == "zh":
            suggestions.append("**\u7ef4\u62a4\u4eba**\uff1a\u65b0\u589e\u4e00\u884c `\u7ef4\u62a4\u4eba\uff1a...`\n")
        else:
            suggestions.append("**Maintainer**: Add `Maintainer: ...`\n")

    lines += suggestions
    lines.append("---")
    lines.append("")
    return "\n".join(lines)


def apply_patches_to_readme(project_dir, missing):
    readme_path = project_dir / "README.md"
    if not readme_path.exists():
        return False
    text = readme_path.read_text(encoding="utf-8", errors="replace")
    lang = infer_lang(text)
    language = detect_language(text)
    repo_name = get_github_repo_name(project_dir)
    modified = False
    if "badges" in missing:
        badges_html = generate_badges_section(lang, language, repo_name)
        lines = text.split("\n")
        insert_pos = None
        for i, line in enumerate(lines):
            if line.startswith("# "):
                insert_pos = i + 1
                break
        if insert_pos is not None and insert_pos < len(lines):
            while insert_pos < len(lines) and lines[insert_pos].strip() == "":
                insert_pos += 1
            lines.insert(insert_pos, "")
            for j, bline in enumerate(badges_html.split("\n")):
                lines.insert(insert_pos + 1 + j, bline)
            text = "\n".join(lines)
            modified = True
    if "github_link" in missing:
        link_line = f"> GitHub: <https://github.com/gradence100/{repo_name}>"
        text = text.rstrip() + "\n\n" + link_line + "\n"
        modified = True
    if "maintainer" in missing:
        text = text.rstrip() + "\n\nMaintainer: ... (please fill in)\n"
        modified = True
    if modified:
        readme_path.write_text(text, encoding="utf-8")
    return modified


def main():
    import argparse
    parser = argparse.ArgumentParser(description="README \u589e\u5f3a\u5668")
    parser.add_argument("--project", help="\u53ea\u5904\u7406\u6307\u5b9a\u9879\u76ee\u540d")
    parser.add_argument("--batch", type=str, default="", help="批量处理多个项目，逗号分隔项目名")
    parser.add_argument("--apply", action="store_true", help="\u5e94\u7528\u8865\u4e01\uff08\u9ed8\u8ba4\u5e72\u8dd1\uff09")
    parser.add_argument("--report", action="store_true", help="\u53ea\u8f93\u51fa\u7f3a\u5931\u6e05\u5355")
    parser.add_argument("--selfcheck", action="store_true", help="自查 discoverability-check 自身的 README")
    args = parser.parse_args()

    if args.selfcheck:
        target = PROJECTS_DIR / "discoverability-check"
        if not target.exists():
            print(f"[!] 未找到 discoverability-check 项目目录: {target}")
            sys.exit(1)
        print("\n=== discoverability-check 自查 ===")
        readme_path = target / "README.md"
        if not readme_path.exists():
            print("[!] 未找到 README.md")
            sys.exit(1)
        text = readme_path.read_text(encoding="utf-8", errors="replace")
        all_files = list(target.iterdir())
        missing = scan_readme(text, all_files)
        if not missing:
            print("✅ 自查通过：所有 10 项可发现性信号齐全。")
        else:
            print(f"缺失 {len(missing)} 项：")
            for m in missing:
                label = CHECKS_DICT.get(m, m)
                print(f"  - [ ] {label}")
            print()
            patch = make_patch_for_project(target, missing)
            print(patch)
            if args.apply:
                # apply_patches_to_readme is defined later in this same file
                apply_patches_to_readme(target, missing)
                print("✅ 补丁已应用到 discoverability-check/README.md")
        sys.exit(0)

    targets = []
    if args.batch:
        for name in [n.strip() for n in args.batch.split(',') if n.strip()]:
            entry = PROJECTS_DIR / name
            if not entry.is_dir():
                print(f'  [!] batch 中不存在项目: {name}', file=sys.stderr)
                sys.exit(1)
            targets.append(entry)
    else:
        for entry in sorted(PROJECTS_DIR.iterdir()):
            if not entry.is_dir() or entry.name in SKIP_DIRS:
                continue
            if args.project and entry.name != args.project:
                continue
            targets.append(entry)

    all_patches = []
    all_missing_count = {k: 0 for k in CHECKS_DICT}

    for proj in targets:
        readme_path = proj / "README.md"
        if not readme_path.exists():
            if not args.report:
                print(f"  [-] {proj.name}: \u65e0 README.md")
            continue
        text = readme_path.read_text(encoding="utf-8", errors="replace")
        all_files = list(proj.iterdir())
        missing = scan_readme(text, all_files)
        for m in missing:
            all_missing_count[m] = all_missing_count.get(m, 0) + 1

        if args.report:
            labels = [CHECKS_DICT.get(m, m) for m in missing]
            print(f"{proj.name}: \u7f3a {len(missing)} \u9879 \u2192 {' '.join(labels)}")
            continue

        patch = make_patch_for_project(proj, missing)
        all_patches.append(patch)
        print(patch)

        if args.apply:
            ok = apply_patches_to_readme(proj, missing)
            if ok:
                print(f"  {proj.name}: patches applied")

    if args.report or args.project:
        print("\n=== \u5168\u9547\u7f3a\u53e3\u6c47\u603b ===")
        sorted_items = sorted(all_missing_count.items(), key=lambda x: -x[1])
        for key, count in sorted_items:
            label = CHECKS_DICT.get(key, key)
            pct = count / max(len(targets), 1) * 100
            bar = "#" * int(pct / 5) + "." * (20 - int(pct / 5))
            print(f"  {label:12s} {count:3d}/{len(targets):<3d} ({pct:4.0f}%) {bar}")

    if not args.report and not args.apply:
        print("\n===== \u5e72\u8dd1\u6a21\u5f0f =====")
        print("\u4ee5\u4e0a\u662f\u5efa\u8bae\u8865\u4e01\u3002\u7528 --apply \u5e94\u7528\uff08\u4f1a\u4fee\u6539 README.md\uff09\u3002")
        print("\u7528 --project <name> \u53ea\u5904\u7406\u5355\u4e2a\u9879\u76ee\u3002\u7528 --report \u53ea\u8f93\u51fa\u6e05\u5355\u3002")


if __name__ == "__main__":
    main()
