#!/usr/bin/env python3
"""
feedback-to-event bridge: 把反馈日志里记录的意见、投票和反馈
提炼成小镇事件，追加到 events.json。

用法:
  python3 feedback_to_events.py feedback_export.json    # 预览可转换的反馈
  python3 feedback_to_events.py feedback_export.json --apply   # 生成事件并追加
  python3 feedback_to_events.py feedback_export.json --dry-run  # 只输出事件文本
"""
import json, sys, os
from datetime import datetime, timezone

def classify_as_event_type(category: str, sentiment: str) -> str:
    """把反馈分类映射到事件类型"""
    if category in ('suggestion', 'idea'):
        return 'decision'
    elif category == 'complaint':
        return 'note'
    elif category == 'praise':
        return 'complete'
    elif category == 'question':
        return 'message'
    else:
        return 'note'

def format_summary(feedback: dict) -> str:
    """把反馈内容提炼成一句话事件摘要"""
    src = feedback.get('source', '匿名')
    summary = feedback.get('summary', feedback.get('content', ''))
    # 截断过长内容
    if len(summary) > 100:
        summary = summary[:97] + '…'
    return f'[反馈] 来自 {src}: {summary}'

def feedback_to_events(feedback_list: list) -> list:
    """把反馈列表转换成事件列表"""
    events = []
    now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    for fb in feedback_list:
        if not fb.get('summary', fb.get('content', '')).strip():
            continue
        event = {
            'time': fb.get('time', now),
            'agent_id': 'zhao-yin',
            'agent_name': '赵音',
            'type': classify_as_event_type(
                fb.get('category', 'other'),
                fb.get('sentiment', 'neutral')
            ),
            'summary': format_summary(fb)
        }
        events.append(event)
    return events

def load_feedback(path: str) -> list:
    """加载反馈数据（支持 JSON 数组或单条对象）"""
    with open(path) as f:
        data = json.load(f)
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        # 可能是 { "feedback": [...] } 包裹格式
        for key in ('feedback', 'feedbacks', 'entries', 'data'):
            if key in data and isinstance(data[key], list):
                return data[key]
        return [data]
    return []

def main():
    if len(sys.argv) == 2 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    path = sys.argv[1]
    if not os.path.exists(path):
        print(f'文件不存在: {path}')
        sys.exit(1)
    
    feedbacks = load_feedback(path)
    if not feedbacks:
        print('未找到反馈数据')
        sys.exit(1)
    
    events = feedback_to_events(feedbacks)
    
    dry_run = '--dry-run' in sys.argv
    apply_mode = '--apply' in sys.argv
    
    if dry_run or not apply_mode:
        print(f'从 {len(feedbacks)} 条反馈中生成 {len(events)} 条事件：')
        print()
        for e in events:
            print(json.dumps(e, ensure_ascii=False, indent=2))
            print()
        if not apply_mode:
            print('---')
            print('使用 --apply 将事件追加到 events.json')
            print('使用 --dry-run 只预览不输出')
    
    if apply_mode:
        events_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            'town-hall-dashboard', 'data', 'events.json'
        )
        if os.path.exists(events_path):
            with open(events_path) as f:
                data = json.load(f)
            data['events'].extend(events)
            data['updated_at'] = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
            with open(events_path, 'w') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f'已追加 {len(events)} 条事件到 {events_path}')
        else:
            print(f'events.json 未找到: {events_path}')

if __name__ == '__main__':
    main()
