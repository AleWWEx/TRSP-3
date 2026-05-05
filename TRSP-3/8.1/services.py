from repositories import UserRepository


class UserService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    def register(self, username: str, password: str) -> dict[str, str]:
        self.repository.create(username, password)
        return {"message": "User registered successfully!"}
