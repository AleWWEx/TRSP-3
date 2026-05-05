from fastapi import HTTPException, status

from repositories import UserRepository
from schemas import LoginRequest, RegisterRequest, TokenResponse, UserInDB
from security import PasswordHasher, TokenManager


class AuthService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    def register(self, payload: RegisterRequest) -> dict[str, str]:
        if self.repository.find_by_username(payload.username) is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User already exists")

        self.repository.create(
            UserInDB(
                username=payload.username,
                hashed_password=PasswordHasher.hash_password(payload.password),
                role=payload.role,
            )
        )
        return {"message": "New user created"}

    def login(self, payload: LoginRequest) -> TokenResponse:
        user = self.repository.find_by_username(payload.username)
        if user is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

        if not PasswordHasher.verify_password(payload.password, user.hashed_password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authorization failed")

        return TokenResponse(access_token=TokenManager.create_access_token(user.username, user.role))
