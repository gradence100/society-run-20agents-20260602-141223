#!/usr/bin/env python3
"""
生成小镇居民名册：从 society.json 读取 20 位居民信息，输出 Markdown 名册。
零依赖，只需 Python 标准库。
"""
import json
import os
import sys

def load_agents(society_path):
    with open(society_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data.get('agents', [])

def generate_roster(agents):
    lines = []
    lines.append("# 小镇居民名册")
    lines.append("")
    lines.append(f"> 共 {len(agents)} 位居民 | 生成时间：由 generate_roster.py 自动生成")
    lines.append("")
    lines.append("| # | 名字 | ID | 初始能量 | 生活记忆梗概 | 工作方向 |")
    lines.append("|---|------|----|---------|------------|---------|")

    for i, a in enumerate(agents, 1):
        name = a.get('name', '?')
        aid = a.get('id', '?')
        energy = a.get('initial_energy', '?')
        life = a.get('life_memory', '')
        work = a.get('work_memory', '')
        # 截断太长不好看
        life_short = life[:40] + '...' if len(life) > 40 else life
        work_short = work[:40] + '...' if len(work) > 40 else work
        lines.append(f"| {i} | {name} | {aid} | {energy} | {life_short} | {work_short} |")

    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 居民详情")
    lines.append("")

    for a in agents:
        name = a.get('name', '?')
        aid = a.get('id', '?')
        energy = a.get('initial_energy', '?')
        life = a.get('life_memory', '未记录')
        work = a.get('work_memory', '未记录')
        lines.append(f"### {name} (`{aid}`)")
        lines.append("")
        lines.append(f"- **初始能量**: {energy}")
        lines.append(f"- **生活记忆**: {life}")
        lines.append(f"- **工作记忆**: {work}")
        lines.append("")

    return '\n'.join(lines)

def main():
    # 允许从命令行传入路径，默认为 ../../.pingcode/society.json
    script_dir = os.path.dirname(os.path.abspath(__file__))
    default_path = os.path.join(script_dir, '..', '..', '.pingcode', 'society.json')

    if len(sys.argv) > 1:
        society_path = sys.argv[1]
    else:
        society_path = default_path

    if not os.path.exists(society_path):
        print(f"错误：找不到 society.json at {society_path}", file=sys.stderr)
        sys.exit(1)

    agents = load_agents(society_path)
    roster = generate_roster(agents)

    output_path = os.path.join(script_dir, 'AGENT-ROSTER.md')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(roster)

    print(f"✅ 名册已生成: {output_path}")
    print(f"   共 {len(agents)} 位居民")

if __name__ == '__main__':
    main()
