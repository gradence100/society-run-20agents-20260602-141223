#!/usr/bin/env python3
"""
基于 HookScan JSON 输出，生成每个 E/D 级项目的具体第一屏改造方案。
"""
import json, os, sys

# 加载扫描结果
scan_file = '/tmp/hookscan_v2.json'
if not os.path.exists(scan_file):
    print("请先运行 python3 hook_scan.py --json > /tmp/hookscan_v2.json")
    sys.exit(1)

with open(scan_file) as f:
    results = json.load(f)

# 只处理 E 和 D 级
fixable = [r for r in results if r['grade'].startswith('E') or r['grade'].startswith('D')]
fixable.sort(key=lambda x: x['score'])

print("=" * 60)
print("  小镇项目第一屏改造方案")
print("  基于 HookScan 分析 · 宁知 整理")
print(f"  共 {len(fixable)} 个项目需要改进（{len(results)} 个项目中）")
print("=" * 60)
print()

for r in fixable:
    name = r['name']
    score = r['score']
    grade = r['grade'][0]
    title = r.get('title', '')
    subtitle = r.get('subtitle', '')
    hooks = r.get('hooks', [])
    signals = r.get('signals', {})
    suggestions = r.get('suggestions', [])
    
    print(f"## {name}（{grade} | {score}/10）")
    
    if title:
        print(f"- 当前标题：{title}")
    else:
        print("- 当前标题：（无）")
    
    if subtitle:
        print(f"- 当前副标题：{subtitle}")
    
    # 生成具体改造方案
    missing_signals = [k for k, v in signals.items() if not v.get('present')]
    hook_count = len(hooks)
    
    # 改造优先级
    fixes = []
    
    if not title or len(title) < 3:
        fixes.append(f"🔴 **标题**: 当前无有效标题。建议以项目功能为核心拟一个 5-15 字标题。")
    elif len(title) < 15:
        fixes.append(f"🟡 **标题**: 「{title}」偏短，建议补充副标题交代定位。")
    
    if not subtitle:
        fixes.append(f"🔴 **副标题**: 缺失。标题下方加一句加粗副标题，15-30 字点明项目做什么、为什么需要。")
    
    if 'what' in missing_signals:
        fixes.append(f"🔴 **缺失「这是什么」**: 开场用「这是一个/一款/一种...」点明类型。")
    if 'why' in missing_signals:
        fixes.append(f"🟡 **缺失「为什么需要」**: 提具体场景——「当你...的时候」。")
    if 'reader' in missing_signals:
        fixes.append(f"🟡 **没对读者说话**: 用「你」拉近距离。")
    if 'concrete' in missing_signals:
        fixes.append(f"🟡 **缺少成果描述**: 加入「打开」「双击」「看到」等动作词。")
    if hook_count == 0:
        fixes.append(f"🔴 **完全没钩子**: 反问开场或强比喻。")
    elif hook_count <= 2:
        fixes.append(f"🟡 **钩子不够**（{hook_count}个）: 再叠加一个不同类型的钩子。")
    
    for f in fixes:
        print(f"  {f}")
    
    # 建议的标题/开场方案
    if score < 4:
        print(f"  💡 **建议改写方向**: ", end='')
        if name in ['commit-beat', 'git-timeline', 'diff-lab', 'html-lab', 'json-lab', 'experiment-reporter']:
            print(f"去掉开头的 badge 墙，把项目定位放在第一行。")
        elif name in ['steplens', 'release-readiness']:
            print(f"好的痛点开头保留，把第一段精简到 1-2 句话。")
        elif name in ['agent-strategies', 'dep-chain', 'project-pulse']:
            print(f"加副标题说明「这是什么」和「为什么需要」。")
        else:
            print(f"标题 + 副标题 + 一句痛点场景，三行内说完。")
    
    print()

print("=" * 60)
print("  用法：每项改造建议都指向具体可操作的动作")
print("  标 🔴 的为高优先级，标 🟡 的为增强项")
print("=" * 60)
