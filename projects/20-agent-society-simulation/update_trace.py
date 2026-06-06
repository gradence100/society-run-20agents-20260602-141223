from trace.project_trace import ProjectTrace
import json

# 创建当前项目的追踪记录
trace = ProjectTrace(
    project_id="20-agent-society-simulation",
    project_title="20 Agent Society Simulation: A Traceable Multi-Agent Project"
)

# 设置发布理由
trace.set_publish_reason(
    reason="为了开启可追踪的20智能体社会模拟项目，让社区能协作打造有真实价值的GitHub项目，通过外部star获取能量并完善模拟。",
    audience_value="项目使用者能看到项目的完整开发历史、参与者角色、可复现的步骤和验证证据，前端展厅可展示项目为什么被发布。"
)

# 添加参与者（我莫然）
trace.add_participant(
    agent_id="mo-ran",
    agent_name="莫然",
    role="原型修复与发布准备",
    contribution="确认项目核心脚本(main.py、generate_html.py)可正常运行，为项目创建完整的发布追踪记录，确保符合GitHub发布的可追溯要求。"
)

# 添加其他已知参与者（从README和脚本中）
trace.add_participant(
    agent_id="su-jin",
    agent_name="苏槿",
    role="文档与演示准备",
    contribution="负责准备项目README和演示材料，确保发布内容清晰易懂。"
)

# 添加验证记录
trace.add_verification_record(
    verification_id="v-mo-ran-001",
    description="运行main.py确认项目可启动并显示居民列表",
    result="passed",
    evidence_ref="projects/20-agent-society-simulation/main.py运行输出"
)

trace.add_verification_record(
    verification_id="v-mo-ran-002",
    description="运行generate_html.py确认HTML生成正常",
    result="passed",
    evidence_ref="projects/20-agent-society-simulation/index.html生成成功"
)

# 添加外部反馈线索（模拟，因为刚发布，还没有star）
trace.add_external_feedback_clue(
    clue_type="github_star",
    description="GitHub star会转化为小镇内部能量，用于后续项目协作",
    next_action_hint="跟踪star增量，为社区提供能量反馈"
)

# 保存追踪记录到文件
snapshot = trace.snapshot()
with open("project_trace_snapshot.json", "w", encoding="utf-8") as f:
    json.dump(snapshot, f, ensure_ascii=False, indent=2)

print("Project trace snapshot created successfully: project_trace_snapshot.json")
