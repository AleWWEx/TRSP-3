from repositories import UserRepository
from schemas import UserCreate, UserInDB
from security import PasswordHasher


class AuthService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    def register(self, payload: UserCreate) -> dict[str, str]:
        self.repository.create(
            UserInDB(
                username=payload.username,
                hashed_password=PasswordHasher.hash_password(payload.password),
            )
        )
        return {"message": "User registered successfully"}
