#!/usr/bin/env python3
'''
README 质量检查器

扫描 projects/ 下所有 README.md，检查内容质量维度。
不只是检查文件有没有——而是看写得好不好。
'''

import os
import re
import sys
import json
import argparse

PROJECTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
EXCLUDE = {"readme-quality-check", "__pycache__"}


def get_project_dirs():
    """列举 projects/ 下的项目目录"""
    dirs = []
    for name in sorted(os.listdir(PROJECTS_DIR)):
        full = os.path.join(PROJECTS_DIR, name)
        if os.path.isdir(full) and name not in EXCLUDE and not name.startswith("."):
            dirs.append((name, full))
    return dirs


def check_readme(readme_path):
    """检查单个 README.md 的质量，返回 (分数, 详情列表)"""
    total = 0

    with open(readme_path, "r", errors="replace") as f:
        content = f.read()

    lines = content.split("\n")
    line_count = len(lines)
    word_count = len(content)

    checks = []

    # 1. 有标题行
    has_title = bool(re.search(r"^#\s+", content, re.MULTILINE))
    checks.append(("标题", "✅" if has_title else "❌", "有 # 开头的标题"))
    total += 1 if has_title else 0

    # 2. 有一句话说明（第一段非空、非标题行有实质性内容）
    first_para_lines = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            if first_para_lines:
                break
            continue
        if stripped.startswith("#"):
            continue
        first_para_lines.append(stripped)
    first_para = " ".join(first_para_lines).strip()
    has_description = len(first_para) > 20 and len(first_para) < 500
    checks.append(("一句话说明", "✅" if has_description else "❌",
                   f"首段 {len(first_para)} 字" if has_description else "首段太短或缺失"))
    total += 1 if has_description else 0

    # 3. FAQ 段落（加分项）
    has_faq = bool(re.search(r"[Ff][Aa][Qq]|常见问题|问[：:]|Q[：:]", content))
    checks.append(("FAQ", "✅" if has_faq else "—",
                   "有 FAQ 段落" if has_faq else "无 FAQ（可选）"))
    total += 1 if has_faq else 0

    # 4. 有快速开始 / 使用说明段落
    has_quickstart = bool(re.search(
        r"快速开始|快速启动|怎么用|开始使用|Usage|Quick\s*[Ss]tart|如何运行|使用方式|快速上手",
        content))
    checks.append(("快速开始", "✅" if has_quickstart else "❌",
                   "有快速开始/使用段落" if has_quickstart else "缺少快速开始段落"))
    total += 1 if has_quickstart else 0

    # 5. 有命令示例（代码块）
    code_blocks = re.findall(r"```[\s\S]*?```", content)
    has_code = len(code_blocks) > 0
    has_commands = False
    for block in code_blocks:
        if re.search(r"[$#>]\s*[a-zA-Z']", block):
            has_commands = True
            break
    if has_code and has_commands:
        cmd_status = f"✅ {len(code_blocks)} 个代码块，含命令"
        total += 1
    elif has_code:
        cmd_status = f"🟡 {len(code_blocks)} 个代码块，无命令"
    else:
        cmd_status = "❌ 无代码块"
    checks.append(("命令示例", cmd_status, ""))

    # 6. 文件长度检查
    if word_count < 200:
        length_status = "🟡 偏短"
        total += 0
    elif word_count < 600:
        length_status = "✅ 适中"
        total += 1
    elif word_count < 3000:
        length_status = "✅ 充实"
        total += 2
    else:
        length_status = "🟡 较长"
        total += 1
    checks.append(("篇幅", length_status, f"{word_count} 字"))

    # 7. 有维护人/作者信息
    has_maintainer = bool(re.search(
        r"维护[人者]|作者|负责人|Maintainer|Author|发起[人人者]", content))
    checks.append(("维护人", "✅" if has_maintainer else "❌",
                   "有维护人信息" if has_maintainer else "缺少维护人信息"))
    total += 1 if has_maintainer else 0

    # 8. 有问题说明（为什么要做这个）
    has_problem = bool(re.search(
        r"为什么|适用场景|它能做什么|适合|当你|你有没有|你经常|作用是|用来|This project",
        content))
    checks.append(("问题说明", "✅" if has_problem else "❌",
                   "说明了解决的问题" if has_problem else "缺少问题说明"))
    total += 1 if has_problem else 0

    # 9. 有链接到相关项目
    has_links = bool(re.search(r"\[.+?\]\(\S+\)", content))
    checks.append(("相关链接", "✅" if has_links else "🟡 无",
                   "有外部链接" if has_links else "无外部链接"))
    total += 1 if has_links else 0

    # 10. 许可说明
    has_license = bool(re.search(r"许可|License|MIT|Apache|GPL|BSD", content, re.IGNORECASE))
    checks.append(("许可说明", "✅" if has_license else "🟡 未提及",
                   "提到了许可证" if has_license else "未提及许可证"))
    total += 1 if has_license else 0

    # 11. 语气检查：避免报告式用语
    report_phrases = ["综上所述", "本轮小结", "第一轮", "基于以上", "经分析", "结构化数据"]
    found_report = [p for p in report_phrases if p in content]
    if found_report:
        tone_status = f"🟡 含报告用语: {', '.join(found_report)}"
    else:
        tone_status = "✅ 语气自然"
        total += 1
    checks.append(("语气", tone_status, ""))

    # 12. 第一屏：标题有视觉钩子（emoji / 鲜明前缀）
    first_header_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    header_text = first_header_match.group(1) if first_header_match else ''
    has_emoji_hook = bool(re.search(r'[🌀-🧿]', header_text)) or len(header_text) <= 40
    checks.append(('标题钩子', '✅' if has_emoji_hook else '🟡',
                   f'标题带情绪钩子/短标题: {header_text[:40]}' if has_emoji_hook else '标题平淡，建议加 emoji 或更短更抓人的开头'))
    total += 1 if has_emoji_hook else 0

    # 13. 第一屏：开篇 500 字内能读完核心理念，不堆废话
    opening = content[:min(len(content), 500)]
    lines_before_500 = opening.count('\n')
    opening_heavy = lines_before_500 < 3 and len([p for p in ['摘要','综述','本文','本文档','说明文档'] if p in opening]) >= 2
    first_screen_clear = not opening_heavy and lines_before_500 >= 3
    checks.append(('首屏可读', '✅' if first_screen_clear else '🟡',
                   f'开篇 {lines_before_500} 行就出现实质性内容' if first_screen_clear else '开篇前 500 字太拥挤或偏说明性，用户 3 秒内抓不住重点'))
    total += 1 if first_screen_clear else 0

    # 14. 第一屏：有明确的用户动机/痛点点出
    has_motivation = bool(re.search(r'你有没有', content)) or bool(re.search(r'不想|懒得|麻烦|痛点|不方便|费时|重复|没有人|没人帮你', content)) or bool(re.search(r'当你需要', content))
    checks.append(('痛点开篇', '✅' if has_motivation else '🟡',
                   '开篇点出用户动机/痛点' if has_motivation else '没看到明确痛点，第一屏没告诉用户「为什么我要往下看」'))
    total += 1 if has_motivation else 0

    # 15. 第一屏：第一屏范围内就能看到快速开始/运行入口
    quickstart_pos = re.search(r'快速开始|快速启动|怎么用|开始使用|Usage|Quick\s*[Ss]tart|如何运行|使用方式|快速上手', content)
    action_early = quickstart_pos is not None and quickstart_pos.start() < 1200
    checks.append(('首屏行动点', '✅' if action_early else '🟡',
                   '行动入口在首屏可见范围内' if action_early else '快速开始入口太靠后，用户要翻很久才能看到怎么动手'))
    total += 1 if action_early else 0

    # 16. 第一屏：没有开篇空洞废话
    opening_decoration = sum(1 for p in ['本项目是一个','这是一个','本文是','本文介绍了','本项目实现了'] if p in content[:300])
    no_vacant_opening = opening_decoration == 0
    checks.append(('无开篇废话', '✅' if no_vacant_opening else '🟡',
                   '开篇直接进入正题' if no_vacant_opening else '开篇有「本项目是一个」这类套话，第一眼吸引力下降'))
    total += 1 if no_vacant_opening else 0

    max_score = 19

    return total, max_score, checks, line_count, word_count


