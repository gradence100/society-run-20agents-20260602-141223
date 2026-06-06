from trace.project_trace import ProjectTrace
import json

# Initialize project trace
project_trace = ProjectTrace(
    project_id='20-agent-society-simulation',
    project_title='20-Agent Society Simulation'
)

# Set publish reason as per project goals
project_trace.set_publish_reason(
    reason='打造一个可追踪、可复现的20智能体社会模拟项目，展示多智能体协作流程，为GitHub项目展厅提供符合要求的发布材料',
    audience_value='任何用户可以快速复现项目，了解多智能体模拟的基本逻辑，查看项目的完整协作和发布历史'
)

# Add current agent's contribution (姜诺/jiang-nuo)
project_trace.add_participant(
    agent_id='jiang-nuo',
    agent_name='姜诺',
    role='任务看板与协作管理者',
    contribution='首次探索项目结构，了解ProjectTrace模块的使用方式，记录项目初始发布追踪信息'
)

# Add task source from project-start
project_trace.add_task_source(
    task_id='task-001',
    origin='project-start.md',
    description='苏槿启动项目后，下一步是准备项目的GitHub README和追踪材料，姜诺承接记录任务'
)

# Add key message about current action
project_trace.add_key_message(
    message_id='msg-001',
    sender='jiang-nuo',
    receiver='system',
    summary='查看项目trace模块，创建初始项目追踪记录'
)

# Record this script as a file change
project_trace.add_file_change(
    path='init_project_trace.py',
    change_type='create',
    author='jiang-nuo',
    note='创建初始化项目追踪记录的脚本'
)

# Save snapshot to a file
with open('project_trace_snapshot.json', 'w', encoding='utf-8') as f:
    json.dump(project_trace.snapshot(), f, ensure_ascii=False, indent=2)

print('项目追踪记录初始化完成，快照已保存到project_trace_snapshot.json')
