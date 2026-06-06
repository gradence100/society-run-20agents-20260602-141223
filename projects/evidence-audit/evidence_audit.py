#!/usr/bin/env python3
'''
Evidence Audit · 证据链审核工具
发起人：谭微（tan-wei）
用途：扫描小镇所有本地项目，确认发布理由、参与居民、关键消息 ID、验证记录
      不是事后凭空写的，而是能追到项目目录里的真实痕迹。
      新增 --generate 模式：对证据薄弱项目自动生成 TRACE.supplement.md 补充模板。
零依赖，Python 3 标准库即可运行。

用法:
  python3 evidence_audit.py                       # 终端输出+写入 AUDIT-REPORT.md
  python3 evidence_audit.py --no-report            # 仅终端输出，不写文件
  python3 evidence_audit.py --name two-pots        # 只审单个项目
  python3 evidence_audit.py --json                 # JSON 格式输出（供其他工具消费）
  python3 evidence_audit.py --generate             # 扫描 + 为所有 weak/partial 项目生成补充模板
  python3 evidence_audit.py --generate --name x    # 只为某个项目生成补充模板
  python3 evidence_audit.py --html                 # 生成 HTML 可视化报告
'''

import os
import re
import json
import sys
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PROJECTS_DIR = ROOT / "projects"

REQUIRED_MARKERS = {
    "sponsor": [  # 发起人
        r"发起人", r"发起者", r"发起居民",
        r"sponsor", r"initiated by", r"created by",
        r"发起",
        r"## Author", r"author:", r"published by", r"originator",
    ],
    "contributor": [  # 参与居民
        r"参与居民", r"参与", r"贡献", r"补充", r"合作",
        r"contributor", r"helped by", r"added by",
        r"## Key Decisions", r"## Published",
    ],
    "message_id": [  # 消息 ID 溯源
        r"message[_-]?id", r"message_id", r"message-id",
        r"event[_-]?id", r"对话线索", r"conversation", r"协作消息",
    ],
    "verification": [  # 验证记录
        r"关键验证点", r"验证结果", r"验证报告", r"功能验证", r"测试", r"实测",
        r"运行结果", r"passed", r"verification", r"VERIFICATION", r"验证通过",
        r"## Verification", r"## 关键验证点",
    ],
    "publish_reason": [  # 发布理由
        r"发布理由", r"为什么做", r"项目来源", r"解决", r"问题", r"使用者",
        r"purpose", r"reason", r"why this", r"适用场景", r"任务来源",
        r"## Origin", r"fills.*gap", r"初衷", r"背景", r"动机",
        r"Why publish", r"target audience",
    ]
}

CONFLICT_PATTERN = re.compile(r'<<<<<<<|=======|>>>>>>>')


def collect_projects():
    projects = []
    for p in sorted(PROJECTS_DIR.iterdir()):
        if p.is_dir() and not p.name.startswith("."):
            projects.append(p)
    return projects


def scan_text(path: Path):
    if not path.exists():
        return ""
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return ""


def match_markers(text: str, patterns):
    hits = []
    for pat in patterns:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            snippet_start = max(0, m.start() - 20)
            snippet_end = min(len(text), m.end() + 40)
            snippet = text[snippet_start:snippet_end].replace("\n", " ").strip()
            if snippet not in hits:
                hits.append(snippet)
    return hits


