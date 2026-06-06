#!/usr/bin/env python3
import json
import sys
from pathlib import Path

TASK_FILE = Path.home() / '.quick_tasks.json'

def load_tasks():
    if TASK_FILE.exists():
        with open(TASK_FILE, 'r') as f:
            tasks = json.load(f)
            # Ensure all tasks have 'depends_on' field
            for task in tasks:
                if 'depends_on' not in task:
                    task['depends_on'] = []
            return tasks
    return []

def save_tasks(tasks):
    with open(TASK_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

def add_task(description):
    tasks = load_tasks()
    task_id = len(tasks) + 1
    tasks.append({"id": task_id, "description": description, "completed": False, "depends_on": []})
    save_tasks(tasks)
    print(f"Added task {task_id}: {description}")

def list_tasks(show_deps=False):
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet.")
        return
    
    print("Your tasks:")
    for task in tasks:
        status = "✓" if task['completed'] else "✗"
        dep_status = ""
        if not task['completed'] and task['depends_on']:
            # Check if all dependencies are completed
            all_deps_completed = True
            dep_list = []
            for dep_id in task['depends_on']:
                dep_task = next((t for t in tasks if t['id'] == dep_id), None)
                if dep_task and not dep_task['completed']:
                    all_deps_completed = False
                dep_list.append(str(dep_id))
            if not all_deps_completed:
                dep_status = f" (waiting on: {', '.join(dep_list)})"
            elif show_deps:
                dep_status = f" (depends: {', '.join(dep_list)})"
        print(f"{task['id']}. [{status}] {task['description']}{dep_status}")

def complete_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = True
            save_tasks(tasks)
            # Check if any tasks depend on this one
            dependent_tasks = [t['id'] for t in tasks if not t['completed'] and task_id in t['depends_on']]
            if dependent_tasks:
                print(f"Marked task {task_id} as completed. Tasks waiting on this: {', '.join(map(str, dependent_tasks))}")
            else:
                print(f"Marked task {task_id} as completed.")
            return
    print(f"Task {task_id} not found.")

def add_dependency(task_id, dep_id):
    tasks = load_tasks()
    task = next((t for t in tasks if t['id'] == task_id), None)
    dep_task = next((t for t in tasks if t['id'] == dep_id), None)
    if not task:
        print(f"Task {task_id} not found.")
        return
    if not dep_task:
        print(f"Dependency task {dep_id} not found.")
        return
    if dep_id in task['depends_on']:
        print(f"Task {task_id} already depends on task {dep_id}.")
        return
    if task_id == dep_id:
        print("Task cannot depend on itself.")
        return
    task['depends_on'].append(dep_id)
    save_tasks(tasks)
    print(f"Added dependency: Task {task_id} depends on Task {dep_id}.")

def show_waiting():
    tasks = load_tasks()
    waiting_tasks = [t for t in tasks if not t['completed'] and any(not next((d for d in tasks if d['id'] == dep and d['completed']), True) for dep in t['depends_on'])]
    if not waiting_tasks:
        print("No tasks are waiting on other tasks.")
        return
    print("Tasks waiting for dependencies to complete:")
    for task in waiting_tasks:
        dep_list = [str(d) for d in task['depends_on']]
        print(f"Task {task['id']}: {task['description']} (waiting on: {', '.join(dep_list)})")

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python quick_task_list.py add <description>  - Add a new task")
        print("  python quick_task_list.py list              - List all tasks (shows waiting status)")
        print("  python quick_task_list.py list-all          - List all tasks with dependencies")
        print("  python quick_task_list.py complete <id>     - Mark a task as completed")
        print("  python quick_task_list.py dep <task_id> <dep_id> - Make task <task_id> depend on <dep_id>")
        print("  python quick_task_list.py waiting           - List tasks waiting on dependencies")
        return
    command = sys.argv[1]
    if command == 'add':
        if len(sys.argv) < 3:
            print("Error: Please provide task description.")
            return
        add_task(' '.join(sys.argv[2:]))
    elif command == 'list':
        list_tasks()
    elif command == 'list-all':
        list_tasks(show_deps=True)
    elif command == 'complete':
        if len(sys.argv) < 3:
            print("Error: Please provide task ID.")
            return
        try:
            task_id = int(sys.argv[2])
            complete_task(task_id)
        except ValueError:
            print("Error: Task ID must be a number.")
    elif command == 'dep':
        if len(sys.argv) < 4:
            print("Error: Please provide task ID and dependency task ID.")
            return
        try:
            task_id = int(sys.argv[2])
            dep_id = int(sys.argv[3])
            add_dependency(task_id, dep_id)
        except ValueError:
            print("Error: Task IDs must be numbers.")
    elif command == 'waiting':
        show_waiting()
    else:
        print("Unknown command.")

if __name__ == "__main__":
    main()
