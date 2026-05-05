from fastapi import Depends, FastAPI

from repositories import UserRepository
from schemas import UserCreate, UserInDB
from security import build_auth_dependency
from services import AuthService

app = FastAPI(title="KR3 - Task 6.2")

user_repository = UserRepository()
auth_service = AuthService(user_repository)
auth_user = build_auth_dependency(user_repository)


@app.post("/register")
def register(payload: UserCreate) -> dict[str, str]:
    return auth_service.register(payload)


@app.get("/login")
def login(user: UserInDB = Depends(auth_user)) -> dict[str, str]:
    return {"message": f"Welcome, {user.username}!"}