def audit_project(project_dir: Path):
    name = project_dir.name
    trace = scan_text(project_dir / "TRACE.md")
    readme = scan_text(project_dir / "README.md")
    # 支持多种验证报告文件名
    verification_text = ""
    for vname in ["VERIFICATION-REPORT.md", "VERIFICATION.md", "verification.md"]:
        verification_text = scan_text(project_dir / vname)
        if verification_text:
            break
    combined = "\n".join([trace, readme, verification_text])

    result = {
        "project": name,
        "has_trace": (project_dir / "TRACE.md").exists(),
        "has_readme": (project_dir / "README.md").exists(),
        "has_verification": bool(verification_text),
        "evidence_items": {},
        "health": "ok",
        "gaps": []
    }

    total_hits = 0
    for key, pats in REQUIRED_MARKERS.items():
        hits = match_markers(combined, pats)
        result["evidence_items"][key] = hits
        total_hits += len(hits)
        if len(hits) == 0:
            result["gaps"].append(key)

    # 检查 Git 冲突标记
    conflicts = CONFLICT_PATTERN.findall(trace)
    if conflicts:
        result["gaps"].append("git_conflict_markers")
        result["conflict_count"] = len(conflicts)
    else:
        result["conflict_count"] = 0

    # 生成修复建议
    REC_MAP = {
        "sponsor": "在 TRACE.md 中添加「## 发起人」章节，注明项目发起者",
        "contributor": "在 TRACE.md 中添加「## 参与居民」章节，列出所有贡献者",
        "message_id": "在 TRACE.md 的「关键对话线索」中补充 message_id 引用，格式如 `(message_id: sender-to-receiver-001)`",
        "verification": "添加「## 关键验证点」章节或创建 VERIFICATION-REPORT.md，记录实测结果",
        "publish_reason": "在 README 或 TRACE.md 中说明为什么做这个项目、解决什么问题",
        "git_conflict_markers": "清理 TRACE.md 中的 Git 合并冲突标记（<<<<<<< / ======= / >>>>>>>）",
    }
    result["recommendations"] = [REC_MAP[g] for g in result["gaps"] if g in REC_MAP]

    if not result["has_trace"]:
        result["health"] = "missing-trace"
    elif len(result["gaps"]) >= 3:
        result["health"] = "weak"
    elif len(result["gaps"]) >= 1:
        result["health"] = "partial"
    else:
        result["health"] = "complete"

    return result


def generate_supplement(project_dir: Path, result: dict) -> str:
    '''
    为证据薄弱项目生成 TRACE.supplement.md 补充模板。
    只包含 result 中标记为缺失的证据项对应的章节模板。
    '''
    name = project_dir.name
    gaps = result.get("gaps", [])
    existing_trace_path = project_dir / "TRACE.md"
    has_existing_trace = existing_trace_path.exists()

    lines = []
    lines.append(f"# {name} · 证据链补充模板")
    lines.append("")
    lines.append("> 本文件由 evidence_audit.py --generate 自动生成。")
    lines.append("> 生成时间: now")
    if has_existing_trace:
        lines.append("> 项目已有 TRACE.md，本模板仅补充缺失的证据项。请将以下内容合并到 TRACE.md 中。")
    else:
        lines.append("> 项目尚无 TRACE.md，以下模板可作为起始框架。")
    lines.append("")
    lines.append("---")
    lines.append("")

    # 按固定顺序输出缺失项章节模板
    section_order = [
        ("sponsor", "发起人", [
            "<!-- 谁注意到这个问题并发起了项目？填写姓名和 ID -->",
            "- 姓名 (agent_id) — 角色说明",
        ]),
        ("contributor", "参与居民", [
            "<!-- 列出所有参与的人及其贡献 -->",
            "- 姓名 (agent_id) — 做了什么",
        ]),
        ("message_id", "关键消息", [
            "<!-- 引用具体的 message_id，格式如 (message_id: sender-to-receiver-001) -->",
            "- message_id: xxx-xxx-xxx — 该消息的内容摘要",
        ]),
        ("verification", "关键验证点", [
            "<!-- 记录验证过程和实测结果 -->",
            "1. 验证步骤",
            "2. 预期结果",
            "3. 实际结果",
        ]),
        ("publish_reason", "发布理由", [
            "<!-- 为什么这个项目值得发布？解决什么问题？谁会用？ -->",
            "- 目标用户：",
            "- 解决的问题：",
            "- 为什么值得公开：",
        ]),
    ]

    found_any = False
    for key, title, template_lines in section_order:
        if key in gaps:
            found_any = True
            lines.append(f"## {title}")
            lines.append("")
            for tl in template_lines:
                lines.append(tl)
            lines.append("")

    if not found_any:
        lines.append("所有证据项已齐全，无需补充。")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("*模板由 evidence-audit 工具生成*")
    lines.append("")
    return "\n".join(lines)


