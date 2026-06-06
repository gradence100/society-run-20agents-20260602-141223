import re

with open('hook_scan.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
skip_next = False
for ln in lines:
    if skip_next:
        skip_next = False
        continue
    if "line_stripped.startswith('---')" in ln:
        skip_next = True  # skip following break
        continue
    new_lines.append(ln)

with open('hook_scan.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)
print('fixed indentation')