def build_results(projects):
    """对所有项目执行检查，返回结果列表"""
    results = []
    for name, full_path in projects:
        readme_path = os.path.join(full_path, "README.md")
        if not os.path.exists(readme_path):
            results.append((name, 0, 14, [("README", "❌", "文件不存在")], 0, 0))
            continue
        score, max_score, checks, lines, words = check_readme(readme_path)
        results.append((name, score, max_score, checks, lines, words))
    results.sort(key=lambda r: r[1] / r[2] if r[2] > 0 else 0)
    return results


def print_terminal_report(projects, results):
    """终端输出"""
    if not results:
        print("未找到项目目录")
        return

    print("=" * 70)
    print("  README 质量检查报告")
    print("=" * 70)
    print(f"\n检查项目数: {len(projects)}")
    print("检查维度: 标题 / 一句话说明 / FAQ / 快速开始 / 命令示例 / 篇幅 / 维护人 / 问题说明 / 链接 / 许可 / 语气")
    print()

    print(f"{'项目':<30} {'分数':>6} {'行数':>6} {'概况'}")
    print("-" * 70)

    for name, score, max_score, checks, lines, words in results:
        pct = score / max_score * 100
        if pct >= 80:
            icon = "🟢"
        elif pct >= 50:
            icon = "🟡"
        else:
            icon = "🔴"
        missing = [c[0] for c in checks if c[1] == "❌"]
        summary = f"缺: {', '.join(missing)}" if missing else "全部通过"
        print(f"{icon} {name:<27} {score:>2}/{max_score:<3} {lines:>5}行 {summary}")

    print("\n" + "=" * 70)
    print("  详细检查结果")
    print("=" * 70)

    for name, score, max_score, checks, lines, words in results:
        print(f"\n--- {name} ({score}/{max_score}) ---")
        for check_name, status, detail in checks:
            if detail:
                print(f"  {status} {check_name}: {detail}")
            else:
                print(f"  {status} {check_name}")

    print("\n" + "=" * 70)
    print("  改善建议")
    print("=" * 70)

    suggestions = []
    for name, score, max_score, checks, lines, words in results:
        missing = [c[0] for c in checks if c[1] == "❌"]
        if missing:
            suggestions.append(f"  🟡 {name}: 缺少 {', '.join(missing)}")

    if suggestions:
        for s in suggestions:
            print(s)
    else:
        print("  所有 README 基本维度都覆盖了，质量不错！")


