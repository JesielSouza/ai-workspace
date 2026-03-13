from agents.architect import architect_agent

task = "Create a Python script that reads a CSV file and summarizes the data"
result = architect_agent(task)

print("\n=== RESULTADO ===\n")
print(result)