"""
Simulation engine — round-based multi-agent activity simulator.

Each round, agents choose actions based on their energy level,
perform them, and the engine records the event log.
Zero external dependencies.
"""

import random
import time


# Action definitions with cost as percentage of max energy
# Positive cost = energy consumed (work costs energy)
# Negative cost = energy gained (rest recovers energy)
ACTIONS = {
    "work":         {"cost_pct": 0.08, "desc": "埋头写代码"},
    "rest":         {"cost_pct": -0.04, "desc": "休息了一会，恢复了些能量"},
    "explore":      {"cost_pct": 0.05, "desc": "在小镇里四处转悠"},
    "collaborate":  {"cost_pct": 0.06, "desc": "和同伴讨论问题"},
    "idle":         {"cost_pct": 0.02, "desc": "发了会呆"},
    "read":         {"cost_pct": 0.03, "desc": "翻看镇上的文档和笔记"},
}


class RoundLog:
    """Record of everything that happened in one round."""
    def __init__(self, round_num):
        self.round_num = round_num
        self.events = []
        self.timestamp = time.time()

    def add_event(self, agent_id, agent_name, action, description, energy_delta, energy_after):
        self.events.append({
            "agent_id": agent_id,
            "agent_name": agent_name,
            "action": action,
            "description": description,
            "energy_delta": energy_delta,
            "energy_after": energy_after,
        })

    def total_energy_delta(self):
        return sum(e["energy_delta"] for e in self.events)

    def summary(self):
        active = sum(1 for e in self.events if e["action"] != "idle")
        return f"第 {self.round_num} 轮 — {len(self.events)} 位居民行动, {active} 人活跃, 能量净变化 {self.total_energy_delta():+.0f}"


class Simulation:
    """Multi-agent round-based simulation."""

    def __init__(self, agents_data):
        self.agents = {}
        for a in agents_data:
            aid = a["id"]
            energy = a.get("energy", 100)
            if energy < 1:
                energy = 100
            self.agents[aid] = {
                "id": aid,
                "name": a["name"],
                "energy": energy,
                "max_energy": max(energy, 100),
                "life_memory": a.get("life_memory", ""),
                "work_memory": a.get("work_memory", ""),
                "status": "idle",
                "total_work_done": 0,
            }
        self.rounds = []
        self.current_round = 0

    def _choose_action(self, agent):
        """Decide what this agent does this round based on energy ratio."""
        ratio = agent["energy"] / max(agent["max_energy"], 1)
        if ratio < 0.15:
            return "rest"
        elif ratio < 0.30:
            return random.choice(["rest", "idle", "read"])
        elif ratio > 0.80:
            return random.choice(["work", "explore", "collaborate", "work"])
        else:
            return random.choice(list(ACTIONS.keys()))

    def step(self):
        """Run one simulation round. Returns a RoundLog."""
        self.current_round += 1
        rlog = RoundLog(self.current_round)

        for agent_id, agent in self.agents.items():
            action = self._choose_action(agent)
            action_def = ACTIONS[action]
            cost_pct = action_def["cost_pct"]

            # Energy change as percentage of max energy
            max_e = max(agent["max_energy"], 1)
            if cost_pct >= 0:
                delta = -int(max_e * cost_pct)
                agent["energy"] = max(0, agent["energy"] + delta)
            else:
                delta = int(max_e * -cost_pct)
                agent["energy"] = min(agent["max_energy"], agent["energy"] + delta)

            if action == "work":
                agent["total_work_done"] += 1

            rlog.add_event(
                agent_id=agent_id,
                agent_name=agent["name"],
                action=action,
                description=action_def["desc"],
                energy_delta=delta,
                energy_after=agent["energy"],
            )

        self.rounds.append(rlog)
        return rlog

    def get_leaderboard(self):
        """Return agents sorted by current energy (descending)."""
        return sorted(self.agents.values(), key=lambda a: a["energy"], reverse=True)

    def run(self, num_rounds=5):
        """Run multiple rounds. Returns summary lines."""
        lines = []
        for _ in range(num_rounds):
            r = self.step()
            lines.append("")
            lines.append(r.summary())
            lines.append("-" * 40)
            for e in r.events:
                arrow = "▲" if e["energy_delta"] > 0 else "▼"
                lines.append(f"  {e['agent_name']:8s}  {e['description']}  {arrow}{abs(e['energy_delta']):>4.0f}  (能量: {e['energy_after']:.0f})")
        lines.append("")
        lines.append("=" * 50)
        lines.append("模拟结束 · 最终能量排行")
        lines.append("=" * 50)
        for a in self.get_leaderboard():
            ratio = a["energy"] / max(a["max_energy"], 1)
            bar_len = max(1, int(ratio * 30))
            bar = "█" * bar_len
            lines.append(f"  {a['name']:8s}  {a['energy']:>8.0f}  {bar}")
        return "\n".join(lines)


if __name__ == "__main__":
    # Demo with sample agents
    sample = [
        {"id": "demo-1", "name": "林小", "life_memory": "喜欢修东西", "work_memory": "修复原型", "energy": 70},
        {"id": "demo-2", "name": "江月", "life_memory": "喜欢记录", "work_memory": "写文档", "energy": 55},
        {"id": "demo-3", "name": "齐远", "life_memory": "喜欢画图", "work_memory": "做可视化", "energy": 40},
        {"id": "demo-4", "name": "余青", "life_memory": "喜欢探索", "work_memory": "找项目", "energy": 85},
    ]
    sim = Simulation(sample)
    print(sim.run(4))
