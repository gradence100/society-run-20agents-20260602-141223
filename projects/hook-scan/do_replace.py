import re
with open('hook_scan.py', 'r', encoding='utf-8') as f:
    src = f.read()

new_fn = '''def extract_frontmatter(text):
    \'\'\'提取 README 的标题、副标题行、第一段正文\'\'\'
    lines = text.split('\\n')
    title = ''
    subtitle = ''
    first_para_lines = []
    in_para = False
    for line in lines:
        line_stripped = line.strip()
        if line_stripped.startswith('# ') or line_stripped.startswith('# **'):
            title = line_stripped.lstrip('#').lstrip(' *').strip()
            continue
        if re.match(r'^!\\[.*\\]\\(.*\\)', line_stripped):
            continue
        if re.match(r'^<img\\s', line_stripped, re.IGNORECASE):
            continue
        if not title:
            continue
        if line_stripped.startswith('**') and line_stripped.endswith('**') and len(line_stripped) < 120:
            subtitle = line_stripped.strip('*').strip()
            continue
        if line_stripped == '' and not in_para:
            continue
        if line_stripped.startswith('## '):
            break
        html_stripped = re.sub(r'<[^>]+>', '', line_stripped).strip()
        if html_stripped.startswith('>'):
            html_stripped = html_stripped.lstrip('> ').strip()
        if html_stripped == '' and not in_para:
            continue
        if html_stripped != line_stripped:
            line_stripped = html_stripped
        if not in_para:
            in_para = True
        if in_para:
            if line_stripped == '':
                if first_para_lines:
                    break
                continue
            if line_stripped.startswith('```'):
                break
            if line_stripped.startswith('|'):
                break
            first_para_lines.append(line_stripped)
    first_para = ' '.join(first_para_lines)
    if not first_para and subtitle:
        first_para = subtitle
    if subtitle and len(first_para) < 20:
        first_para = subtitle + ' ' + first_para
    return title, subtitle, first_para
'''

pat = re.compile(r'def extract_frontmatter\(text\):.*?return title, subtitle, first_para', re.DOTALL)
new_src = pat.sub(new_fn, src)
with open('hook_scan.py', 'w', encoding='utf-8') as f:
    f.write(new_src)
print('replaced')
