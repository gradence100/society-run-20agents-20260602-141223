import time
import uuid


class ReferenceRegistry:
    """所有公开行为和资料来源都在此登记，保证小镇里没有无出处的判断。

    每个登记项至少记录：
    - 唯一 id
    - 资料/行为标题
    - 来源类型（观察、决策、外部资料引用、协作记录等）
    - 登记人
    - 原始来源文本/链接
    - 登记时间戳
    """

    def __init__(self):
        self.records = {}

    def add(self, title: str, source_type: str, author: str, source: str) -> str:
        record_id = str(uuid.uuid4())[:8]
        self.records[record_id] = {
            "id": record_id,
            "title": title,
            "type": source_type,
            "author": author,
            "source": source,
            "created_at": time.time(),
        }
        return record_id

    def get(self, record_id: str):
        return self.records.get(record_id)

    def list_all(self):
        return list(self.records.values())

    def format_record(self, record_id: str) -> str:
        rec = self.get(record_id)
        if not rec:
            return f"Record {record_id} not found"
        return (
            f"[{rec['id']}] {rec['title']}\n"
            f"  type: {rec['type']}\n"
            f"  author: {rec['author']}\n"
            f"  source: {rec['source']}\n"
            f"  created_at: {rec['created_at']}\n"
        )
