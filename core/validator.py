import ast


REQUIRED_FUNCTIONS = {
    "init_db",
    "create_task",
    "list_tasks",
    "update_task_status",
}


FORBIDDEN_FUNCTIONS = {
    "insert_task",
    "update_status",
    "get_task",
    "create_table",
    "end_db",
}


def validate_python_code(code: str) -> tuple[bool, list[str]]:
    errors = []

    if not code.strip():
        return False, ["Generated code is empty."]

    if "```" in code:
        errors.append("Code contains markdown fences.")

    if "sqlite30" in code:
        errors.append("Invalid module name 'sqlite30'. Use 'sqlite3'.")

    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return False, [f"Syntax error: {e}"]

    function_nodes = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef)
    ]

    function_names = {node.name for node in function_nodes}

    missing = REQUIRED_FUNCTIONS - function_names
    if missing:
        errors.append(
            f"Missing required functions: {', '.join(sorted(missing))}"
        )

    found_forbidden = function_names & FORBIDDEN_FUNCTIONS
    if found_forbidden:
        errors.append(
            f"Unexpected functions found: {', '.join(sorted(found_forbidden))}"
        )

    if "Pending" in code or "Completed" in code:
        errors.append("Status values must be lowercase: 'pending' and 'completed'.")

    if "task['status']" in code:
        errors.append("Code references task['status'], but create_task should receive title, description, priority only.")

    if "due date" in code.lower() or "due_date" in code.lower():
        errors.append("Unexpected due date field found. It is outside the requested contract.")

    expected_signatures = {
        "init_db": 0,
        "create_task": 3,
        "list_tasks": 0,
        "update_task_status": 2,
    }

    for node in function_nodes:
        if node.name in expected_signatures:
            arg_count = len(node.args.args)
            if arg_count != expected_signatures[node.name]:
                errors.append(
                    f"Function '{node.name}' must have {expected_signatures[node.name]} argument(s), found {arg_count}."
                )

    return len(errors) == 0, errors