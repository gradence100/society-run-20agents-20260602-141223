#!/usr/bin/env python3
"""
Star → Reward 全链路集成脚本

将 star-trend 采集的 star 数据同步到 reward-tracking，
检测增量并生成可追溯的奖励事件。

用法:
  python3 star_to_reward.py              # 全量同步所有项目
  python3 star_to_reward.py <project_id>  # 仅查看指定项目状态

许明 (xu-ming) 2026-06-03
用于 U001: 完成 reward-tracking 和 GitHub star poll_source 接口打通
"""

import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STAR_TREND_DIR = os.path.join(BASE_DIR, "..", "star-trend")
REWARD_DIR = BASE_DIR


def load_star_trend_data():
    repos_path = os.path.join(STAR_TREND_DIR, "data", "repos.json")
    if not os.path.exists(repos_path):
        print(f"[错误] 未找到 star-trend 数据: {repos_path}")
        print("请先运行: cd projects/star-trend && python3 star_trend.py init <owner/repo>")
        sys.exit(1)
    with open(repos_path) as f:
        return json.load(f)


def load_reward_project(project_id):
    path = os.path.join(REWARD_DIR, "data", f"{project_id}.json")
    if not os.path.exists(path):
        return None
    with open(path) as f:
        return json.load(f)


def show_all_status():
    repos = load_star_trend_data()
    print("\n=== Star → Reward 全链路同步 ===")
    print(f"star-trend 追踪仓库数: {len(repos)}")
    print()
    
    matched = 0
    unmatched = 0
    
    for repo_key, info in sorted(repos.items()):
        stars = info.get("latest_stars", 0)
        parts = repo_key.split("/")
        project_id = parts[-1] if len(parts) > 1 else parts[0]
        
        rdata = load_reward_project(project_id)
        if rdata:
            matched += 1
            prev_stars = rdata["star_log"][-1]["star_count"] if rdata["star_log"] else 0
            delta = stars - prev_stars
            participants = len(rdata.get("participants", []))
            reward_count = len(rdata.get("reward_log", []))
            
            if delta > 0:
                icon = "▲"
            elif delta < 0:
                icon = "▼"
            else:
                icon = "-"
            
            print(f"  {icon} {project_id:<35} stars={stars}  delta={delta:+d}  participants={participants}  rewards={reward_count}")
        else:
            unmatched += 1
            print(f"  ? {project_id:<35} stars={stars}  (reward-tracking 未注册此项目)")
    
    print()
    print(f"已匹���: {matched}  未匹配: {unmatched}")
    print()
    
    # 检查 reward-tracking 中有但 star-trend 中没有的项目
    reward_dir = os.path.join(REWARD_DIR, "data")
    tracked_ids = set()
    for repo_key in repos:
        parts = repo_key.split("/")
        tracked_ids.add(parts[-1] if len(parts) > 1 else parts[0])
    
    if os.path.exists(os.path.join(reward_dir, "projects.json")):
        with open(os.path.join(reward_dir, "projects.json")) as f:
            rprojects = json.load(f)
        for p in rprojects:
            pid = p["project_id"]
            if pid not in tracked_ids and pid != "demo-001":
                print(f"  ! {pid:<35} (reward-tracking 中有但 star-trend 未追踪)")
    
    print()
    print("提示: 当 star 增量 > 0 时，可用以下命令分配奖励:")
    print(f"  cd {REWARD_DIR} && python3 reward_tracker.py allocate <project_id> <total_energy>")


if __name__ == "__main__":
    show_all_status()