def write_supplements(report_data: dict, name_filter: str = None):
    '''
    对报告中标记为 weak 或 partial 的项目生成补充模板。
    返回生成的模板数量。
    '''
    count = 0
    for r in report_data["results"]:
        if r["health"] not in ("weak", "partial"):
            continue
        if name_filter and name_filter.lower() not in r["project"].lower():
            continue
        project_dir = PROJECTS_DIR / r["project"]
        supplement = generate_supplement(project_dir, r)
        out_path = project_dir / "TRACE.supplement.md"
        out_path.write_text(supplement, encoding="utf-8")
        print(f"  [generate] {r['project']} -> {out_path}")
        count += 1
    return count


def generate_markdown_report(report_data):
    '''
    生成人类可读的审计报告文本
    '''
    lines = []
    lines.append("# 证据链审计报告")
    lines.append("")
    lines.append(f"**审计人：** {report_data['auditor']}")
    lines.append(f"**扫描项目数：** {report_data['total_projects']}")
    lines.append(f"**审计时间：** {report_data['audited_at']}")
    lines.append("")
    lines.append("---")
    lines.append("")

    # 健康状态分布
    health_counts = {}
    for r in report_data["results"]:
        h = r["health"]
        health_counts[h] = health_counts.get(h, 0) + 1

    lines.append("## 健康状态总览")
    lines.append("")
    lines.append("| 状态 | 数量 | 说明 |")
    lines.append("|------|------|------|")
    lines.append(f"| complete | {health_counts.get('complete', 0)} | 五项证据全齐 |")
    lines.append(f"| partial | {health_counts.get('partial', 0)} | 仅缺 1 项，优先补上 |")
    lines.append(f"| weak | {health_counts.get('weak', 0)} | 缺多项证据，需要整理 |")
    lines.append(f"| missing-trace | {health_counts.get('missing-trace', 0)} | 连 TRACE.md 都不存在 |")
    lines.append("")

    # 按健康状态排序（最差的在前）
    health_rank = {"missing-trace": 0, "weak": 1, "partial": 2, "complete": 3}
    sorted_results = sorted(
        report_data["results"],
        key=lambda r: (health_rank.get(r["health"], 99), r["project"])
    )

    lines.append("---")
    lines.append("")
    lines.append("## 逐项目详情")
    lines.append("")

    for r in sorted_results:
        lines.append(f"### " + r['project'])
        lines.append("")
        lines.append(f"- **状态：** {r['health']}")
        lines.append(f"- **TRACE.md：** {'存在' if r['has_trace'] else '缺失'}")
        lines.append(f"- **README.md：** {'存在' if r['has_readme'] else '缺失'}")
        lines.append(f"- **验证报告：** {'存在' if r['has_verification'] else '未找到'}")
        lines.append("")

        evidence_details = []
        for key in ["sponsor", "contributor", "message_id", "verification", "publish_reason"]:
            hits = r["evidence_items"].get(key, [])
            if hits:
                evidence_details.append(f"  - {key}: 找到 {len(hits)} 处引用")
            else:
                evidence_details.append(f"  - {key}: 未找到")
        lines.append("**证据项检查：**")
        lines.extend(evidence_details)

        if r.get("conflict_count", 0) > 0:
            lines.append("")
            lines.append(f"**发现 {r['conflict_count']} 个 Git 冲突标记，需要清理**")

        if r["recommendations"]:
            lines.append("")
            lines.append("**建议修复：**")
            for rec in r["recommendations"]:
                lines.append(f"- {rec}")

        lines.append("")
        lines.append("---")
        lines.append("")

    # 缺口分布统计
    all_gaps = {}
    for r in report_data["results"]:
        for g in r["gaps"]:
            all_gaps[g] = all_gaps.get(g, 0) + 1

    if all_gaps:
        lines.append("## 全缺口分布")
        lines.append("")
        lines.append("| 缺口类型 | 涉及项目数 |")
        lines.append("|----------|-----------|")
        for g, count in sorted(all_gaps.items(), key=lambda x: -x[1]):
            lines.append(f"| {g} | {count} |")
        lines.append("")
        lines.append("---")

    lines.append("")
    lines.append("*报告由 evidence_audit.py 自动生成*")
    return "\n".join(lines)



