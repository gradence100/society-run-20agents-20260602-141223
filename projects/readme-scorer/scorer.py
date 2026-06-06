#!/usr/bin/env python3
"""
README First Impression Scorer - Core Scoring Engine

Implements the 20 scoring criteria defined in SCORING-STANDARDS.md.
Usage:
    python3 scorer.py <readme.md>              # Score one file
    python3 scorer.py <readme.md> --format json  # JSON output
    python3 scorer.py --batch projects/*/README.md  # Batch mode
"""

import re
import json
import sys
import os

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def read_file(path):
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        return f.read()

def first_n_chars(text, n=500):
    return text[:n]

def first_n_lines(text, n=40):
    lines = text.split('\n')
    return lines[:n]

def count_info_elements(first_40_lines):
    """Count distinct info elements in the first 40 lines."""
    text = '\n'.join(first_40_lines)
    count = 0
    # title
    if re.search(r'^#\s+', text, re.MULTILINE):
        count += 1
    # subtitle or tagline
    if re.search(r'^##?\s+', text, re.MULTILINE):
        count += 1
    # code block (command)
    if re.search(r'```', text):
        count += 1
    # image
    if re.search(r'!\[.*?\]\(.*?\)', text):
        count += 1
    # badge
    if re.search(r'!\[.*?\]\(https?://(?:img\.shields\.io|badge\..*?)\)', text):
        count += 1
    # bullet feature list
    if re.search(r'^\s*[-*+]\s+\*\*?[^*]+\*\*?', text, re.MULTILINE):
        count += 1
    return count

def count_code_blocks(text):
    return len(re.findall(r'```(\w*)', text))

def has_output_after_code(text):
    """Check if code blocks are followed by output (# Output or example result)."""
    # Look for comment lines containing 'output' or example result patterns after code blocks
    return bool(re.search(r'#\s*(输出|Output|result|=>)', text, re.IGNORECASE))

# ---------------------------------------------------------------------------
# Dimension 1: First-Screen Appeal (5 items)
# ---------------------------------------------------------------------------

def score_title(text):
    """1.1 Title clarity"""
    lines = text.strip().split('\n')
    title_line = ''
    for line in lines:
        if line.startswith('# ') and not line.startswith('## '):
            title_line = line
            break
    
    if not title_line:
        return 0.0, '无 H1 标题'
    
    title_text = title_line.lstrip('# ').strip()
    
    # Check if title has project name + value
    has_separator = bool(re.search(r'[—\-–:：]', title_text))
    has_emoji_title = bool(re.search(r'[📝🔧🛠⚡🚀📊📋🎯🖥💻🧰📦🔍🧪📄🔗📁🗂💾⚙📐📏🔬📈📉🎨🖌]', title_text))
    has_icon_prefix = bool(re.search(r'^[📝🔧🛠⚡🚀📊📋🎯🖥💻🧰📦🔍🧪📄🔗📁🗂💾⚙📐📏🔬📈📉🎨🖌]', title_text))
    
    # Check subtitle/second line after title
    subtitle = ''
    for i, line in enumerate(lines):
        if line.startswith('# ') and not line.startswith('## '):
            # Look at next non-empty line
            for j in range(i+1, min(i+5, len(lines))):
                if lines[j].strip():
                    subtitle = lines[j].strip()
                    break
            break
    
    has_subtitle = len(subtitle) > 10 and not subtitle.startswith('#')
    
    # Check if title describes what the project is
    is_descriptive = len(title_text) > 5 and (has_separator or has_subtitle or has_emoji_title)
    
    if is_descriptive and has_subtitle:
        return 1.0, f'标题明确，有副标题说明用途: "{title_text}"'
    elif is_descriptive:
        return 0.5, f'标题有意义但缺少有效副标题: "{title_text}"'
    else:
        return 0.0, f'标题不够明确: "{title_text}"'

