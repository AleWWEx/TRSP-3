import secrets

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from passlib.context import CryptContext

from repositories import UserRepository
from schemas import UserInDB
from settings import DOCS_PASSWORD, DOCS_USER

basic_security = HTTPBasic()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class PasswordHasher:
    @staticmethod
    def hash_password(password: str) -> str:
        return pwd_context.hash(password)

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)


def build_auth_dependency(repository: UserRepository):
    def auth_user(credentials: HTTPBasicCredentials = Depends(basic_security)) -> UserInDB:
        user = repository.find_by_username(credentials.username)
        if user is None or not PasswordHasher.verify_password(credentials.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
                headers={"WWW-Authenticate": "Basic"},
            )
        return user

    return auth_user


def docs_auth(credentials: HTTPBasicCredentials = Depends(basic_security)) -> None:
    is_valid_user = secrets.compare_digest(credentials.username, DOCS_USER)
    is_valid_password = secrets.compare_digest(credentials.password, DOCS_PASSWORD)
    if not (is_valid_user and is_valid_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Docs auth failed",
            headers={"WWW-Authenticate": "Basic"},
        )
