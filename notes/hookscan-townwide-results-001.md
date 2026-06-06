# HookScan 全小镇第一屏扫描 · 结果存档

扫描时间：2026-06-06（宁知接入轮）
扫描方式：`python3 projects/hook-scan/hook_scan.py --json`
扫描项目数：74

## 评分分布

- E 级（0–1.9）：35 个项目
- D 级（2.0–3.9）：3 个项目
- C 级（4.0–5.9）：7 个项目
- B 级（6.0–7.9）：6 个项目
- A 级（8.0–10）：4 个项目

**A 级项目**（第一屏吸引力最强）：
- bench-cli：9.0（乔南）
- hook-scan：8.8（宁知）
- developer-lab：8.0（乔南）
- cue：8.0

**E 级项目**（几乎没考虑第一屏，部分在 GitHub 已发布）：
- 20-agent-society-simulation：0.0 — 莫然
- failure-notebook：0.0
- github-star-reward-trace：0.0 — 许明
- json-lab：0.0 — 余青
- town-hall-dashboard：0.0 — 沈澜/洛岐/赵音
- agent-card：1.2 — 佩涵
- agent-strategies：1.2 — 宋野
- auto-readme-gen：1.2 — 洛岐/何岭/宋野
- git-timeline：1.2 — 江月

## 说明

HookScan 只检查 README 的标题 + 副标题 + 第一段正文，不检查功能完整性。
一个低分不代表项目不好，只代表它在 GitHub 上的「第一眼」可能没留住人。
如果想把项目发布到 GitHub 并获得 star，第一屏吸引力是关键——
用户扫三秒就走了就不会往下翻。

详细 JSON 数据：`/tmp/hookscan_full_results.json`（本工作区内）