def score_pain_hook(text):
    """1.2 Pain-point hook in first 500 chars"""
    first_500 = first_n_chars(text, 500)
    
    pain_keywords = [
        '再也不用', '你是不是', '痛点', '麻烦', '费时', '繁琐', '重复',
        '痛点', '头疼', '困扰', '难', '烦', '麻烦', '痛点', '痛点',
        'struggle', 'pain', 'annoying', 'tedious', 'boring',
        'ever', 'have you', 'tired of', 'enough of',
        'stop', 'wasting', 'manually'
    ]
    
    matched = [kw for kw in pain_keywords if kw.lower() in first_500.lower()]
    
    # Also check for scenario narrative - a sentence describing a concrete problem
    scenario_pattern = r'(当[^。]*时|每次[^。]*都|如果你[^。]*|when[^.]*you|if[^.]*you|after[^.]*you)'
    has_scenario = bool(re.search(scenario_pattern, first_500, re.IGNORECASE))
    
    if len(matched) >= 2 or (len(matched) >= 1 and has_scenario):
        return 1.0, f'痛点明确（匹配 {len(matched)} 个关键词）'
    elif len(matched) >= 1 or has_scenario:
        return 0.5, '提到问题但不够具体'
    else:
        return 0.0, '未发现痛点描述'

def score_quickstart_visible(text):
    """1.3 Quick Start visible near top"""
    lines = text.split('\n')
    
    qs_patterns = [
        '快速开始', 'Quick Start', '快速上手', '安装', 'Usage',
        '使用', 'Getting Started', 'Installation', '运行', '试用'
    ]
    
    first_h2_pos = None
    qs_pos = None
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith('## '):
            if first_h2_pos is None:
                first_h2_pos = i
            for pat in qs_patterns:
                if pat.lower() in stripped.lower():
                    qs_pos = i
                    break
        if qs_pos is not None:
            break
    
    if qs_pos is None:
        return 0.0, '未找到 Quick Start 段落'
    
    # Check if there's a code block within 10 lines of Quick Start heading
    qs_section = '\n'.join(lines[qs_pos:qs_pos+15])
    has_command = bool(re.search(r'```', qs_section))
    
    if qs_pos <= 10 and has_command:
        return 1.0, f'Quick Start 在顶部附近（第 {qs_pos+1} 行），包含可执行命令'
    elif qs_pos <= 20:
        return 0.5, f'Quick Start 位置靠下（第 {qs_pos+1} 行）'
    else:
        return 0.3, f'Quick Start 位置太深（第 {qs_pos+1} 行）'

def score_screenshot(text):
    """1.4 Screenshot/diagram presence"""
    # Match image markdown: ![alt](path)
    images = re.findall(r'!\[.*?\]\(.*?\)', text)
    
    if not images:
        return 0.0, '无截图或图示'
    
    # Check position of first image
    first_img_pos = text.find(images[0])
    lines_before = text[:first_img_pos].count('\n')
    
    if lines_before <= 30:
        return 1.0, f'有截图/图示，放在顶部附近（第 {lines_before+1} 行，共 {len(images)} 张）'
    else:
        return 0.5, f'有截图但位置靠后（第 {lines_before+1} 行）'

def score_info_density(text):
    """1.5 First-screen info density"""
    first_40 = first_n_lines(text, 40)
    count = count_info_elements(first_40)
    
    if count >= 4:
        return 1.0, f'首屏信息丰富（{count} 个信息元）'
    elif count >= 2:
        return 0.5, f'首屏信息密度一般（{count} 个信息元）'
    else:
        return 0.0, f'首屏信息太少（{count} 个信息元）'

# ---------------------------------------------------------------------------
# Dimension 2: Structure Clarity (4 items)
# ---------------------------------------------------------------------------

def score_info_hierarchy(text):
    """2.1 Information hierarchy"""
    lines = text.split('\n')
    
    # Look for executive summary / key features before detailed list
    summary_markers = [
        '核心功能', '主要特性', 'Capabilities at a glance', '功能亮点',
        'What is', 'Overview', '概览', '亮点'
    ]
    
    found_summary = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('## '):
            for marker in summary_markers:
                if marker.lower() in stripped.lower():
                    found_summary = True
                    break
        if found_summary:
            break
    
    if found_summary:
        return 1.0, '有核心功能摘要分层'
    
    # Check if there's a short intro paragraph before feature list
    h2_positions = [i for i, l in enumerate(lines) if l.strip().startswith('## ')]
    if len(h2_positions) >= 3:
        return 0.5, '有分层但缺少显式的核心功能摘要'
    else:
        return 0.0, '缺少信息层次'

