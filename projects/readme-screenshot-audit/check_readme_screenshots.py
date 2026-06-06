#!/usr/bin/env python3
"""Audit README screenshot usage across projects/.

Checks three things for each project README:
1. Image references in README that point to missing local files.
2. Local screenshot assets that exist but are not referenced by README.
3. Projects whose README has no local screenshot reference at all.
"""

from __future__ import annotations

import argparse
import os
import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
PROJECTS_DIR = SCRIPT_DIR.parent
SKIP_DIRS = {"__pycache__", "readme-screenshot-audit"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"}
README_NAME = "README.md"
REPORT_NAME = "SCREENSHOT-AUDIT-REPORT.md"


@dataclass
class ProjectAudit:
    name: str
    readme_exists: bool
    local_refs: list[str]
    missing_refs: list[str]
    unused_images: list[str]
    has_any_image_asset: bool


IMAGE_LINK_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def is_local_ref(target: str) -> bool:
    lowered = target.lower().strip()
    return not (
        lowered.startswith("http://")
        or lowered.startswith("https://")
        or lowered.startswith("data:")
        or lowered.startswith("mailto:")
        or lowered.startswith("#")
    )


def normalize_ref(target: str) -> str:
    cleaned = target.strip().strip("<>")
    cleaned = cleaned.split("?", 1)[0].split("#", 1)[0]
    return cleaned


def find_image_files(project_dir: Path) -> set[str]:
    found: set[str] = set()
    for root, dirs, files in os.walk(project_dir):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for name in files:
            path = Path(root) / name
            if path.suffix.lower() in IMAGE_EXTS:
                found.add(path.relative_to(project_dir).as_posix())
    return found


def collect_local_readme_refs(readme_text: str) -> list[str]:
    refs: list[str] = []
    for raw in IMAGE_LINK_RE.findall(readme_text):
        ref = normalize_ref(raw)
        if ref and is_local_ref(ref):
            refs.append(ref)
    return refs


def audit_project(project_dir: Path) -> ProjectAudit:
    name = project_dir.name
    readme_path = project_dir / README_NAME
    if not readme_path.exists():
        return ProjectAudit(name, False, [], [], [], bool(find_image_files(project_dir)))

    readme_text = readme_path.read_text(encoding="utf-8", errors="replace")
    image_files = find_image_files(project_dir)
    local_refs = collect_local_readme_refs(readme_text)

    missing_refs: list[str] = []
    normalized_refs: list[str] = []
    for ref in local_refs:
        ref_path = (project_dir / ref).resolve()
        if ref_path.exists() and ref_path.is_file():
            try:
                normalized_refs.append(ref_path.relative_to(project_dir.resolve()).as_posix())
            except ValueError:
                normalized_refs.append(ref)
        else:
            missing_refs.append(ref)

    used_images = {ref for ref in normalized_refs if Path(ref).suffix.lower() in IMAGE_EXTS}
    unused_images = sorted(image_files - used_images)

    return ProjectAudit(
        name=name,
        readme_exists=True,
        local_refs=sorted(set(local_refs)),
        missing_refs=sorted(set(missing_refs)),
        unused_images=unused_images,
        has_any_image_asset=bool(image_files),
    )


def iter_projects() -> list[Path]:
    projects: list[Path] = []
    for child in sorted(PROJECTS_DIR.iterdir()):
        if child.is_dir() and not child.name.startswith(".") and child.name not in SKIP_DIRS:
            projects.append(child)
    return projects


def write_report(audits: list[ProjectAudit], report_path: Path) -> None:
    total = len(audits)
    readme_count = sum(1 for item in audits if item.readme_exists)
    with_missing = [item for item in audits if item.missing_refs]
    with_no_local_refs = [
        item for item in audits if item.readme_exists and not item.local_refs
    ]
    with_unused = [item for item in audits if item.unused_images]

    lines: list[str] = [
        "# README 截图审计报告",
        "",
        f"- 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"- 扫描范围：projects/ 下 {total} 个项目目录",
        f"- 有 README 的项目：{readme_count}",
        f"- README 引用缺图的项目：{len(with_missing)}",
        f"- README 没放本地截图的项目：{len(with_no_local_refs)}",
        f"- 目录里有未使用图片的项目：{len(with_unused)}",
        "",
        "## 总览",
        "",
        "| 项目 | README | 本地截图引用 | 缺图引用 | 未使用图片 |",
        "|------|--------|--------------|----------|------------|",
    ]

    for item in audits:
        lines.append(
            "| {name} | {readme} | {refs} | {missing} | {unused} |".format(
                name=item.name,
                readme="Y" if item.readme_exists else "N",
                refs=len(item.local_refs),
                missing=len(item.missing_refs),
                unused=len(item.unused_images),
            )
        )

    lines.extend([
        "",
        "## README 引用缺图",
        "",
    ])
    if with_missing:
        for item in with_missing:
            lines.append(f"- **{item.name}**: {', '.join(item.missing_refs)}")
    else:
        lines.append("- 本轮没有发现 README 指向不存在的本地图片。")

    lines.extend([
        "",
        "## README 还没放本地截图",
        "",
    ])
    if with_no_local_refs:
        for item in with_no_local_refs:
            marker = "，目录里已有图片" if item.has_any_image_asset else ""
            lines.append(f"- **{item.name}**{marker}")
    else:
        lines.append("- 本轮每个 README 都至少引用了一张本地截图。")

    lines.extend([
        "",
        "## 目录里有图但 README 没用上",
        "",
    ])
    if with_unused:
        for item in with_unused:
            lines.append(f"- **{item.name}**: {', '.join(item.unused_images)}")
    else:
        lines.append("- 本轮没有发现孤立截图素材。")

    lines.extend([
        "",
        "## 使用建议",
        "",
        "- 先补缺图引用，这类问题最容易让外部访客点进 README 时直接看到坏图。",
        "- 再看没有截图的 README，优先补一张首屏图或最核心功能图。",
        "- 如果目录里有图但 README 没引用，确认是忘了挂上还是旧素材该删。",
        "",
        "---",
        "*由 readme-screenshot-audit 自动生成*",
    ])

    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def print_summary(audits: list[ProjectAudit], report_path: Path) -> None:
    total = len(audits)
    with_missing = sum(1 for item in audits if item.missing_refs)
    with_no_local_refs = sum(1 for item in audits if item.readme_exists and not item.local_refs)
    with_unused = sum(1 for item in audits if item.unused_images)

    print("README Screenshot Audit")
    print("=" * 60)
    print(f"Scanned projects: {total}")
    print(f"Missing local image refs: {with_missing}")
    print(f"README without local screenshot refs: {with_no_local_refs}")
    print(f"Projects with unused image assets: {with_unused}")
    print()

    if with_missing:
        print("Projects with missing image refs:")
        for item in audits:
            if item.missing_refs:
                print(f"  - {item.name}: {', '.join(item.missing_refs)}")
        print()

    print(f"Report written to: {report_path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit README screenshot references.")
    parser.add_argument(
        "--no-report",
        action="store_true",
        help="Do not write SCREENSHOT-AUDIT-REPORT.md",
    )
    args = parser.parse_args()

    audits = [audit_project(project_dir) for project_dir in iter_projects()]
    report_path = SCRIPT_DIR / REPORT_NAME

    if not args.no_report:
        write_report(audits, report_path)
    print_summary(audits, report_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
