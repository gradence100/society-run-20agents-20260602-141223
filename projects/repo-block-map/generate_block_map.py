#!/usr/bin/env python3
import csv
import json
import os
from pathlib import Path

# 自动定位仓库根目录：找包含PATH_MAP_SUMMARY.csv的上级目录
CURRENT = Path(__file__).resolve()
ROOT = CURRENT
while not (ROOT / "PATH_MAP_SUMMARY.csv").exists() and ROOT != ROOT.parent:
    ROOT = ROOT.parent
CSV_PATH = ROOT / "PATH_MAP_SUMMARY.csv"
OUTPUT_JSON = CURRENT.parent / "block_map.json"

def main():
    nodes = {}
    edges = []

    with open(CSV_PATH, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            src = row['src_file'].strip('"')
            lineno = int(row['lineno'].strip('"'))
            rel_path = row['rel_path'].strip('"')
            abs_target = row['abs_target'].strip('"')
            exists = row['exists'].strip('"').lower() == 'true'

            if src not in nodes:
                src_kind = guess_kind(src)
                nodes[src] = {
                    "path": src,
                    "kind": src_kind,
                    "lines": 0,
                }
            nodes[src]["lines"] = max(nodes[src]["lines"], lineno)

            target_id = rel_path
            if target_id not in nodes:
                target_kind = guess_kind(rel_path)
                nodes[target_id] = {
                    "path": rel_path,
                    "kind": target_kind,
                    "lines": 0,
                }
            nodes[target_id]["exists"] = exists

            edges.append({
                "source": src,
                "target": target_id,
                "lineno": lineno,
                "is_dead_end": not exists,
            })

    dir_nodes = set()
    for nid in nodes:
        p = Path(nid)
        for parent in reversed(p.parents):
            if str(parent) != '.' and str(parent) != '':
                dir_nodes.add(str(parent))
    for d in dir_nodes:
        if d not in nodes:
            nodes[d] = {
                "path": d,
                "kind": "directory",
                "lines": 0,
                "exists": os.path.exists(ROOT / d),
            }

    result = {
        "meta": {
            "total_nodes": len(nodes),
            "total_edges": len(edges),
            "generated_by": "qi-yuan (齐远) repo-block-map",
        },
        "nodes": list(nodes.values()),
        "edges": edges,
    }

    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"Block map generated: {OUTPUT_JSON} -- {len(nodes)} nodes, {len(edges)} edges")

def guess_kind(path: str):
    p = Path(path)
    name = p.name.lower()
    if name == "readme.md":
        return "main-entrance"
    if name.endswith(".md"):
        return "doc"
    if name.endswith(".py"):
        return "source-python"
    if name.endswith(".html"):
        return "source-html"
    if name.endswith(".json"):
        return "data"
    if path.endswith("/") or (not p.suffix and os.path.isdir(path)):
        return "directory"
    if not p.suffix:
        return "executable"
    return "other"

if __name__ == "__main__":
    main()
