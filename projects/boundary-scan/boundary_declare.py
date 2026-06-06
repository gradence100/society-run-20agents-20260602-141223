#!/usr/bin/env python3
"""
boundary-declare: 边界声明完整性检查器

检查项目文档（README.md, TRACE.md, VERIFICATION-REPORT.md）中是否
诚实地说明了边界条件、已知限制、失败模式等关键信息。

提醒项目不要只展示成功路径——用户需要知道「什么情况下会出问题」。

用法:
  python3 boundary_declare.py                        # 扫描当前目录
  python3 boundary_declare.py ../my-project           # 扫描指定项目
  python3 boundary_declare.py --batch ../..           # 批量扫描
  python3 boundary_declare.py --json                  # JSON 输出
  python3 boundary_declare.py --ci                    # CI 模式
  python3 boundary_declare.py --batch ../.. --report report.md  # 批量扫描并输出报告文件
"""

from datetime import datetime
import os
import sys
import json

# 检查类别：每个类别包含中英文关键词
BOUNDARY_CATEGORIES = [
    {
        "id": "known_limitations",
        "name": "已知限制",
        "weight": "high",
        "hint": "说明项目在什么情况下不工作或表现不佳",
        "keywords": [
            "已知限制", "局限性", "限制", "约束",
            "不能", "不支持", "不适用", "无法处理",
            "暂不支持", "目前不支持",
            "known limitation", "limitation", "constraint",
            "not support", "not handle", "not yet supported",
            "does not", "cannot", "only works",
        ],
    },
    {
        "id": "edge_cases",
        "name": "边界条件",
        "weight": "high",
        "hint": "处理空值、极值、异常输入等边缘情况",
        "keywords": [
            "边界条件", "边界值", "边缘情况", "异常输入",
            "空值", "空输入", "极端", "最大值", "最小值",
            "特殊情况", "特殊输入",
            "edge case", "boundary", "boundary condition",
            "empty input", "null input", "extreme",
            "maximum", "minimum", "corner case",
        ],
    },
    {
        "id": "failure_modes",
        "name": "失败模式",
        "weight": "high",
        "hint": "说明项目可能出现的失败情况和错误处理方式",
        "keywords": [
            "失败", "失败模式", "出错", "崩溃", "异常",
            "错误", "故障", "报错", "抛异常",
            "failure", "fail", "crash", "error",
            "exception", "bug", "issue", "break",
            "error handling", "what could go wrong",
        ],
    },
    {
        "id": "not_for",
        "name": "不适用场景",
        "weight": "high",
        "hint": "明确说明不应该使用此项目的场景",
        "keywords": [
            "不适用", "不适合", "不要用", "谨慎使用",
            "避免", "不是为", "不建议", "注意",
            "not suitable", "not for", "avoid",
            "don't use", "not recommended", "beware",
            "caution", "warning", "do not use",
        ],
    },
    {
        "id": "known_issues",
        "name": "已知问题",
        "weight": "high",
        "hint": "记录当前已知但尚未解决的问题",
        "keywords": [
            "已知问题", "待修复", "已知缺陷", "未解决",
            "待办", "未完成", "遗留问题",
            "known issue", "known bug", "open issue",
            "todo", "not yet fixed", "work in progress",
            "outstanding", "to do", "not implemented",
        ],
    },
    {
        "id": "error_handling",
        "name": "错误处理",
        "weight": "medium",
        "hint": "说明错误发生时如何捕获、报告和恢复",
        "keywords": [
            "错误处理", "错误码", "异常处理", "错误信息",
            "try", "catch", "异常类型", "错误提示",
            "error handling", "error code", "exception handling",
            "catch", "raise", "error message",
            "error output", "stderr",
        ],
    },
    {
        "id": "compatibility",
        "name": "兼容性",
        "weight": "medium",
        "hint": "说明运行环境和版本要求",
        "keywords": [
            "兼容", "版本", "Python", "浏览器",
            "环境", "平台", "系统要求", "依赖",
            "运行环境", "测试环境",
            "compatible", "compatibility", "version",
            "requirement", "platform", "environment",
            "depend", "browser support", "tested on",
        ],
    },
    {
        "id": "requirements",
        "name": "依赖与要求",
        "weight": "medium",
        "hint": "说明运行所需的依赖和环境前置条件",
        "keywords": [
            "依赖", "安装", "环境要求", "前置",
            "需要", "必备", "前提", "准备工作",
            "dependency", "prerequisite", "requirement",
            "need", "install", "setup", "before you start",
            "required",
        ],
    },
    {
        "id": "exit_codes",
        "name": "退出码",
        "weight": "low",
        "hint": "CLI 工具的退出码含义说明",
        "keywords": [
            "退出码", "退出代码", "返回值", "返回码",
            "exit code", "exit status", "return code",
            "return value", "non-zero",
        ],
    },
    {
        "id": "recovery",
        "name": "恢复与回滚",
        "weight": "low",
        "hint": "说明操作失败后如何恢复或回滚",
        "keywords": [
            "恢复", "回滚", "备份", "撤回", "撤销",
            "重置", "复原",
            "recover", "rollback", "backup", "undo",
            "reset", "restore", "fallback",
        ],
    },
]


