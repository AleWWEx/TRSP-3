from fastapi import Depends, FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import JSONResponse
from repositories import UserRepository
from schemas import UserCreate, UserInDB
from security import build_auth_dependency, docs_auth
from services import AuthService
from settings import MODE

app = FastAPI(title="KR3 - Task 6.3", docs_url=None, redoc_url=None, openapi_url=None)

user_repository = UserRepository()
auth_service = AuthService(user_repository)
auth_user = build_auth_dependency(user_repository)


@app.post("/register")
def register(payload: UserCreate) -> dict[str, str]:
    return auth_service.register(payload)


@app.get("/login")
def login(user: UserInDB = Depends(auth_user)) -> dict[str, str]:
    return {"message": f"Welcome, {user.username}!"}


if MODE == "DEV":

    @app.get("/docs", include_in_schema=False)
    def custom_docs(_: None = Depends(docs_auth)):
        return get_swagger_ui_html(openapi_url="/openapi.json", title=f"{app.title} - Docs")


    @app.get("/openapi.json", include_in_schema=False)
    def openapi(_: None = Depends(docs_auth)):
        return JSONResponse(app.openapi())
