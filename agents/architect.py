from core.llm import ask_llm


def architect_agent(task: str, previous_context: str = "") -> str:
    prompt = f"""
You are a planner.

Return exactly 3 short implementation steps.

Rules:
- Do not write code
- Do not use markdown
- Keep each step on one line
- Focus only on planning
- Be concise

Task:
{task}
"""
    return ask_llm(prompt)