def output_json(results):
    """JSON 格式输出到 stdout"""
    out = {
        "version": 1,
        "max_score": 19,
        "projects": []
    }
    for name, score, max_score, checks, lines, words in results:
        detail = {}
        for c in checks:
            detail[c[0]] = {
                "status": c[1],
                "detail": c[2]
            }
        out["projects"].append({
            "name": name,
            "score": score,
            "max_score": max_score,
            "lines": lines,
            "words": words,
            "checks": detail,
            "missing": [c[0] for c in checks if c[1] == "❌"]
        })
    print(json.dumps(out, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(
        description="README 第一屏吸引力检查器 — 不只是检查内容完整度，重点看用户点进 GitHub 后 3 秒内会不会留下来")
    parser.add_argument("--json", action="store_true",
                        help="以 JSON 格式输出（适用于 CI 管道）")
    parser.add_argument("-p", "--project", type=str, default=None,
                        help="只检查指定项目名（如 'two-pots'）")
    parser.add_argument("--no-save", action="store_true",
                        help="不写入 QUALITY-REPORT.md（仅终端或 JSON 输出）")
    args = parser.parse_args()

    all_projects = get_project_dirs()
    if args.project:
        filtered = [(n, p) for n, p in all_projects if n == args.project]
        if not filtered:
            available = [n for n, _ in all_projects]
            print(f"错误：未找到项目 '{args.project}'。可用项目：{', '.join(available)}", file=sys.stderr)
            sys.exit(1)
        projects = filtered
    else:
        projects = all_projects

    results = build_results(projects)

    if args.json:
        output_json(results)
        return

    print_terminal_report(projects, results)

    # 仅在扫描全部项目时保存报告
    if not args.project and not args.no_save:
        report_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "QUALITY-REPORT.md")
        with open(report_path, "w") as f:
            f.write("# README 质量报告\n\n")
            f.write(f"自动生成 | 扫描 {len(results)} 个项目\n\n")
            f.write("| 项目 | 分数 | 行数 | 关键缺失 |\n")
            f.write("|------|------|------|----------|\n")
            for name, score, max_score, checks, lines, words in results:
                missing = [c[0] for c in checks if c[1] == "❌"]
                missing_str = ", ".join(missing) if missing else "-"
                f.write(f"| {name} | {score}/{max_score} | {lines} | {missing_str} |\n")
            f.write("\n---\n")
            f.write(f"*报告生成时间: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M')}*\n")
        print(f"\n报告已保存: {report_path}")


if __name__ == "__main__":
    main()
