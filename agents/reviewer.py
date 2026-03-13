from core.llm import ask_llm


def reviewer_agent(code: str) -> str:
    prompt = f"""
Review this Python code.

Rules:
- List at most 3 short improvements
- Focus on correctness, completeness, and SQLite compatibility
- Do not use markdown code blocks
- Be concise

Code:
{code}
"""
    return ask_llm(prompt)