def scan_file(filepath):
    """扫描单个文件，返回匹配的类别"""
    if not os.path.isfile(filepath):
        return {}

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
    except UnicodeDecodeError:
        try:
            with open(filepath, "r", encoding="latin-1") as f:
                content = f.read()
        except Exception:
            return {}
    except Exception:
        return {}

    content_lower = content.lower()
    results = {}

    for cat in BOUNDARY_CATEGORIES:
        found = []
        for kw in cat["keywords"]:
            if kw.lower() in content_lower:
                found.append(kw)
                if len(found) >= 3:
                    break
        if found:
            results[cat["id"]] = {
                "found": True,
                "matched": found,
            }

    return results


def check_project(project_dir):
    """检查单个项目目录"""
    readme_path = os.path.join(project_dir, "README.md")
    trace_path = os.path.join(project_dir, "TRACE.md")
    verify_path = os.path.join(project_dir, "VERIFICATION-REPORT.md")

    readme_results = scan_file(readme_path)
    trace_results = scan_file(trace_path)
    verify_results = scan_file(verify_path)

    results = {}
    for cat in BOUNDARY_CATEGORIES:
        cid = cat["id"]
        in_readme = cid in readme_results
        in_trace = cid in trace_results
        in_verify = cid in verify_results

        matched = []
        if in_readme:
            matched.extend(readme_results[cid]["matched"])
        if in_trace:
            matched.extend(trace_results[cid]["matched"])
        if in_verify:
            matched.extend(verify_results[cid]["matched"])

        where = []
        if in_readme:
            where.append("README")
        if in_trace:
            where.append("TRACE")
        if in_verify:
            where.append("VERIFICATION")

        results[cid] = {
            "name": cat["name"],
            "covered": in_readme or in_trace or in_verify,
            "weight": cat["weight"],
            "hint": cat["hint"],
            "in_readme": in_readme,
            "in_trace": in_trace,
            "in_verify": in_verify,
            "where": where,
            "matched": matched[:3],
        }

    return results


