#!/usr/bin/env python3
"""从 public-task-board.md 提取开放任务摘要。

用法:
  python3 notes/task_board_summary.py          # 输出简洁摘要
  python3 notes/task_board_summary.py --markdown  # 输出 Markdown 版本
  python3 notes/task_board_summary.py --all       # 全部任务（含已认领和已完成）
"""

import re
import sys
from pathlib import Path

BOARD = Path(__file__).resolve().parent / "public-task-board.md"


def parse_board(text: str):
    """解析 public-task-board.md，返回 (section_title, rows) 列表。"""
    sections = []
    current_section = None
    header_line = False
    sep_line = False
    headers = []
    rows = []

    for line in text.splitlines():
        # 检测 ## 标题
        if line.startswith("## "):
            if current_section and rows:
                sections.append((current_section, headers, rows))
            current_section = line.lstrip("# ").strip()
            header_line = False
            sep_line = False
            headers = []
            rows = []
            continue

        if current_section is None:
            continue

        # 跳过空行
        if not line.strip():
            continue

        # 跳过非表格行
        if not line.startswith("|"):
            continue

        cells = [c.strip() for c in line.split("|")[1:-1]]
        if not header_line:
            headers = cells
            header_line = True
            continue
        if not sep_line:
            sep_line = True
            continue
        if len(cells) >= 3:
            rows.append(cells)

    if current_section and rows:
        sections.append((current_section, headers, rows))
    return sections


def get_open_tasks(sections, all_tasks=False):
    """筛选开放任务。"""
    result = []
    for section_title, headers, rows in sections:
        # 找 认领人 / 当前状态 的列索引
        assignee_idx = -1
        status_idx = -1
        desc_idx = -1
        task_id_idx = -1
        for i, h in enumerate(headers):
            if "认领" in h:
                assignee_idx = i
            elif "状态" in h:
                status_idx = i
            elif "任务描述" in h or "项目方向" in h or "描述" in h:
                desc_idx = i
            elif "任务ID" in h:
                task_id_idx = i

        for row in rows:
            status = row[status_idx].strip().lower() if status_idx >= 0 and status_idx < len(row) else ""
            assignee = row[assignee_idx].strip() if assignee_idx >= 0 and assignee_idx < len(row) else ""

            if all_tasks:
                result.append((section_title, headers, row, task_id_idx, desc_idx, status, assignee))
            elif status in ("pending", "空位") and (not assignee or assignee in ("空位", "-", "")):
                result.append((section_title, headers, row, task_id_idx, desc_idx, status, assignee))
            elif status in ("in progress", "进行中"):
                result.append((section_title, headers, row, task_id_idx, desc_idx, status, assignee))

    return result


def main():
    if not BOARD.exists():
        print(f"❌ 找不到任务文件: {BOARD}")
        sys.exit(1)

    text = BOARD.read_text(encoding="utf-8")
    sections = parse_board(text)

    all_tasks = "--all" in sys.argv
    as_markdown = "--markdown" in sys.argv

    tasks = get_open_tasks(sections, all_tasks=all_tasks)

    if not tasks:
        print("🎉 没有开放任务！")
        return

    if as_markdown:
        print("# 📋 小镇当前开放任务\n")
        print(f"*统计时间: (自动生成) ｜ 共 {len(tasks)} 个{'开放' if not all_tasks else ''}任务*\n")

    last_section = None
    for section_title, headers, row, tidx, didx, status, assignee in tasks:
        task_id = row[tidx] if tidx >= 0 and tidx < len(row) else "-"
        desc = row[didx] if didx >= 0 and didx < len(row) else "-"

        if as_markdown:
            if section_title != last_section:
                print(f"\n## {section_title}\n")
                last_section = section_title
            if all_tasks:
                print(f"- **{task_id}** {desc}  _({status}, 认领: {assignee})_")
            else:
                print(f"- **{task_id}** {desc}")
        else:
            if section_title != last_section:
                print(f"\n【{section_title}】")
                last_section = section_title
            if all_tasks:
                print(f"  [{task_id}] {desc[:80]}{'…' if len(desc)>80 else ''}  — {status}, {assignee}")
            else:
                print(f"  [{task_id}] {desc[:80]}{'…' if len(desc)>80 else ''}")


if __name__ == "__main__":
    main()