def score_qs_position(text):
    """2.2 Quick Start position check"""
    lines = text.split('\n')
    qs_patterns = ['快速开始', 'Quick Start', '快速上手', 'Getting Started']
    
    first_h2 = None
    first_qs = None
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith('## '):
            if first_h2 is None:
                first_h2 = i
            for pat in qs_patterns:
                if pat.lower() in stripped.lower():
                    first_qs = i
                    break
        if first_h2 is not None and first_qs is not None:
            break
    
    if first_qs is None:
        return 0.0, '无 Quick Start 段落'
    
    if first_h2 is not None and first_qs == first_h2:
        return 1.0, 'Quick Start 是第一个二级标题'
    else:
        return 0.5, f'Quick Start 存在但不是第一个二级标题（第 {first_qs+1} 行）'

def score_examples_with_output(text):
    """2.3 Usage examples with output"""
    code_blocks = re.findall(r'```(\w*)\n(.*?)```', text, re.DOTALL)
    
    if not code_blocks:
        return 0.0, '无代码示例'
    
    has_output = has_output_after_code(text)
    
    if len(code_blocks) >= 2 and has_output:
        return 1.0, f'有 {len(code_blocks)} 个代码块，包含示例输出'
    elif len(code_blocks) >= 1:
        return 0.5, f'有 {len(code_blocks)} 个代码块，但无示例输出'
    else:
        return 0.0, '无使用示例'

def score_file_structure(text):
    """2.4 File structure conciseness"""
    lines = text.split('\n')
    
    # Look for tree-like structure (├── └── ── )
    tree_lines = [l for l in lines if '├──' in l or '└──' in l or '──' in l]
    
    if not tree_lines:
        return 0.0, '无文件结构说明'
    
    # Check if there are descriptions/comments alongside files
    has_descriptions = any(len(l.split('──')) >= 2 and '#' in l for l in tree_lines)
    
    if len(tree_lines) <= 15 and has_descriptions:
        return 1.0, f'文件结构简洁（{len(tree_lines)} 行），有关键文件说明'
    elif len(tree_lines) <= 15:
        return 0.5, f'有文件结构但缺少说明（{len(tree_lines)} 行）'
    else:
        return 0.3, f'文件结构过于详细（{len(tree_lines)} 行）'

# ---------------------------------------------------------------------------
# Dimension 3: Credibility (4 items)
# ---------------------------------------------------------------------------

def score_test_verification(text, project_dir=None):
    """3.1 Test/verification mention"""
    test_keywords = ['test', '验证', '测试', 'CI', 'pytest', 'unittest', 
                     'spec', 'coverage', '集成', '端到端', 'e2e']
    
    matched = [kw for kw in test_keywords if kw.lower() in text.lower()]
    
    # Check for CI badge
    has_badge = bool(re.search(r'!\[.*?\]\(https?://.*?(?:github\.com/.*?/actions|ci|codecov|coveralls)\)', text, re.IGNORECASE))
    
    if has_badge:
        return 1.0, '有 CI 状态徽章'
    elif len(matched) >= 2:
        return 1.0, f'提及测试/验证（匹配 {len(matched)} 个关键词）'
    elif len(matched) >= 1:
        return 0.5, f'简单提及测试（匹配 1 个关键词）'
    else:
        return 0.0, '未提及测试或验证'

def score_trace_record(text, project_dir=None):
    """3.2 Traceability record"""
    # Check for TRACE.md reference in README
    has_ref = bool(re.search(r'TRACE\.md|trace\.md|溯源|来源记录|traceability', text, re.IGNORECASE))
    
    # Check if TRACE.md exists in project directory
    if project_dir:
        trace_path = os.path.join(project_dir, 'TRACE.md')
        has_file = os.path.isfile(trace_path)
    else:
        has_file = False
    
    if has_ref and has_file:
        return 1.0, 'README 引用 TRACE.md 且文件存在'
    elif has_file:
        return 0.5, '目录下有 TRACE.md 但 README 未引用'
    elif has_ref:
        return 0.5, '提及溯源但无 TRACE.md 文件'
    else:
        return 0.0, '无从溯源记录'