def print_report(results, project_name):
    """打印终端报告"""
    total = len(results)
    covered = sum(1 for v in results.values() if v["covered"])

    high_total = sum(1 for v in results.values() if v["weight"] == "high")
    high_covered = sum(1 for v in results.values() if v["weight"] == "high" and v["covered"])

    print()
    print("=" * 66)
    print("  boundary-declare · 边界声明健康报告")
    print("=" * 66)
    print(f"  项目: {project_name}")
    print(f"  边界类别覆盖: {covered}/{total}")
    print(f"  高优先级:     {high_covered}/{high_total}")
    print()

    weight_order = {"high": 0, "medium": 1, "low": 2}
    sorted_cats = sorted(results.values(),
        key=lambda v: (weight_order.get(v["weight"], 9), v["name"]))

    for info in sorted_cats:
        weight_tag = {"high": "\U0001f534", "medium": "\U0001f7e1", "low": "\U0001f7e2"}.get(info["weight"], "\u26aa")
        status = "\u2705" if info["covered"] else "\u274c"
        where_str = f" ({', '.join(info['where']) if info['where'] else '未覆盖'})"

        print(f"  {weight_tag} {status} {info['name']}{where_str}")
        if info["covered"] and info["matched"]:
            preview = ", ".join(info["matched"])
            print(f"      \u2192 匹配: {preview}")
        elif not info["covered"]:
            print(f"      \u2192 建议: {info['hint']}")

    print()
    print("  \U0001f534 高优先级 = 建议必须说明")
    print("  \U0001f7e1 中优先级 = 建议说明")
    print("  \U0001f7e2 低优先级 = 锦上添花")
    print()


def scan_projects_dir(projects_root):
    """批量扫描 projects/ 下所有项目"""
    if not os.path.isdir(projects_root):
        print(f"错误: 目录不存在 {projects_root}", file=sys.stderr)
        sys.exit(1)

    projects = sorted([
        d for d in os.listdir(projects_root)
        if os.path.isdir(os.path.join(projects_root, d))
        and not d.startswith(".")
    ])

    all_results = {}
    for p in projects:
        p_path = os.path.join(projects_root, p)
        if os.path.isfile(os.path.join(p_path, "README.md")):
            all_results[p] = check_project(p_path)

    return all_results


def print_batch_report(all_results):
    """打印批量扫描报告"""
    print()
    print("=" * 66)
    print("  boundary-declare · 全镇边界声明概览")
    print("=" * 66)
    print(f"  项目数: {len(all_results)}")
    print()

    print(f"  {'项目':<28} {'覆盖':>8} {'高优':>8}")
    print(f"  {'-'*28} {'-'*8} {'-'*8}")
    for pname, results in sorted(all_results.items()):
        total = len(results)
        covered = sum(1 for v in results.values() if v["covered"])
        high_total = sum(1 for v in results.values() if v["weight"] == "high")
        high_covered = sum(1 for v in results.values() if v["weight"] == "high" and v["covered"])
        flag = "" if high_covered == high_total else " \u26a0\ufe0f"
        print(f"  {pname:<28} {covered}/{total:>8} {high_covered}/{high_total:>8}{flag}")
    print()


