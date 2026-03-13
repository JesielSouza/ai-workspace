import json
import os
from datetime import datetime
from typing import Any


MAX_TASK_HISTORY = 20


def ensure_project_dir(project_name: str) -> str:
    project_dir = os.path.join("projects", project_name)
    outputs_dir = os.path.join(project_dir, "outputs")

    os.makedirs(project_dir, exist_ok=True)
    os.makedirs(outputs_dir, exist_ok=True)

    return project_dir


def ensure_project_memory(project_name: str) -> str:
    project_dir = ensure_project_dir(project_name)
    memory_file = os.path.join(project_dir, "memory.json")

    if not os.path.exists(memory_file):
        with open(memory_file, "w", encoding="utf-8") as f:
            json.dump(
                {
                    "project_name": project_name,
                    "created_at": datetime.now().isoformat(),
                    "updated_at": datetime.now().isoformat(),
                    "tasks": []
                },
                f,
                indent=2,
                ensure_ascii=False
            )

    return memory_file


def load_memory(project_name: str) -> dict[str, Any]:
    memory_file = ensure_project_memory(project_name)

    with open(memory_file, "r", encoding="utf-8") as f:
        return json.load(f)


def save_memory(project_name: str, data: dict[str, Any]) -> None:
    memory_file = ensure_project_memory(project_name)
    data["updated_at"] = datetime.now().isoformat()

    with open(memory_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def get_next_task_id(project_name: str) -> int:
    memory = load_memory(project_name)
    return len(memory.get("tasks", [])) + 1


def save_output_file(project_name: str, filename: str, content: str) -> str:
    project_dir = ensure_project_dir(project_name)
    file_path = os.path.join(project_dir, "outputs", filename)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

    return file_path


def save_project_file(project_name: str, filename: str, content: str) -> str:
    project_dir = ensure_project_dir(project_name)
    file_path = os.path.join(project_dir, filename)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

    return file_path


def extract_python_code(text: str) -> str:
    text = text.strip()

    if text.startswith("```python"):
        text = text[len("```python"):].strip()
    elif text.startswith("```"):
        text = text[len("```"):].strip()

    if text.endswith("```"):
        text = text[:-3].strip()

    return text


def truncate_task_history(tasks: list[dict[str, Any]], max_items: int = MAX_TASK_HISTORY) -> list[dict[str, Any]]:
    if len(tasks) <= max_items:
        return tasks
    return tasks[-max_items:]


def add_task_result(
    project_name: str,
    user_request: str,
    plan: str,
    code: str,
    review: str,
    improved_code: str,
    files: dict[str, str]
) -> None:
    memory = load_memory(project_name)

    memory.setdefault("tasks", [])
    memory["tasks"].append(
        {
            "id": get_next_task_id(project_name),
            "timestamp": datetime.now().isoformat(),
            "user_request": user_request,
            "plan": plan,
            "code": code,
            "review": review,
            "improved_code": improved_code,
            "files": files,
        }
    )

    memory["tasks"] = truncate_task_history(memory["tasks"])
    save_memory(project_name, memory)


def get_recent_tasks_context(project_name: str, limit: int = 3) -> str:
    memory = load_memory(project_name)
    tasks = memory.get("tasks", [])[-limit:]

    if not tasks:
        return "No previous task context."

    chunks = []

    for task in tasks:
        chunks.append(
            f"""
Task ID: {task.get("id", "")}
User request: {task.get("user_request", "")}
Plan: {task.get("plan", "")}
Review: {task.get("review", "")}
""".strip()
        )

    return "\n\n".join(chunks)