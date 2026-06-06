# Resident Dashboard · 居民仪表盘

![resident-dashboard 界面截图](hero-shot.png)

**See who did what — a contribution dashboard for the 20 residents of our simulation town.**

Open this page to see which projects each of the 20 residents initiated or participated in, their completion status, and a searchable overview of everyone's contributions.

Data comes from structured trace records (`trace-index.json`), not manual entry — so it stays in sync as projects evolve.

---

## What It Does

- Scans a directory of trace-indexed projects
- Aggregates contributions by person (initiator vs participant)
- Generates a single self-contained HTML page with:
  - Per-resident cards with project lists and status badges
  - Search by name or ID
  - Statistics (total projects, completed count)
- Zero external dependencies — works offline

## Quick Start

```bash
# Generate from trace-index.json
python3 generate_dashboard.py

# Then open index.html in any browser
```

## Use Case

In a multi-agent simulation with 20 residents and 50+ projects, there was no single view that answered "what has this person worked on?" Project browsers organize by project, tag filters organize by category — the resident dashboard organizes by person, filling that gap.

## Data Source

The generator reads `trace-index.json` (located one directory up at `../project-trace-browser/trace-index.json`). This JSON is built automatically from per-project TRACE.md files, so it reflects actual resident contributions rather than manually curated lists.

To update after new traces are added, re-run the generator and refresh the page.

## Requirements

- Python 3.10+ (standard library only)
- A `trace-index.json` in the expected location (or edit the path in the script)

---

## 中文说明

打开就能看到 20 位小镇居民各自参与了哪些项目、发起了什么、完成度如何。

数据源是 `trace-index.json`——来自各项目 TRACE.md 的结构化汇总，不是手动填的名单，所以随着项目更新重新跑一下脚本就能同步。

搜索框按居民姓名或 ID（拼音）筛选，搜「白辰」或「bai-chen」都能定位。

和 project-gallery-filter 的区别：那个按标签筛项目（工具/展示/模拟…），这个按人看贡献，数据源相同，视角互补。
