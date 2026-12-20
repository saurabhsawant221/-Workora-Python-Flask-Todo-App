"""Database operations for the Flask To-Do application."""

from __future__ import annotations

import sqlite3
from pathlib import Path

SCHEMA = Path(__file__).with_name('schema.sql')


def connect(path: str) -> sqlite3.Connection:
    """Open the SQLite database."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables(conn: sqlite3.Connection):
    """Create the tasks table if needed."""
    conn.executescript(SCHEMA.read_text(encoding='utf-8'))


def as_dict(row: sqlite3.Row) -> dict:
    """Convert a database row into a dictionary."""
    return {
        'id': row['id'],
        'title': row['title'],
        'due': row['due'],
        'done': bool(row['done']),
        'created': row['created']
    }


def add_task(conn: sqlite3.Connection, title: str, due: str | None) -> int:
    """Store a new task and return its ID."""
    cursor = conn.execute(
        'INSERT INTO tasks (title, due) VALUES (?, ?)',
        (title, due)
    )
    conn.commit()
    return cursor.lastrowid


def all_tasks(conn: sqlite3.Connection) -> list[dict]:
    """Return tasks in the required order."""
    rows = conn.execute(
        """
        SELECT id, title, due, done, created
        FROM tasks
        ORDER BY done ASC, due IS NULL ASC, due ASC, id ASC
        """
    ).fetchall()

    return [as_dict(row) for row in rows]


def set_done(conn: sqlite3.Connection, task_id: int, done: bool) -> bool:
    """Update the completion status of a task."""
    cursor = conn.execute(
        'UPDATE tasks SET done = ? WHERE id = ?',
        (int(done), task_id)
    )
    conn.commit()
    return cursor.rowcount > 0


def delete_task(conn: sqlite3.Connection, task_id: int) -> bool:
    """Delete a task by its ID."""
    cursor = conn.execute(
        'DELETE FROM tasks WHERE id = ?',
        (task_id,)
    )
    conn.commit()
    return cursor.rowcount > 0
