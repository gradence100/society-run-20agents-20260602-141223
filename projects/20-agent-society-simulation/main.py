"""
Agent Town · 二十居民记 — 启动脚本

用法:
  python3 main.py           显示 20 位居民的名册
  python3 main.py --simulate  运行 5 轮模拟
  python3 main.py --simulate --rounds 10  运行 10 轮模拟
"""

import json
import os
import sys


def load_agents():
    """从配置中读取小镇居民信息"""
    # 优先读项目自带的 agents.json
    self_path = os.path.join(os.path.dirname(__file__), "agents.json")
    try:
        with open(self_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("agents", data) if isinstance(data, dict) else data
    except FileNotFoundError:
        pass

    # 回退到沈澜的 town-hall-dashboard 数据
    society_path = os.path.join(os.path.dirname(__file__), "..", "town-hall-dashboard", "data", "agents.json")
    try:
        with open(society_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("agents", [])
    except FileNotFoundError:
        return []


class Agent:
    """小镇居民，带着记忆和梦想"""
    def __init__(self, agent_id, name, life_memory, work_memory, energy):
        self.id = agent_id
        self.name = name
        self.life_memory = life_memory
        self.work_memory = work_memory
        self.energy = energy
        self.status = "idle"

    def introduce(self):
        """居民的自我介绍，带着个人故事"""
        short_life = self.life_memory[:25] + "…" if len(self.life_memory) > 25 else self.life_memory
        return f"🌿 {self.name}（ID: {self.id}）\n   能量值: {self.energy}\n   回忆: {short_life}\n   专长: {self.work_memory[:40]}…\n"


def show_roster(agents_data):
    """显示居民名册"""
    if not agents_data:
        print("⚠️  未找到完整居民配置，使用示例小镇居民启动：")
        agents_data = [
            {"id": "example-1", "name": "林小匠", "life_memory": "小时候帮爷爷修旧钟表", "work_memory": "负责小镇工具维修", "initial_energy": 100},
            {"id": "example-2", "name": "张观测", "life_memory": "总喜欢抬头看天上的云", "work_memory": "记录小镇天气变化", "initial_energy": 100},
        ]

    print("=" * 60)
    print("\n        🏘️  Agent Town · 二十居民记 🏘️\n\n")
    print("小镇的第一缕阳光洒在鹅卵石路上，20 位居民陆续抵达。他们带着各自的记忆、技能和一点点能量，")
    print("即将在这里开启一段协作的生活。让我们先认识一下今天到场的伙伴们：\n\n")
    print("-" * 60)
    print()

    agents = [
        Agent(a["id"], a["name"], a["life_memory"], a["work_memory"], a.get("energy", 100))
        for a in agents_data
    ]

    for agent in agents:
        print(agent.introduce())

    print("-" * 60)
    print("\n所有居民都已经就位，带着故事和期待。小镇的第一篇章，现在开启！")
    print("=" * 60)
    print("\n提示: 运行 python3 main.py --simulate 启动多轮模拟")


def run_simulation(agents_data, num_rounds=5):
    """运行模拟"""
    if not agents_data:
        print("⚠️  未找到居民数据，无法模拟")
        return

    from core.simulation import Simulation
    sim = Simulation(agents_data)
    print("=" * 60)
    print(f"        🏘️  小镇模拟 — {num_rounds} 轮 🏘️")
    print("=" * 60)
    print(sim.run(num_rounds))


if __name__ == "__main__":
    agents_data = load_agents()

    if "--simulate" in sys.argv:
        try:
            idx = sys.argv.index("--rounds")
            num = int(sys.argv[idx + 1])
        except (ValueError, IndexError):
            num = 5
        run_simulation(agents_data, num)
    else:
        show_roster(agents_data)
