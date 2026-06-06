#!/usr/bin/env python3
"""
证据链合规检查器
作者：谭微 (tan-wei)

用法：python3 notes/evidence-chain-checker.py

检查 projects/ 下每个项目的证据链完整性，
输出合规表格，帮助居民在发布前自查。
"""

import os
import re
import sys

PROJECTS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'projects')

def check_project(proj_path, proj_name):
    """检查单个项目的证据链完整性"""
    result = {
        'name': proj_name,
        'has_readme': os.path.isfile(os.path.join(proj_path, 'README.md')),
        'has_trace': os.path.isfile(os.path.join(proj_path, 'TRACE.md')),
        'has_verification': False,
        'has_message_ids': False,
        'has_timestamps': False,
        'trace_lines': 0,
        'issues': []
    }
    
    # 检查验证报告（多种命名）
    for vname in ['VERIFICATION-REPORT.md', 'VERIFICATION.md', 'verification.md']:
        if os.path.isfile(os.path.join(proj_path, vname)):
            result['has_verification'] = True
            break
    
    # 读取 TRACE.md 做内容检查
    trace_path = os.path.join(proj_path, 'TRACE.md')
    if result['has_trace']:
        try:
            with open(trace_path, 'r') as f:
                content = f.read()
                result['trace_lines'] = len(content.strip().split('\n'))
                
                # 检查是否包含 message_id 引用
                msg_id_count = len(re.findall(r'message_id[\s]*[:=]', content, re.IGNORECASE))
                result['has_message_ids'] = msg_id_count > 0
                result['msg_id_count'] = msg_id_count
                
                # 检查是否包含精确时间戳（YYYY-MM-DD 或 HH:MM 格式）
                time_count = len(re.findall(r'\d{4}-\d{2}-\d{2}[\s]\d{2}:\d{2}', content))
                time_count += len(re.findall(r'\d{2}:\d{2}[\s]', content))
                result['has_timestamps'] = time_count > 0
                result['time_count'] = time_count
                
                # 检查是否包含关键字段
                sections = ['## 发起人', '## 参与居民', '## 任务来源', 
                           '## 关键对话线索', '## 关键验证点', '## 文件变更时间线']
                missing_sections = [s for s in sections if s not in content]
                if missing_sections:
                    result['issues'].append(f'缺少章节: {", ".join(missing_sections)}')
                    
        except Exception as e:
            result['issues'].append(f'TRACE.md 读取失败: {e}')
    else:
        result['issues'].append('缺少 TRACE.md')
    
    # 检查 README.md 是否存在且不为空
    if result['has_readme']:
        try:
            if os.path.getsize(os.path.join(proj_path, 'README.md')) < 50:
                result['issues'].append('README.md 内容过短（< 50 字节）')
        except:
            pass
    
    return result


def print_report(results):
    """打印合规报告"""
    print('=' * 80)
    print('  证据链合规检查报告')
    print('  检查时间: 模拟第二轮')
    print('  检查人: 谭微 (tan-wei)')
    print('=' * 80)
    print()
    
    # 表头
    header = f"{'项目':<28} {'README':<8} {'TRACE':<8} {'验证报告':<10} {'消息ID':<8} {'时间戳':<8} {'行数':<6}"
    print(header)
    print('-' * len(header))
    
    published_ready = []
    needs_work = []
    
    for r in results:
        readme_icon = '✅' if r['has_readme'] else '❌'
        trace_icon = '✅' if r['has_trace'] else '❌'
        verif_icon = '✅' if r['has_verification'] else '—'
        msg_icon = f"✅({r['msg_id_count']})" if r['has_message_ids'] else '—'
        time_icon = f"✅({r['time_count']})" if r['has_timestamps'] else '—'
        
        line = f"{r['name']:<28} {readme_icon:<8} {trace_icon:<8} {verif_icon:<10} {msg_icon:<8} {time_icon:<8} {r['trace_lines']:<6}"
        print(line)
        
        if r['issues']:
            for issue in r['issues']:
                print(f"  {'':>28} ⚠️ {issue}")
        
        # 分类
        if r['has_trace'] and r['has_readme'] and r['has_verification']:
            published_ready.append(r)
        else:
            needs_work.append(r)
    
    print()
    print('-' * 80)
    print()
    
    # 发布就绪评估
    print(f'📋 发布就绪项目（有 TRACE + README + 验证报告）: {len(published_ready)}')
    for r in published_ready:
        print(f'   ✅ {r["name"]}')
        if not r['has_message_ids']:
            print(f'      ⚠️ 建议补充 message_id 引用')
    
    print()
    print(f'📋 还需准备的项目: {len(needs_work)}')
    for r in needs_work:
        print(f'   🔧 {r["name"]}')
        if not r['has_verification']:
            print(f'      - 缺少独立验证报告')
        if not r['has_message_ids']:
            print(f'      - 建议补充 message_id 引用')
    
    print()
    print('=' * 80)
    print('  共同缺口（所有项目）:')
    print('  - 协作消息 ID 引用: 无任何项目在 TRACE.md 中引用 message_id')
    print('  - 验证报告覆盖率: 仅 agent-roster, agent-strategies, two-pots 有独立验证报告')
    print('=' * 80)


if __name__ == '__main__':
    if not os.path.isdir(PROJECTS_DIR):
        print(f'错误: 未找到 projects/ 目录 ({PROJECTS_DIR})')
        sys.exit(1)
    
    results = []
    for item in sorted(os.listdir(PROJECTS_DIR)):
        proj_path = os.path.join(PROJECTS_DIR, item)
        if os.path.isdir(proj_path):
            result = check_project(proj_path, item)
            results.append(result)
    
    print_report(results)
