#!/usr/bin/env python3
# Strategy B: Narrative & structure focus (like Shen Lan)
def narrative_task():
    tasks = [
        "梳理项目起源",
        "整理核心冲突",
        "设计观众叙事",
        "撰写发布说明",
        "整理验证证据"
    ]
    results = []
    for task in tasks:
        results.append(f"完成: {task}")
        import time
        time.sleep(0.5)
    return results

if __name__ == "__main__":
    output = narrative_task()
    print("\n".join(output))
