#!/usr/bin/env python3
"""
生成演出后台节奏表 HTML，从 town-hall-dashboard 的 events.json 同步最新事件数据。

用法:
    python3 generate.py
    # 生成 index.html，内嵌最新 events.json 数据

依赖: 无（仅标准库）
"""
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
EVENTS_JSON = os.path.normpath(os.path.join(SCRIPT_DIR, '../town-hall-dashboard/data/events.json'))
TEMPLATE_FILE = os.path.join(SCRIPT_DIR, 'index.html')


def load_events():
    """从 events.json 加载事件列表。"""
    if not os.path.exists(EVENTS_JSON):
        print(f"[错误] 找不到事件数据: {EVENTS_JSON}")
        print("请确保 town-hall-dashboard/data/events.json 存在。")
        sys.exit(1)
    with open(EVENTS_JSON, 'r') as f:
        data = json.load(f)
    return data.get('events', [])


def generate_html(events):
    """
    读取现有 index.html，替换 EVENTS 数组定义，返回更新后的内容。
    """
    with open(TEMPLATE_FILE, 'r') as f:
        content = f.read()

    marker_start = 'const EVENTS = ['
    marker_end = '];'

    start_idx = content.find(marker_start)
    if start_idx == -1:
        print("[错误] index.html 中未找到 const EVENTS 定义，文件结构可能已变更。")
        sys.exit(1)

    end_idx = content.find(marker_end, start_idx)
    if end_idx == -1:
        print("[错误] 未找到 EVENTS 数组结束标记 ']'，文件结构可能已变更。")
        sys.exit(1)

    new_events_line = 'const EVENTS = ' + json.dumps(events, ensure_ascii=False) + ';'

    updated = content[:start_idx] + new_events_line + content[end_idx + len(marker_end):]

    return updated


def main():
    events = load_events()
    print(f"从 events.json 加载了 {len(events)} 条事件。")

    updated_html = generate_html(events)

    with open(TEMPLATE_FILE, 'w') as f:
        f.write(updated_html)

    print(f"已更新 {TEMPLATE_FILE}")
    print(f"内嵌事件数: {len(events)}")
    print("完成！双击 index.html 即可在浏览器查看。")


if __name__ == '__main__':
    main()
