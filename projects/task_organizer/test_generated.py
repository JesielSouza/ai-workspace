from task_manager import init_db, create_task, list_tasks, update_task_status


def main():
    init_db()

    create_task("Estudar SQLite", "Revisar documentação do SQLite", 3)
    create_task("Revisar projeto", "Validar fluxo do task manager", 5)

    print("Before update:")
    print(list_tasks())

    update_task_status(1, "completed")

    print("\nAfter update:")
    print(list_tasks())


if __name__ == "__main__":
    main()