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
