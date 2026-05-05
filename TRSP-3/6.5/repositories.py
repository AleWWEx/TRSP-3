import secrets


class UserRepository:
    def __init__(self) -> None:
        self._users: dict[str, str] = {}

    def find_password_hash(self, username: str) -> str | None:
        for stored_username, password_hash in self._users.items():
            if secrets.compare_digest(stored_username, username):
                return password_hash
        return None

    def create(self, username: str, password_hash: str) -> None:
        self._users[username] = password_hash
