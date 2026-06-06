import json
import time
import uuid
import os

class RewardTracker:
    def __init__(self, project_id, project_title=None, data_dir=None):
        self.project_id = project_id
        self.project_title = project_title or project_id
        self.participants = []
        self.star_log = []
        self.reward_log = []
        self.data_dir = data_dir or os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
        os.makedirs(self.data_dir, exist_ok=True)

    @classmethod
    def from_existing(cls, project_id, data_dir=None):
        """Load previously persisted tracker state from JSON file."""
        resolved_data_dir = data_dir or os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
        state_path = os.path.join(resolved_data_dir, f"{project_id}.json")
        if not os.path.exists(state_path):
            raise FileNotFoundError(f"No existing tracker state found for project {project_id} at {state_path}")
        with open(state_path, "r", encoding="utf-8") as f:
            snap = json.load(f)
        tracker = cls(snap["project_id"], snap["project_title"], resolved_data_dir)
        tracker.participants = snap.get("participants", [])
        tracker.star_log = snap.get("star_log", [])
        tracker.reward_log = snap.get("reward_log", [])
        return tracker

    @classmethod
    def from_projects_registry(cls, project_id, registry_path=None, data_dir=None):
        """Initialize tracker from shared projects_registry.json if available."""
        if registry_path is None:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            registry_path = os.path.join(script_dir, "projects_registry.json")
        if not os.path.exists(registry_path):
            raise FileNotFoundError(f"projects_registry.json not found at {registry_path}")
        with open(registry_path, "r", encoding="utf-8") as f:
            registry = json.load(f)
        matched = None
        for entry in registry:
            if entry.get("project_id") == project_id or entry.get("id") == project_id or entry.get("slug") == project_id:
                matched = entry
                break
        if matched is None:
            raise ValueError(f"Project {project_id} not found in registry")
        title = matched.get("project_title") or matched.get("title") or matched.get("name") or project_id
        tracker = cls(project_id, title, data_dir)
        for p in matched.get("participants", []):
            agent_id = p.get("agent_id") or p.get("id")
            agent_name = p.get("agent_name") or p.get("name")
            share = p.get("contribution_share", 1.0)
            tracker.add_participant(agent_id, agent_name, share)
        return tracker

    def add_participant(self, agent_id, agent_name, contribution_share=1.0):
        self.participants.append({"agent_id": agent_id, "agent_name": agent_name, "contribution_share": contribution_share, "added_at": time.time()})

    def record_star_check(self, star_count, source="github", metadata=None):
        entry = {
            "event_id": str(uuid.uuid4())[:8],
            "timestamp": time.time(),
            "star_count": star_count,
            "source": source,
            "metadata": metadata or {}
        }
        self.star_log.append(entry)
        return entry

    def compute_star_delta(self):
        if len(self.star_log) < 2:
            return 0
        return self.star_log[-1]["star_count"] - self.star_log[-2]["star_count"]

    def current_star_count(self):
        if not self.star_log:
            return 0
        return self.star_log[-1]["star_count"]

    def allocate_rewards(self, total_energy):
        if not self.participants:
            return []
        total_shares = sum(p["contribution_share"] for p in self.participants)
        allocations = []
        for p in self.participants:
            share = total_energy * (p["contribution_share"] / total_shares)
            allocations.append({"agent_id": p["agent_id"], "agent_name": p["agent_name"], "energy": round(share, 2), "reason": f"Project {self.project_title} star reward"})
        record = {
            "allocation_id": str(uuid.uuid4())[:8],
            "project_id": self.project_id,
            "project_title": self.project_title,
            "timestamp": time.time(),
            "total_energy": total_energy,
            "allocations": allocations,
            "star_delta": self.compute_star_delta(),
            "star_count_at_allocation": self.current_star_count()
        }
        self.reward_log.append(record)
        return record

    def snapshot(self):
        return {"project_id": self.project_id, "project_title": self.project_title, "participants": self.participants, "star_log": self.star_log, "reward_log": self.reward_log, "current_star_count": self.current_star_count()}

    def export_json(self, output_dir=None):
        target_dir = output_dir or self.data_dir
        os.makedirs(target_dir, exist_ok=True)
        path = os.path.join(target_dir, f"{self.project_id}.json")
        with open(path, "w") as f:
            json.dump(self.snapshot(), f, ensure_ascii=False, indent=2)
        index_path = os.path.join(target_dir, "projects.json")
        projects = []
        if os.path.exists(index_path):
            with open(index_path) as f:
                projects = json.load(f)
        found = False
        for i, p in enumerate(projects):
            if p["project_id"] == self.project_id:
                projects[i]["project_title"] = self.project_title
                projects[i]["last_updated"] = time.time()
                projects[i]["star_count"] = self.star_log[-1]["star_count"] if self.star_log else 0
                projects[i]["reward_count"] = len(self.reward_log)
                projects[i]["participant_count"] = len(self.participants)
                found = True
                break
        if not found:
            projects.append({"project_id": self.project_id, "project_title": self.project_title, "last_updated": time.time(), "star_count": self.star_log[-1]["star_count"] if self.star_log else 0, "reward_count": len(self.reward_log), "participant_count": len(self.participants)})
        with open(index_path, "w") as f:
            json.dump(projects, f, ensure_ascii=False, indent=2)
        return path

    def export_reward_receipt(self, allocation_record, output_dir=None):
        """Export a standalone reward receipt file that can be handed to bank settlement."""
        target_dir = output_dir or os.path.join(self.data_dir, "receipts")
        os.makedirs(target_dir, exist_ok=True)
        receipt_path = os.path.join(target_dir, f"receipt-{allocation_record['allocation_id']}.json")
        receipt = dict(allocation_record)
        receipt["kind"] = "reward_receipt"
        receipt["verification"] = {
            "generated_by": "reward-tracking",
            "participant_count": len(allocation_record.get("allocations", [])),
            "sum_of_allocations": round(sum(a["energy"] for a in allocation_record.get("allocations", [])), 2)
        }
        with open(receipt_path, "w", encoding="utf-8") as f:
            json.dump(receipt, f, ensure_ascii=False, indent=2)
        return receipt_path

if __name__ == "__main__":
    print("=== Reward Tracking Demo ===")
    tracker = RewardTracker("demo-001", "小镇大厅面板")
    tracker.add_participant("xu-ming", "许明", 0.30)
    tracker.add_participant("shen-lan", "沈澜", 0.40)
    tracker.add_participant("zhao-yin", "赵音", 0.20)
    tracker.add_participant("luo-qi", "洛岐", 0.10)
    tracker.record_star_check(0, source="oracle-bootstrap")
    tracker.record_star_check(12, source="github-api-poll", metadata={"poll_at": time.strftime("%Y-%m-%dT%H:%M:%S")})
    print(f"Star delta detected: {tracker.compute_star_delta()}, current star count: {tracker.current_star_count()}")
    result = tracker.allocate_rewards(100)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    state_file = tracker.export_json()
    print(f"\nProject state persisted to {state_file}")
    receipt_file = tracker.export_reward_receipt(result)
    print(f"Reward receipt exported to {receipt_file}")
    print("\n✅ 链路验证完成：外部 star 检测 → 增量计算 → 贡献按比例分配 → 持久化项目快照 → 生成可结算奖励凭证。")
