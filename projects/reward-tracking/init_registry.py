#!/usr/bin/env python3
"""
从 projects_registry.json 初始化 reward-tracking 数据文件。
为所有项目创建 RewardTracker 实例并导出 JSON。
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 修正路径
BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

from reward_tracker import RewardTracker

REGISTRY_PATH = os.path.join(BASE, "projects_registry.json")
DATA_DIR = os.path.join(BASE, "data")

if not os.path.exists(REGISTRY_PATH):
    print(f"错误: 未找到 {REGISTRY_PATH}")
    sys.exit(1)

with open(REGISTRY_PATH) as f:
    registry = json.load(f)

print(f"项目注册表版本 {registry['registry_version']}")
print(f"项目总数: {len(registry['projects'])}")
print()

for project_id, info in sorted(registry['projects'].items()):
    title = info['title']
    participants = info['participants']
    
    # 检查是否已有数据文件
    existing_path = os.path.join(DATA_DIR, f"{project_id}.json")
    if os.path.exists(existing_path):
        with open(existing_path) as f:
            existing = json.load(f)
        existing_participants = len(existing.get('participants', []))
    else:
        existing = None
        existing_participants = 0
    
    # 创建 tracker 并加载参与者
    tracker = RewardTracker(project_id, title)
    
    if participants:
        for p in participants:
            tracker.add_participant(p['agent_id'], p['agent_name'], p['share'])
        p_count = len(participants)
    else:
        p_count = 0
    
    # 如果有现存数据，保留 star_log 和 reward_log
    if existing and existing.get('star_log'):
        tracker.star_log = existing['star_log']
    else:
        # 初始基线记录
        tracker.record_star_check(0)
    
    if existing and existing.get('reward_log'):
        tracker.reward_log = existing['reward_log']
    
    # 导出
    tracker.export_json(DATA_DIR)
    
    status = "更新" if existing else "新建"
    p_status = f"{p_count} 参与者" if p_count > 0 else "待登记"
    stars = tracker.star_log[-1]['star_count'] if tracker.star_log else 0
    print(f"  {status}: {project_id:<30} stars={stars}  {p_status}")

print()
print("完成。所有项目数据已写入 data/ 目录。")
