from typing import Literal

from pydantic import BaseModel

Role = Literal["admin", "user", "guest"]


class RegisterRequest(BaseModel):
    username: str
    password: str
    role: Role = "guest"


class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class CurrentUser(BaseModel):
    username: str
    role: Role


class UserInDB(BaseModel):
    username: str
    hashed_password: str
    role: Role
