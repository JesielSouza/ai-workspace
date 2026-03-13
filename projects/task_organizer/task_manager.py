import sqlite3
from typing import List, Tuple


DB_NAME = "tasks.db"
VALID_STATUSES = {"pending", "completed"}


def init_db() -> None:
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                priority INTEGER NOT NULL CHECK(priority >= 1 AND priority <= 5),
                status TEXT NOT NULL CHECK(status IN ('pending', 'completed'))
            )
            """
        )
        conn.commit()


def create_task(title: str, description: str, priority: int) -> int:
    if not title.strip():
        raise ValueError("Title cannot be empty.")

    if not description.strip():
        raise ValueError("Description cannot be empty.")

    if not isinstance(priority, int) or not (1 <= priority <= 5):
        raise ValueError("Priority must be an integer between 1 and 5.")

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO tasks (title, description, priority, status)
            VALUES (?, ?, ?, ?)
            """,
            (title.strip(), description.strip(), priority, "pending"),
        )
        conn.commit()
        return cursor.lastrowid


def list_tasks() -> List[Tuple[int, str, str, int, str]]:
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT id, title, description, priority, status
            FROM tasks
            ORDER BY priority DESC, id ASC
            """
        )
        return cursor.fetchall()


def update_task_status(task_id: int, new_status: str) -> None:
    normalized_status = new_status.strip().lower()

    if normalized_status not in VALID_STATUSES:
        raise ValueError("Status must be 'pending' or 'completed'.")

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE tasks
            SET status = ?
            WHERE id = ?
            """,
            (normalized_status, task_id),
        )

        if cursor.rowcount == 0:
            raise ValueError(f"Task with id {task_id} was not found.")

        conn.commit()