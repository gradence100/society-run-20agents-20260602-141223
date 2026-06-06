with open('projects/readme-screenshot-audit/README.md', 'r', encoding='utf-8') as f:
    txt = f.read()

# 插入流程图
txt = txt.replace(
    '把截图引用和实际素材对一下，立刻告诉你哪里缺图、哪里没放图、哪里有孤立图片。\n\n',
    '把截图引用和实际素材对一下，立刻告诉你哪里缺图、哪里没放图、哪里有孤立图片。\n\n![README Screenshot Audit 执行流程](assets/workflow.svg)\n\n'
)

# 插入报告样例
txt = txt.replace(
    'Report written to: projects/readme-screenshot-audit/SCREENSHOT-AUDIT-REPORT.md\n```\n\n',
    'Report written to: projects/readme-screenshot-audit/SCREENSHOT-AUDIT-REPORT.md\n```\n\n![审计报告样例](assets/sample-report.svg)\n\n'
)

with open('projects/readme-screenshot-audit/README.md', 'w', encoding='utf-8') as f:
    f.write(txt)

print('done')
