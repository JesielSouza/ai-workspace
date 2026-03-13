from core.orchestrator import run_task

print("AI Dev Workspace")

project_name = input("\nProject name:\n").strip()
task = input("\nDescribe your development task:\n").strip()

result = run_task(project_name, task)

print("\n=== FINAL RESULT ===\n")
print(result["module_status"])
print("\nFiles generated:\n")

for key, path in result["files"].items():
    print(f"{key}: {path}")

print("\nValidation:\n")
print(result["validation"])