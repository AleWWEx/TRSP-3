from fastapi import FastAPI, status

from database import init_db
from repositories import TodoRepository, UserRepository
from schemas import TodoCreate, TodoOut, TodoUpdate, UserCreate
from services import TodoService, UserService

app = FastAPI(title="KR3 - Task 8.2")

user_service = UserService(UserRepository())
todo_service = TodoService(TodoRepository())


@app.on_event("startup")
def startup_event() -> None:
    init_db()


@app.post("/register")
def register(user: UserCreate) -> dict[str, str]:
    return user_service.register(user.username, user.password)


@app.post("/todos", response_model=TodoOut, status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate) -> TodoOut:
    return todo_service.create(todo.title, todo.description)


@app.get("/todos/{todo_id}", response_model=TodoOut)
def get_todo(todo_id: int) -> TodoOut:
    return todo_service.get(todo_id)


@app.put("/todos/{todo_id}", response_model=TodoOut)
def update_todo(todo_id: int, payload: TodoUpdate) -> TodoOut:
    return todo_service.update(todo_id, payload.title, payload.description, payload.completed)


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int) -> dict[str, str]:
    return todo_service.delete(todo_id)