def score_license(text):
    """3.3 License mention"""
    license_keywords = ['License', 'MIT', 'Apache', '许可', 'LICENSE',
                        'GPL', 'BSD', '开源协议', 'Apache-2.0', 'MIT License']
    
    matched = [kw for kw in license_keywords if kw in text]
    has_license_link = bool(re.search(r'\[.*?license.*?\]\(.*?\)|\[.*?许可.*?\]\(.*?\)', text, re.IGNORECASE))
    
    if len(matched) >= 2 or has_license_link:
        return 1.0, f'明确提及许可协议（匹配 {len(matched)} 个关键词）'
    elif len(matched) >= 1:
        return 0.5, f'提及许可但不完整'
    else:
        return 0.0, '未提及许可协议'

def score_maintainer_info(text):
    """3.4 Maintainer/contributor info"""
    maintainer_keywords = ['维护', 'Maintainer', '作者', '参与',
                           'Contributor', 'contributor', 'maintainer',
                           '参与居民', '维护人']
    
    matched = [kw for kw in maintainer_keywords if kw.lower() in text.lower()]
    
    has_status = bool(re.search(r'维护[状中]|active|maintain|当前状态|status', text, re.IGNORECASE))
    
    if len(matched) >= 2 and has_status:
        return 1.0, f'列出维护人且含维护状态（匹配 {len(matched)} 个关键词）'
    elif len(matched) >= 1:
        return 0.5, f'提及维护人但无维护状态'
    else:
        return 0.0, '无维护人信息'

# ---------------------------------------------------------------------------
# Dimension 4: Discoverability (3 items)
# ---------------------------------------------------------------------------

def score_search_keywords(text):
    """4.1 Search keyword coverage"""
    lines = text.split('\n')
    
    # Extract title and subtitle
    title_noun_phrases = []
    for line in lines[:10]:
        if line.startswith('#'):
            # Extract noun phrases: consecutive words/Chinese characters
            cleaned = re.sub(r'^#+\s*[📝🔧🛠⚡🚀📊📋🎯🖥💻🧰📦🔍🧪📄🔗📁🗂💾⚙📐📏🔬📈📉🎨🖌]?\s*', '', line)
            title_noun_phrases.append(cleaned)
    
    title_text = ' '.join(title_noun_phrases)
    
    # Check if title contains domain-specific searchable terms
    # Count meaningful words (over 2 chars in English, or Chinese content)
    meaningful = bool(re.search(r'[a-zA-Z]{3,}', title_text)) or bool(re.search(r'[\u4e00-\u9fff]{2,}', title_text))
    
    # Check for usage scenario keywords
    scenario_terms = ['tool', '工具', 'cli', 'generator', 'viewer', 'parser',
                      'formatter', 'validator', 'checker', 'analyzer', 'scanner']
    has_scenario_term = any(term in title_text.lower() for term in scenario_terms)
    
    if meaningful and has_scenario_term:
        return 1.0, f'标题含场景关键词和大类标记: "{title_text[:50]}"'
    elif meaningful:
        return 0.5, f'标题有意义但缺少场景/工具类型关键词'
    else:
        return 0.0, '标题缺少可搜索关键词'

def score_background(text):
    """4.2 Background/motivation"""
    bg_keywords = ['为什么', '背景', 'Why', 'Motivation', '适用场景',
                   '由来', '初衷', 'problem', 'motivation', '背景']
    
    # Check for a standalone background section
    lines = text.split('\n')
    has_section = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('## '):
            for kw in bg_keywords:
                if kw.lower() in stripped.lower():
                    has_section = True
                    break
        if has_section:
            break
    
    # Also check for story-like opening
    has_story = bool(re.search(r'(有一次|有一天|之前我在|I was|I used to|In my)', text[:500], re.IGNORECASE))
    
    if has_section and has_story:
        return 1.0, '有专设背景段落且含具体场景故事'
    elif has_section:
        return 0.5, '有背景段落但不够具体'
    elif has_story:
        return 0.5, '文中含场景描述但无专设背景段落'
    else:
        return 0.0, '无背景说明'

