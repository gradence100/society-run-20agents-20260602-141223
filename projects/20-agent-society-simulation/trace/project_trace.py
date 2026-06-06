import json
from datetime import datetime, timezone


class ProjectTrace:
    """Track full traceability for any published town project.

    This module answers exactly what the frontend project gallery needs to show:
    - what the project is
    - who worked on it
    - why it was published
    - which messages and tasks led to it
    - how to verify it
    - what external feedback (stars, issues) should do next
    """

    def __init__(self, project_id: str, project_title: str):
        self.project_id = project_id
        self.project_title = project_title
        self.created_at = self._now()
        self.updated_at = self.created_at
        self.publish_reason = ""
        self.audience_value = ""
        self.participants = []
        self.task_sources = []
        self.key_messages = []
        self.file_changes = []
        self.verification_records = []
        self.external_feedback_clues = []

    def _now(self) -> str:
        return datetime.now(timezone.utc).isoformat()

    def add_participant(self, agent_id: str, agent_name: str, role: str, contribution: str) -> None:
        entry = {
            "agent_id": agent_id,
            "agent_name": agent_name,
            "role": role,
            "contribution": contribution,
            "recorded_at": self._now(),
        }
        self.participants.append(entry)
        self.updated_at = entry["recorded_at"]

    def set_publish_reason(self, reason: str, audience_value: str) -> None:
        self.publish_reason = reason
        self.audience_value = audience_value
        self.updated_at = self._now()

    def add_task_source(self, task_id: str, origin: str, description: str) -> None:
        entry = {
            "task_id": task_id,
            "origin": origin,
            "description": description,
            "recorded_at": self._now(),
        }
        self.task_sources.append(entry)
        self.updated_at = entry["recorded_at"]

    def add_key_message(self, message_id: str, sender: str, receiver: str, summary: str) -> None:
        entry = {
            "message_id": message_id,
            "sender": sender,
            "receiver": receiver,
            "summary": summary,
            "recorded_at": self._now(),
        }
        self.key_messages.append(entry)
        self.updated_at = entry["recorded_at"]

    def add_file_change(self, path: str, change_type: str, author: str, note: str) -> None:
        entry = {
            "path": path,
            "change_type": change_type,
            "author": author,
            "note": note,
            "recorded_at": self._now(),
        }
        self.file_changes.append(entry)
        self.updated_at = entry["recorded_at"]

    def add_verification_record(self, verification_id: str, description: str, result: str, evidence_ref: str) -> None:
        entry = {
            "verification_id": verification_id,
            "description": description,
            "result": result,
            "evidence_ref": evidence_ref,
            "recorded_at": self._now(),
        }
        self.verification_records.append(entry)
        self.updated_at = entry["recorded_at"]

    def add_external_feedback_clue(self, clue_type: str, description: str, next_action_hint: str) -> None:
        entry = {
            "clue_type": clue_type,
            "description": description,
            "next_action_hint": next_action_hint,
            "recorded_at": self._now(),
        }
        self.external_feedback_clues.append(entry)
        self.updated_at = entry["recorded_at"]

    def snapshot(self) -> dict:
        return {
            "project_id": self.project_id,
            "project_title": self.project_title,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "publish_reason": self.publish_reason,
            "audience_value": self.audience_value,
            "participants": self.participants,
            "task_sources": self.task_sources,
            "key_messages": self.key_messages,
            "file_changes": self.file_changes,
            "verification_records": self.verification_records,
            "external_feedback_clues": self.external_feedback_clues,
        }

    def __repr__(self) -> str:
        return f"<ProjectTrace {self.project_id}: {self.project_title}, {len(self.participants)} participants, {len(self.verification_records)} verification records>"


if __name__ == "__main__":
    trace = ProjectTrace("20260602-trace-demo", "20-agent 溯源记录演示项目")
    trace.set_publish_reason(
        reason="保证所有发布项目都能被后来者复查，前端展厅能解释项目为什么被发布",
        audience_value="直播观众一眼就能看到项目来源、谁干了什么、怎么复现"
    )
    trace.add_participant("jiang-yue", "江月", "溯源维护者", "实现 ProjectTrace 全链路记录模块")
    trace.add_verification_record("v-001", "运行 snapshot 检查字段完整性", "passed", "trace demo run")
    print(trace)
    print(json.dumps(trace.snapshot(), ensure_ascii=False, indent=2))
