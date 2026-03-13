from agents.architect import architect_agent
from agents.backend_dev import backend_agent, regenerate_backend_code
from core.memory import (
    add_task_result,
    extract_python_code,
    get_recent_tasks_context,
    get_next_task_id,
    save_output_file,
    save_project_file,
)
from core.validator import validate_python_code


def run_task(project_name: str, user_request: str):
    previous_context = get_recent_tasks_context(project_name, limit=1)
    task_id = get_next_task_id(project_name)

    print("\nArchitect Agent working...\n")
    plan = architect_agent(user_request, previous_context)
    print("=== ARCHITECT OUTPUT ===")
    print(plan)

    print("\nBackend Developer working...\n")
    code = backend_agent(plan)
    clean_code = extract_python_code(code)
    print("=== BACKEND OUTPUT ===")
    print(clean_code)

    print("\nValidating generated code...\n")
    is_valid, errors = validate_python_code(clean_code)

    if not is_valid:
        print("=== VALIDATION ERRORS ===")
        for error in errors:
            print(f"- {error}")

        print("\nBackend Developer fixing code...\n")
        code = regenerate_backend_code(plan, clean_code, errors)
        clean_code = extract_python_code(code)

        print("=== FIXED CODE ===")
        print(clean_code)

        print("\nRe-validating code...\n")
        is_valid, errors = validate_python_code(clean_code)

        if not is_valid:
            print("=== FINAL VALIDATION ERRORS ===")
            for error in errors:
                print(f"- {error}")

    validation_report = (
        "Code validated successfully."
        if is_valid
        else "Validation failed:\n" + "\n".join(f"- {error}" for error in errors)
    )

    files = {
        "plan": save_output_file(project_name, f"task_{task_id:03d}_plan.md", plan),
        "code": save_output_file(project_name, f"task_{task_id:03d}_code.py", clean_code),
        "validation": save_output_file(project_name, f"task_{task_id:03d}_validation.md", validation_report),
    }

    if is_valid:
        files["module"] = save_project_file(project_name, "task_manager.py", clean_code)
        module_status = "Active module updated successfully."
    else:
        module_status = "Active module NOT updated because validation failed."

    add_task_result(
        project_name=project_name,
        user_request=user_request,
        plan=plan,
        code=clean_code,
        review=validation_report,
        improved_code=clean_code,
        files=files,
    )

    return {
        "plan": plan,
        "code": clean_code,
        "validation": validation_report,
        "module_status": module_status,
        "files": files,
    }