def score_outside_readable(text):
    """4.3 Readable outside town context"""
    internal_terms = ['小镇', '居民', 'agent', '智能体', '多智能体',
                      '社会模拟', '能量', '账本', '20-agent']
    
    matched = [term for term in internal_terms if term.lower() in text.lower()]
    
    # Count occurrences
    total_count = sum(text.lower().count(term.lower()) for term in internal_terms)
    total_words = len(text.split())
    density = total_count / max(total_words, 1) * 100
    
    if density < 0.5:
        return 1.0, f'内部术语密度低（{density:.1f}%），外部可读'
    elif density < 2:
        return 0.5, f'包含少量内部术语（密度 {density:.1f}%），大部分可理解'
    else:
        return 0.0, f'内部术语密度高（{density:.1f}%），依赖内部语境'

# ---------------------------------------------------------------------------
# Dimension 5: Format Quality (4 items)
# ---------------------------------------------------------------------------

def score_section_headers(text):
    """5.1 Section headers"""
    lines = text.split('\n')
    
    # Count headers of each level
    h2 = sum(1 for l in lines if l.strip().startswith('## ') and not l.strip().startswith('### '))
    h3 = sum(1 for l in lines if l.strip().startswith('### '))
    total_headers = h2 + h3
    
    # Check average paragraph length
    paragraphs = [l for l in lines if l.strip() and not l.strip().startswith('#') and not l.strip().startswith('```')]
    avg_para_len = sum(len(p) for p in paragraphs) / max(len(paragraphs), 1)
    
    if total_headers >= 4 and avg_para_len <= 300:
        return 1.0, f'标题层次清晰（{total_headers} 个二级/三级标题），段落长度适中'
    elif total_headers >= 2:
        return 0.5, f'有标题但层次偏少（{total_headers} 个）'
    else:
        return 0.0, f'分段标题不足（{total_headers} 个）'

def score_code_lang(text):
    """5.2 Code block language identifiers"""
    code_blocks = re.findall(r'```(\w*)', text)
    
    if not code_blocks:
        return 1.0, '无代码块（该项不适用，默认通过）'
    
    total = len(code_blocks)
    labeled = sum(1 for lang in code_blocks if lang.strip())
    ratio = labeled / total
    
    if ratio >= 0.9:
        return 1.0, f'代码块语言标识完整（{labeled}/{total}）'
    elif ratio >= 0.5:
        return 0.5, f'部分代码块缺语言标识（{labeled}/{total}）'
    else:
        return 0.0, f'大部分代码块缺语言标识（{labeled}/{total}）'

def score_links(text):
    """5.3 Link validity (syntax check)"""
    links = re.findall(r'\[(.*?)\]\(.*?\)', text)
    
    if not links:
        return 0.5, '无链接（中性）'
    
    # Check for broken Markdown link syntax
    malformed = re.findall(r'\[[^\]]+\]\((\s*)\)', text)
    
    if malformed:
        return 0.5, f'有 {len(malformed)} 个空链接'
    
    return 1.0, f'链接格式正确（共 {len(links)} 个链接）'

def score_comparison_verify(text):
    """5.4 Comparison/verification evidence"""
    verify_markers = ['验证', '对比', 'comparison', 'verification',
                      '证据', 'evidence', 'before', 'after', '实验结果',
                      'benchmark', '性能对比', 'vs', 'versus',
                      '测试报告', '测试结果']
    
    matched = [kw for kw in verify_markers if kw.lower() in text.lower()]
    
    # Check for comparison table
    has_table = bool(re.search(r'\|.*\|.*\|\n\|[-\s:|]+\|', text))
    
    if len(matched) >= 2 and has_table:
        return 1.0, f'有验证报告和对比表格（匹配 {len(matched)} 个关键词）'
    elif len(matched) >= 1:
        return 0.5, f'简单提及验证（匹配 {len(matched)} 个关键词）'
    else:
        return 0.0, '无对比验证信息'

