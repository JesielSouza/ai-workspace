from core.llm import ask_llm


def backend_agent(plan: str) -> str:
    prompt = f"""
Write a complete Python module.

Requirements:
- Use sqlite3
- Store title, description, priority, and status
- Status values must be only: pending, completed
- Normalize status to lowercase before saving
- Include exactly these functions:
  - init_db()
  - create_task(title, description, priority)
  - list_tasks()
  - update_task_status(task_id, new_status)

Rules:
- Return only raw Python code
- Do not use markdown
- Do not use triple backticks
- Do not add explanations
- Do not create extra functions unless strictly necessary
- Do not import task_model
- Do not use sqlite30
- Return the complete file

Plan:
{plan}
"""
    return ask_llm(prompt)


def regenerate_backend_code(plan: str, previous_code: str, errors: list[str]) -> str:
    joined_errors = "\n".join(f"- {error}" for error in errors)

    prompt = f"""
Fix this Python module.

It failed validation.

Validation errors:
{joined_errors}

Requirements:
- Use sqlite3
- Store title, description, priority, and status
- Status values must be only: pending, completed
- Normalize status to lowercase before saving
- Include exactly these functions:
  - init_db()
  - create_task(title, description, priority)
  - list_tasks()
  - update_task_status(task_id, new_status)

Rules:
- Return only raw Python code
- Do not use markdown
- Do not use triple backticks
- Do not add explanations
- Do not import task_model
- Return the complete corrected file

Previous code:
{previous_code}

Plan:
{plan}
"""
    return ask_llm(prompt)