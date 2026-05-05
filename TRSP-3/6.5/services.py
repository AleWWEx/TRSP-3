from fastapi import HTTPException, status

from repositories import UserRepository
from schemas import TokenResponse, UserCredentials
from security import PasswordHasher, TokenManager


class AuthService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    def register(self, payload: UserCredentials) -> dict[str, str]:
        if self.repository.find_password_hash(payload.username) is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User already exists")

        self.repository.create(payload.username, PasswordHasher.hash_password(payload.password))
        return {"message": "New user created"}

    def login(self, payload: UserCredentials) -> TokenResponse:
        stored_hash = self.repository.find_password_hash(payload.username)
        if stored_hash is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

        if not PasswordHasher.verify_password(payload.password, stored_hash):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authorization failed")

        return TokenResponse(access_token=TokenManager.create_access_token(payload.username))