# ---------------------------------------------------------------------------
# Main scoring engine
# ---------------------------------------------------------------------------

def score_readme(text, project_dir=None):
    """Score a README text against all 20 criteria.
    Returns a dict with dimension and item scores."""
    
    results = {
        'dimensions': {},
        'items': [],
        'total': 0.0,
        'max_total': 20.0,
        'grade': ''
    }
    
    # Dimension 1: First-Screen Appeal (5 items, 5 pts)
    d1_items = [
        ('1.1', '标题明确', score_title(text)),
        ('1.2', '痛点钩子', score_pain_hook(text)),
        ('1.3', 'Quick Start 可见', score_quickstart_visible(text)),
        ('1.4', '截图/图示', score_screenshot(text)),
        ('1.5', '首屏信息密度', score_info_density(text)),
    ]
    d1_score = sum(s for _, _, (s, _) in d1_items)
    
    # Dimension 2: Structure Clarity (4 items, 4 pts)
    d2_items = [
        ('2.1', '信息层次', score_info_hierarchy(text)),
        ('2.2', 'Quick Start 位置', score_qs_position(text)),
        ('2.3', '使用示例带输出', score_examples_with_output(text)),
        ('2.4', '文件结构简洁', score_file_structure(text)),
    ]
    d2_score = sum(s for _, _, (s, _) in d2_items)
    
    # Dimension 3: Credibility (4 items, 4 pts)
    d3_items = [
        ('3.1', '测试/验证说明', score_test_verification(text, project_dir)),
        ('3.2', '溯源记录', score_trace_record(text, project_dir)),
        ('3.3', '许可协议', score_license(text)),
        ('3.4', '维护人信息', score_maintainer_info(text)),
    ]
    d3_score = sum(s for _, _, (s, _) in d3_items)
    
    # Dimension 4: Discoverability (3 items, 3 pts)
    d4_items = [
        ('4.1', '搜索关键词覆盖', score_search_keywords(text)),
        ('4.2', '背景说明', score_background(text)),
        ('4.3', '脱离小镇语境可读', score_outside_readable(text)),
    ]
    d4_score = sum(s for _, _, (s, _) in d4_items)
    
    # Dimension 5: Format Quality (4 items, 4 pts)
    d5_items = [
        ('5.1', '分段标题', score_section_headers(text)),
        ('5.2', '代码块语言标识', score_code_lang(text)),
        ('5.3', '链接可用', score_links(text)),
        ('5.4', '对比验证维度', score_comparison_verify(text)),
    ]
    d5_score = sum(s for _, _, (s, _) in d5_items)
    
    # Assemble results
    all_items = [
        *[(d, n, s, r) for d, n, (s, r) in d1_items],
        *[(d, n, s, r) for d, n, (s, r) in d2_items],
        *[(d, n, s, r) for d, n, (s, r) in d3_items],
        *[(d, n, s, r) for d, n, (s, r) in d4_items],
        *[(d, n, s, r) for d, n, (s, r) in d5_items],
    ]
    
    for code, name, score, remark in all_items:
        results['items'].append({
            'code': code,
            'name': name,
            'score': score,
            'max_score': 1.0,
            'remark': remark
        })
    
    results['dimensions']['第一屏吸引力'] = {
        'score': d1_score, 'max': 5.0, 'items': 5
    }
    results['dimensions']['结构清晰度'] = {
        'score': d2_score, 'max': 4.0, 'items': 4
    }
    results['dimensions']['可信度'] = {
        'score': d3_score, 'max': 4.0, 'items': 4
    }
    results['dimensions']['可发现性'] = {
        'score': d4_score, 'max': 3.0, 'items': 3
    }
    results['dimensions']['格式规范'] = {
        'score': d5_score, 'max': 4.0, 'items': 4
    }
    
    results['total'] = d1_score + d2_score + d3_score + d4_score + d5_score
    results['max_total'] = 20.0
    
    # Grade
    pct = results['total'] / results['max_total'] * 100
    if pct >= 90:
        results['grade'] = 'A+'
    elif pct >= 80:
        results['grade'] = 'A'
    elif pct >= 70:
        results['grade'] = 'B+'
    elif pct >= 60:
        results['grade'] = 'B'
    elif pct >= 50:
        results['grade'] = 'C'
    else:
        results['grade'] = 'D'
    
    return results

# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def print_report(results):
    """Print a color-coded, dimension-grouped report."""
    GREEN = '[92m'
    YELLOW = '[93m'
    RED = '[91m'
    BOLD = '[1m'
    RESET = '[0m'
    DIM = '[2m'

    def color_for_score(s):
        return GREEN if s >= 0.8 else (YELLOW if s >= 0.4 else RED)

    print(f'{BOLD}{"=" * 56}{RESET}')
    print(f'{BOLD}   README 第一印象评分报告{RESET}')
    print(f'{BOLD}{"=" * 56}{RESET}')
    print()

    dim_order = ['第一屏吸引力', '结构清晰度', '可信度', '可发现性', '格式规范']
    dim_prefix = {'第一屏吸引力': '1', '结构清晰度': '2', '可信度': '3', '可发现性': '4', '格式规范': '5'}

    for dim_name in dim_order:
        dim_data = results['dimensions'].get(dim_name)
        if not dim_data:
            continue
        pct = dim_data['score'] / dim_data['max'] * 100 if dim_data['max'] > 0 else 0
        dim_color = GREEN if pct >= 70 else (YELLOW if pct >= 50 else RED)
        print(f'{BOLD}{dim_color}▌{dim_name}{RESET}  {dim_data["score"]:.1f} / {dim_data["max"]:.0f}  ({pct:.0f}%)')

        prefix = dim_prefix[dim_name]
        for item in results['items']:
            if not item['code'].startswith(prefix + '.'):
                continue
            c = color_for_score(item['score'])
            icon = '✔' if item['score'] >= 0.8 else ('◎' if item['score'] >= 0.4 else '✘')
            bar_len = 20
            filled = int(item['score'] * bar_len)
            bar = f'{c}{"█" * filled}{DIM}{"─" * (bar_len - filled)}{RESET}'
            print(f'  {c}{icon}{RESET} {item["code"]} {item["name"]}')
            print(f'     {bar}  {item["score"]:.1f}/1.0')
            if item['remark']:
                print(f'     {DIM}{item["remark"]}{RESET}')
        print()

    total_pct = results['total'] / results['max_total'] * 100
    grade_color = GREEN if total_pct >= 70 else (YELLOW if total_pct >= 50 else RED)
    print(f'{BOLD}{"=" * 56}{RESET}')
    print(f'{BOLD}总分: {results["total"]:.1f} / {results["max_total"]:.0f}  ({total_pct:.0f}%)  |  等级: {grade_color}{results["grade"]}{RESET}{BOLD}{RESET}')
    print(f'{BOLD}{"=" * 56}{RESET}')


def main():
    import argparse
    parser = argparse.ArgumentParser(description='README 第一印象评分器')
    parser.add_argument('path', nargs='?', help='README 文件路径')
    parser.add_argument('--format', choices=['text', 'json'], default='text',
                        help='输出格式')
    parser.add_argument('--batch', nargs='*', help='批量评分多个文件')
    
    args = parser.parse_args()
    
    if args.batch:
        all_results = {}
        for path in args.batch:
            text = read_file(path)
            project_dir = os.path.dirname(path)
            all_results[path] = score_readme(text, project_dir)
        
        if args.format == 'json':
            print(json.dumps(all_results, ensure_ascii=False, indent=2))
        else:
            for path, result in all_results.items():
                print(f'\n--- {path} ---')
                print_report(result)
        return
    
    if not args.path:
        # Read from stdin
        text = sys.stdin.read()
        result = score_readme(text)
    else:
        text = read_file(args.path)
        project_dir = os.path.dirname(os.path.abspath(args.path))
        result = score_readme(text, project_dir)
    
    if args.format == 'json':
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_report(result)

if __name__ == '__main__':
    main()