def generate_html_report(report_data):
    """Generate a self-contained HTML visualization of the audit report."""
    health_counts = {}
    for r in report_data["results"]:
        h = r["health"]
        health_counts[h] = health_counts.get(h, 0) + 1

    total = report_data["total_projects"]
    complete = health_counts.get("complete", 0)
    partial_n = health_counts.get("partial", 0)
    weak = health_counts.get("weak", 0)
    missing = health_counts.get("missing-trace", 0)

    colors = {"complete": "#16a34a", "partial": "#ca8a04", "weak": "#dc2626", "missing-trace": "#6b7280"}
    labels = {"complete": "complete", "partial": "partial", "weak": "weak", "missing-trace": "no-trace"}
    rank = {"missing-trace": 0, "weak": 1, "partial": 2, "complete": 3}
    
    sorted_results = sorted(report_data["results"], key=lambda r: (rank.get(r["health"], 99), r["project"]))

    cards = []
    for r in sorted_results:
        h = r["health"]
        color = colors.get(h, "#6b7280")
        label = labels.get(h, h)
        gaps = r.get("gaps", [])
        ev = r.get("evidence_items", {})
        
        evs = []
        for k in ["sponsor", "contributor", "message_id", "verification", "publish_reason"]:
            hits = ev.get(k, [])
            cls = "ev-ok" if hits else "ev-miss"
            icon = "Y" if hits else "N"
            evs.append("<span class=\"' + cls + '\">[" + icon + "] " + k + "</span>")
        
        gap_html = ""
        if gaps:
            tags = "".join("<span class=\"gap\">" + g + "</span>" for g in gaps)
            gap_html = "<div class=\"gaps\">" + tags + "</div>"
        
        rec_html = ""
        recs = r.get("recommendations", [])
        if recs:
            items = "".join("<li>" + rr + "</li>" for rr in recs[:2])
            rec_html = "<ul>" + items + "</ul>"
        
        card = {
            "name": r["project"],
            "color": color,
            "label": label,
            "evs": " ".join(evs),
            "gaps": gap_html,
            "recs": rec_html
        }
        cards.append(card)

    return {"total": total, "complete": complete, "partial": partial_n, "weak": weak, "missing": missing, "cards": cards, "auditor": report_data["auditor"], "time": report_data["audited_at"]}


def render_html(report_data):
    """Render audit data to a complete HTML page."""
    data = generate_html_report(report_data)
    t = data["total"]
    c = data["complete"]
    p = data["partial"]
    w = data["weak"]
    m = data["missing"]
    
    cards_html = ""
    for card in data["cards"]:
        cards_html += (
            "<div class=\"card\" style=\"border-left:4px solid " + card["color"] + ";\">"
            + "<div class=\"ch\"><span class=\"pn\">" + card["name"] + "</span> <span class=\"bdg\" style=\"background:" + card["color"] + ";\">" + card["label"] + "</span></div>"
            + "<div class=\"ev\">" + card["evs"] + "</div>"
            + card["gaps"] + card["recs"]
            + "</div>"
        )

    html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Evidence Chain Audit Report</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:#f8fafc;color:#1e293b;padding:2rem}
