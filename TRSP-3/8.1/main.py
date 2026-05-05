from fastapi import FastAPI

from repositories import UserRepository
from schemas import UserCreate
from services import UserService

app = FastAPI(title="KR3 - Task 8.1")

user_service = UserService(UserRepository())


@app.post("/register")
def register(user: UserCreate) -> dict[str, str]:
    return user_service.register(user.username, user.password)
