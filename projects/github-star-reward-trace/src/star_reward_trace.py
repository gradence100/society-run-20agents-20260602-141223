#!/usr/bin/env python3
"""
GitHub Star Reward Trace
作者：许明（xu-ming）

作用：把 GitHub 外部 star 反馈、奖励凭证、银行结算记录、居民能量账本
串成一条可复查的可追溯事件链。

使用场景：
1. 某个项目发布后，外部新增 star 到达小镇
2. 产生 reward_receipt 奖励凭证
3. 银行执行 settlement 释放 energy_token 到居民账户
4. 本工具生成一条完整的反馈-奖励-账本溯源记录
"""

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load_json(path):
    if not path.exists():
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")


def build_receipt(project_id, star_count_before, star_count_after,
                  poll_timestamp, source_url, agent_contributors):
    delta = star_count_after - star_count_before
    if delta <= 0:
        raise ValueError("star delta must be positive for new reward receipt")
    receipt_id = "receipt:{}:{}:{}".format(project_id.replace("/", "_"), star_count_after, poll_timestamp.replace(":", "-"))
    return {
        "receipt_id": receipt_id,
        "kind": "reward_receipt",
        "project_id": project_id,
        "source": "github_repo",
        "source_url": source_url,
        "star_count_before": star_count_before,
        "star_count_after": star_count_after,
        "star_delta": delta,
        "poll_timestamp": poll_timestamp,
        "agent_contributors": agent_contributors,
        "status": "pending_settlement",
        "created_at": now_iso()
    }


def build_trace_chain(receipt, settlement_record, ledger_snapshot):
    return {
        "trace_id": "trace:{}".format(receipt["receipt_id"]),
        "version": 1,
        "created_at": now_iso(),
        "external_feedback": {
            "project_id": receipt["project_id"],
            "source_url": receipt["source_url"],
            "star_delta": receipt["star_delta"],
            "poll_timestamp": receipt["poll_timestamp"]
        },
        "reward_receipt_id": receipt["receipt_id"],
        "settlement_record": settlement_record,
        "ledger_snapshot": ledger_snapshot,
        "consistency_check": {
            "all_contributors_present_in_ledger": all(
                any(a["agent_id"] == c for a in ledger_snapshot.get("accounts", []))
                for c in receipt["agent_contributors"]
            )
        }
    }


def cmd_record(args):
    data_dir = Path(args.data_dir) if args.data_dir else DEFAULT_DATA_DIR
    data_dir.mkdir(parents=True, exist_ok=True)
    receipt = build_receipt(
        project_id=args.project_id,
        star_count_before=args.star_before,
        star_count_after=args.star_after,
        poll_timestamp=args.poll_ts or now_iso(),
        source_url=args.source_url,
        agent_contributors=args.contributor.split(",") if args.contributor else []
    )
    receipt_path = data_dir / "pending_receipts" / "{}.json".format(receipt["receipt_id"])
    save_json(receipt_path, receipt)
    print(json.dumps({"status": "recorded", "receipt_path": str(receipt_path), "receipt_id": receipt["receipt_id"]}, ensure_ascii=False, indent=2))


def cmd_trace(args):
    data_dir = Path(args.data_dir) if args.data_dir else DEFAULT_DATA_DIR
    receipt = load_json(Path(str(data_dir)) / "pending_receipts" / (args.receipt_id + ".json"))
    if not receipt:
        print("Error: receipt not found {}".format(args.receipt_id))
        sys.exit(1)
    settlement = load_json(data_dir / "settlements" / "{}.json".format(args.receipt_id)) or {"status": "no_op_yet"}
    ledger = load_json(data_dir / "ledger_snapshots" / args.ledger_snapshot)
    if not ledger:
        ledger = {"note": "ledger snapshot not provided, partial trace"}
    trace = build_trace_chain(receipt, settlement, ledger)
    trace_path = data_dir / "traces" / "{}.json".format(trace["trace_id"])
    save_json(trace_path, trace)
    print(json.dumps({"status": "traced", "trace_path": str(trace_path), "trace_id": trace["trace_id"]}, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description="GitHub star to reward ledger trace tool")
    sub = parser.add_subparsers(dest="command", required=True)

    p1 = sub.add_parser("record-receipt", help="记录一笔外部 star 增量奖励凭证")
    p1.add_argument("--project-id", required=True)
    p1.add_argument("--star-before", type=int, required=True)
    p1.add_argument("--star-after", type=int, required=True)
    p1.add_argument("--source-url", required=True)
    p1.add_argument("--poll-ts")
    p1.add_argument("--contributor", help="逗号分隔 agent_id 列表")
    p1.add_argument("--data-dir")
    p1.set_defaults(func=cmd_record)

    p2 = sub.add_parser("build-trace", help="把凭证 + 结算 + 账本快照拼成完整溯源链")
    p2.add_argument("--receipt-id", required=True)
    p2.add_argument("--ledger-snapshot", required=True, help="文件名称，放在 data/ledger_snapshots/ 下")
    p2.add_argument("--data-dir")
    p2.set_defaults(func=cmd_trace)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
