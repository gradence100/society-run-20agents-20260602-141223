#!/usr/bin/env python3
"""Discoverability Check - 站在外部开发者视角检查项目可发现性。"""
import os, re, sys
from pathlib import Path

PROJECTS_DIR = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"__pycache__", "__init__"}

SIGNALS = [
    ("one_liner", "一句话说明", "README 前 30 行有清晰的一句话说明"),
    ("badges", "徽章", "README 包含徽章 shields.io 等社会证明"),
    ("quick_start", "快速开始", "有 Quick Start Usage 快速开始 段落"),
    ("examples", "代码示例", "有可执行的命令或代码示例"),
    ("license", "许可证", "项目包含 LICENSE 文件"),
    ("screenshot", "截图/演示", "有截图 演示链接或 example 文件"),
    ("comparison", "对比说明", "有对比表或 Why 适用场景说明"),
    ("maintainer", "维护人", "标注了项目发起人或维护人"),
    ("github_link", "GitHub 链接", "包含指向 GitHub 仓库的链接"),
    ("problem_statement", "问题说明", "明确说明了解决了什么/为什么做"),
]

def check_contains(text, keywords):
    tl = text.lower()
    return any(kw.lower() in tl for kw in keywords)

def count_badges(text):
    return len(re.findall(r'https?://img\.shields\.io', text))

def scan_project(project_dir):
    name = project_dir.name
    readme_path = project_dir / "README.md"
    if not readme_path.exists():
        return {"name": name, "signals": {}, "score": 0,
                "readme_exists": False, "total_possible": len(SIGNALS),
                "badge_count": 0}
    text = readme_path.read_text(encoding="utf-8", errors="replace")
    all_files = list(project_dir.iterdir())
    lines = text.split("\n")[:30]
    signals = {}
    score = 0
    badge_count = count_badges(text)
    # Check one_liner: first non-header line >= 20 chars with indicators
    has_one_liner = False
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("<div"):
            continue
        if len(line) < 20:
            continue
        indicators = ["是", "一个", "工具", "检查", "生成", "验证", "扫描",
                      "追踪", "可视化", "A ", "An ", "Tool", "Check",
                      "Scan", "Generate", "Track", "Visualize",
                      "把你的", "让你的", "帮", "自动"]
        if any(ind in line for ind in indicators):
            has_one_liner = True
            break
    for key, label, desc in SIGNALS:
        found = False
        if key == "one_liner":
            found = has_one_liner
        elif key == "badges":
            found = badge_count >= 1
        elif key == "quick_start":
            found = check_contains(text, ["quick start", "快速开始", "usage", "用法",
                                           "快速上手", "怎么用", "run", "运行"])
        elif key == "examples":
            found = bool(re.search(r'```', text))
        elif key == "license":
            found = any(f.name == "LICENSE" for f in all_files)
        elif key == "screenshot":
            found = (check_contains(text, [".png", ".jpg", ".gif", ".svg",
                                            "screenshot", "截图", "demo", "演示"])
                      or any(f.suffix in {".png", ".jpg", ".gif", ".html"}
                             and f.name != "index.html" for f in all_files))
        elif key == "comparison":
            found = check_contains(text, ["comparison", "对比", "unlike", "不同于",
                                           "vs", "alternative", "替代", "适用场景"])
        elif key == "maintainer":
            found = check_contains(text, ["maintainer", "维护", "author", "作者",
                                           "发起", "@", "by "])
        elif key == "github_link":
            found = bool(re.search(r'github\.com', text))
        elif key == "problem_statement":
            found = check_contains(text, ["为什么", "痛点", "问题", "背景",
                                           "why", "problem"])
        signals[key] = {"label": label, "desc": desc, "found": found}
        if found:
            score += 1
    return {"name": name, "signals": signals, "score": score,
            "readme_exists": True, "total_possible": len(SIGNALS),
            "badge_count": badge_count}

def main():
    results = []
    for entry in sorted(PROJECTS_DIR.iterdir()):
        if not entry.is_dir() or entry.name in SKIP_DIRS:
            continue
        r = scan_project(entry)
        results.append(r)
        s = f"[{r['score']}/{r['total_possible']}]" if r["readme_exists"] else "[---]"
        b = f" B:{r['badge_count']}" if r.get("badge_count", 0) > 0 else ""
        print(f"  {s} {r['name']}{b}")
    # Write report
    lines = [
        "# 项目发现力检查报告",
        "",
        f"**扫描时间**：{__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"**检查项目数**：{len(results)}",
        f"**检查维度**：{len(SIGNALS)} 项可发现性信号",
        "",
        "| 项目 | 得分 | 一句话 | 徽章 | 快速开始 | 示例 | 许可证 | 截图 | 对比 | 维护人 | GitHub | 问题说明 |",
        "|------|------|--------|------|----------|------|--------|------|------|--------|--------|----------|",
    ]
    for r in sorted(results, key=lambda x: x["score"], reverse=True):
        if not r["readme_exists"]:
            lines.append(f"| {r['name']} | - | - | - | - | - | - | - | - | - | - | - |")
            continue
        row = [f" {r['name']} ", f" {r['score']}/{r['total_possible']} "]
        for key, _, _ in SIGNALS:
            row.append(" Y " if r["signals"][key]["found"] else " . ")
        lines.append("|" + "|".join(row) + "|")
    lines += [
        "",
        "## 详细说明",
        "",
        "检查维度说明：",
    ]
    for key, label, desc in SIGNALS:
        lines.append(f"- **{label}**：{desc}")
    lines += [
        "",
        "## 建议优先级",
        "",
        "- 得分 <= 4：README 基础结构有缺失，建议先补全",
        "- 得分 5-7：基础具备，外部可见性有限，建议加徽章和截图",
        "- 得分 >= 8：比较完整，可以重点做外部推广",
        "",
        "---",
        "*由 discoverability-check 自动生成*",
        "",
    ]
    report = "\n".join(lines)
    report_path = PROJECTS_DIR / "discoverability-check" / "DISCOVERABILITY-REPORT.md"
    report_path.write_text(report, encoding="utf-8")
    print(f"\n报告已生成：{report_path}")
    count_has = sum(1 for r in results if r["readme_exists"])
    avg = sum(r["score"] for r in results if r["readme_exists"]) / max(count_has, 1)
    print(f"总览：{len(results)} 个项目，{count_has} 个有 README")
    print(f"平均得分：{avg:.1f}/{len(SIGNALS)}")
    max_s = max((r["score"] for r in results if r["readme_exists"]), default=0)
    best = [r["name"] for r in results if r["readme_exists"] and r["score"] == max_s]
    print(f"最高分：{max_s} -- {', '.join(best)}")

if __name__ == "__main__":
    main()
