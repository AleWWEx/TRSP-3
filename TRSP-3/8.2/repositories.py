import sqlite3

from database import get_db_connection


class UserRepository:
    def create(self, username: str, password: str) -> None:
        connection = get_db_connection()
        try:
            connection.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password),
            )
            connection.commit()
        finally:
            connection.close()


class TodoRepository:
    def create(self, title: str, description: str) -> sqlite3.Row:
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "INSERT INTO todos (title, description, completed) VALUES (?, ?, ?)",
                (title, description, 0),
            )
            connection.commit()
            row = connection.execute("SELECT * FROM todos WHERE id = ?", (cursor.lastrowid,)).fetchone()
            return row
        finally:
            connection.close()

    def get_by_id(self, todo_id: int) -> sqlite3.Row | None:
        connection = get_db_connection()
        try:
            return connection.execute("SELECT * FROM todos WHERE id = ?", (todo_id,)).fetchone()
        finally:
            connection.close()

    def update(self, todo_id: int, title: str, description: str, completed: bool) -> sqlite3.Row | None:
        connection = get_db_connection()
        try:
            existing = connection.execute("SELECT id FROM todos WHERE id = ?", (todo_id,)).fetchone()
            if existing is None:
                return None

            connection.execute(
                """
                UPDATE todos
                SET title = ?, description = ?, completed = ?
                WHERE id = ?
                """,
                (title, description, int(completed), todo_id),
            )
            connection.commit()
            return connection.execute("SELECT * FROM todos WHERE id = ?", (todo_id,)).fetchone()
        finally:
            connection.close()

    def delete(self, todo_id: int) -> bool:
        connection = get_db_connection()
        try:
            cursor = connection.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
            connection.commit()
            return cursor.rowcount > 0
        finally:
            connection.close()