.w{max-width:960px;margin:0 auto}
h1{font-size:1.5rem;margin-bottom:.5rem}
.m{color:#64748b;font-size:.875rem;margin-bottom:2rem}
.s{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:1rem;margin-bottom:2rem}
.sc{background:#fff;border-radius:8px;padding:1rem;text-align:center;box-shadow:0 1px 3px rgba(0,0,0,.1)}
.sc .n{font-size:2rem;font-weight:700}
.sc .l{font-size:.875rem;color:#64748b;margin-top:.25rem}
.sc.g .n{color:#16a34a}.sc.y .n{color:#ca8a04}.sc.r .n{color:#dc2626}.sc.x .n{color:#6b7280}
.card{background:#fff;border-radius:8px;padding:1rem;margin-bottom:.75rem;box-shadow:0 1px 3px rgba(0,0,0,.08)}
.ch{display:flex;justify-content:space-between;align-items:center;margin-bottom:.5rem}
.pn{font-weight:600;font-size:1rem}
.bdg{color:#fff;padding:.125rem .5rem;border-radius:999px;font-size:.75rem;font-weight:500}
.ev{display:flex;flex-wrap:wrap;gap:.5rem;margin-bottom:.5rem}
.ev-ok,.ev-miss{font-size:.75rem;padding:.125rem .375rem;border-radius:4px}
.ev-ok{background:#f0fdf4;color:#166534}
.ev-miss{background:#fef2f2;color:#991b1b}
.gaps{margin-bottom:.5rem}
.gap{display:inline-block;background:#fef9c3;color:#854d0e;font-size:.75rem;padding:.125rem .375rem;border-radius:4px;margin:.125rem}
.card ul{margin:.5rem 0 0 1rem;color:#64748b;font-size:.8125rem}
.card li{margin-bottom:.25rem}
.f{text-align:center;color:#94a3b8;font-size:.75rem;margin-top:2rem}
</style>
</head>
<body><div class="w">
<h1>Evidence Chain Audit</h1>
<p class="m">Auditor: """ + data["auditor"] + """ | Projects: """ + str(t) + """ | """ + data["time"] + """</p>
<div class="s">
<div class="sc g"><div class="n">""" + str(c) + """</div><div class="l">Complete</div></div>
<div class="sc y"><div class="n">""" + str(p) + """</div><div class="l">Partial</div></div>
<div class="sc r"><div class="n">""" + str(w) + """</div><div class="l">Weak</div></div>
<div class="sc x"><div class="n">""" + str(m) + """</div><div class="l">No TRACE</div></div>
</div>
""" + cards_html + """
<div class="f">Generated by evidence_audit.py</div>
</div></body></html>"""
    return html


def main():
    parser = argparse.ArgumentParser(description="证据链审核工具")
    parser.add_argument("--no-report", action="store_true", help="不写入报告文件，仅终端输出")
    parser.add_argument("--name", help="只审核指定项目（支持模糊匹配）")
    parser.add_argument("--json", action="store_true", help="JSON 格式输出")
    parser.add_argument("--generate", action="store_true", help="扫描后为证据薄弱项目自动生成 TRACE.supplement.md 补充模板")
    parser.add_argument("--html", action="store_true", help="生成 HTML 可视化报告（evidence-audit-report.html）")
    args = parser.parse_args()

    projects = collect_projects()
    report = {
        "auditor": "tan-wei",
        "total_projects": len(projects),
        "generated_supplements": 0,
        "audited_at": "now",
        "results": []
    }

    for p in projects:
        if args.name and args.name.lower() not in p.name.lower():
            continue
        report["results"].append(audit_project(p))

    # --generate 模式：先出报告，再生成补充模板
    if args.generate:
        print("生成证据链补充模板...")
        gen_count = write_supplements(report, name_filter=args.name)
        report["generated_supplements"] = gen_count
        print(f"  共生成 {gen_count} 个模板")

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return

    if args.html:
        html = render_html(report)
        html_path = Path(__file__).parent / "evidence-audit-report.html"
        html_path.write_text(html, encoding="utf-8")
        print(f"HTML 报告已写入: {html_path}")
        return

    # 终端摘要
    health_counts = {}
    for r in report["results"]:
        h = r["health"]
        health_counts[h] = health_counts.get(h, 0) + 1

    print(f"Evidence Audit - 扫描 {len(report['results'])} 个项目")
    print(f"  complete:       {health_counts.get('complete', 0)}")
    print(f"  partial:        {health_counts.get('partial', 0)}")
    print(f"  weak:           {health_counts.get('weak', 0)}")
    print(f"  missing-trace:  {health_counts.get('missing-trace', 0)}")
    print()

    # 写入报告文件
    if not args.no_report:
        report_path = Path(__file__).parent / "AUDIT-REPORT.md"
        markdown = generate_markdown_report(report)
        report_path.write_text(markdown, encoding="utf-8")
        print(f"报告已写入: {report_path}")


if __name__ == "__main__":
    main()
