import secrets

from schemas import UserInDB


class UserRepository:
    def __init__(self) -> None:
        self._users: dict[str, UserInDB] = {}

    def find_by_username(self, username: str) -> UserInDB | None:
        for stored_username, user in self._users.items():
            if secrets.compare_digest(stored_username, username):
                return user
        return None

    def create(self, user: UserInDB) -> None:
        self._users[user.username] = user
