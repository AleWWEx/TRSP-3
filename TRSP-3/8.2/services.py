from fastapi import HTTPException, status

from repositories import TodoRepository, UserRepository
from schemas import TodoOut


class UserService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    def register(self, username: str, password: str) -> dict[str, str]:
        self.repository.create(username, password)
        return {"message": "User registered successfully!"}


class TodoService:
    def __init__(self, repository: TodoRepository) -> None:
        self.repository = repository

    @staticmethod
    def _to_schema(row) -> TodoOut:
        return TodoOut(
            id=row["id"],
            title=row["title"],
            description=row["description"],
            completed=bool(row["completed"]),
        )

    def create(self, title: str, description: str) -> TodoOut:
        row = self.repository.create(title, description)
        return self._to_schema(row)

    def get(self, todo_id: int) -> TodoOut:
        row = self.repository.get_by_id(todo_id)
        if row is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
        return self._to_schema(row)

    def update(self, todo_id: int, title: str, description: str, completed: bool) -> TodoOut:
        row = self.repository.update(todo_id, title, description, completed)
        if row is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
        return self._to_schema(row)

    def delete(self, todo_id: int) -> dict[str, str]:
        deleted = self.repository.delete(todo_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
        return {"message": "Todo deleted successfully"}