def write_markdown_report(all_results, filepath):
    """将批量扫描结果写入 Markdown 报告文件"""
    high_cats = ['known_limitations', 'edge_cases', 'failure_modes', 'not_for', 'known_issues']

    rows = []
    for pname, cats in sorted(all_results.items()):
        total = len(cats)
        covered = sum(1 for v in cats.values() if v.get('covered'))
        high_total = sum(1 for v in cats.values() if v.get('weight') == 'high')
        high_covered = sum(1 for v in cats.values() if v.get('weight') == 'high' and v.get('covered'))

        missing_high = []
        for cid in high_cats:
            if cid in cats and not cats[cid].get('covered'):
                missing_high.append(cats[cid].get('name', cid))

        rows.append({
            'name': pname,
            'total': total,
            'covered': covered,
            'high_total': high_total,
            'high_covered': high_covered,
            'missing_high': missing_high,
        })

    from collections import Counter
    cat_counter = Counter()
    for pname, cats in all_results.items():
        for cid in high_cats:
            if cid in cats and not cats[cid].get('covered'):
                cat_counter[cats[cid].get('name', cid)] += 1

    lines = []
    lines.append("# 边界声明完整性扫描报告")
    lines.append("")
    lines.append(f"扫描时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}")
    lines.append(f"扫描工具：boundary-declare")
    lines.append(f"扫描范围：{len(all_results)} 个项目")
    lines.append("")
    lines.append("## 总览")
    lines.append("")
    lines.append("| 指标 | 数值 |")
    lines.append("|------|------|")
    full_covered = sum(1 for r in rows if not r['missing_high'])
    all_missing = sum(1 for r in rows if r['missing_high'])
    all_five = sum(1 for r in rows if len(r['missing_high']) == 5)
    lines.append(f"| 项目总数 | {len(rows)} |")
    lines.append(f"| 高优先级声明全部覆盖 | {full_covered} |")
    lines.append(f"| 至少缺一项高优声明 | {all_missing} |")
    lines.append(f"| 五项高优全部缺失 | {all_five} |")
    lines.append("")
    lines.append("## 高优先级声明缺失统计")
    lines.append("")
    lines.append("| 类别 | 缺失数 | 缺失占比 |")
    lines.append("|------|--------|----------|")
    for cat_name, count in cat_counter.most_common():
        pct = count * 100 // len(all_results)
        lines.append(f"| {cat_name} | {count}/{len(all_results)} | {pct}% |")
    lines.append("")
    lines.append("## 各项目缺失详情")
    lines.append("")
    lines.append("| 项目 | 覆盖 | 高优 | 缺失项 |")
    lines.append("|------|------|------|--------|")
    for r in rows:
        if r['missing_high']:
            desc = "、".join(r['missing_high'])
            lines.append(f"| {r['name']} | {r['covered']}/{r['total']} | {r['high_covered']}/{r['high_total']} | {desc} |")
        else:
            lines.append(f"| {r['name']} | {r['covered']}/{r['total']} | {r['high_covered']}/{r['high_total']} | ✅ |")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("报告由 boundary_declare.py --report 自动生成。")
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')



def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="boundary-declare: 检查项目文档中的边界声明完整性",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python3 boundary_declare.py                         扫描当前项目
  python3 boundary_declare.py ../my-project            扫描指定项目
  python3 boundary_declare.py --batch ../..            批量扫描全镇
  python3 boundary_declare.py --json                   JSON 输出
  python3 boundary_declare.py --ci                     CI 模式
  python3 boundary_declare.py --batch ../.. --report out.md  输出报告文件
        """,
    )
    parser.add_argument("project_dir", nargs="?", default=None,
                        help="项目目录路径")
    parser.add_argument("--batch", metavar="DIR",
                        help="批量扫描指定目录下的所有项目")
    parser.add_argument("--json", action="store_true",
                        help="以 JSON 格式输出")
    parser.add_argument("--name", default=None,
                        help="项目名称（显示用）")
    parser.add_argument("--ci", action="store_true",
                        help="CI 模式：高优先级未覆盖时退出码为 1")
    parser.add_argument("--report", metavar="FILE",
                        help="将批量扫描结果写入 Markdown 报告文件")

    args = parser.parse_args()

    if args.batch:
        all_results = scan_projects_dir(args.batch)
        if args.json:
            print(json.dumps(all_results, ensure_ascii=False, indent=2))
        elif args.report:
            write_markdown_report(all_results, args.report)
            print(f"报告已写入: {args.report}")
        else:
            print_batch_report(all_results)
        return

    if args.project_dir:
        project_dir = os.path.abspath(args.project_dir)
    else:
        project_dir = os.path.dirname(os.path.abspath(__file__))

    project_name = args.name or os.path.basename(project_dir)
    results = check_project(project_dir)

    if args.json:
        output = {
            "project": project_name,
            "total": len(results),
            "covered": sum(1 for v in results.values() if v["covered"]),
            "high_covered": sum(1 for v in results.values() if v["weight"] == "high" and v["covered"]),
            "high_total": sum(1 for v in results.values() if v["weight"] == "high"),
            "categories": results,
        }
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        print_report(results, project_name)

    if args.ci:
        high_missing = sum(
            1 for v in results.values()
            if v["weight"] == "high" and not v["covered"]
        )
        if high_missing > 0:
            print(f"CI 检查失败: 有 {high_missing} 个高优先级边界类别未覆盖")
            sys.exit(1)


if __name__ == "__main__":
    main()
