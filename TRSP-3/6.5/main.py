from fastapi import Depends, FastAPI, Request, status
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from repositories import UserRepository
from schemas import TokenResponse, UserCredentials
from security import get_current_username
from services import AuthService

app = FastAPI(title="KR3 - Task 6.5")
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

auth_service = AuthService(UserRepository())


@app.post("/register", status_code=status.HTTP_201_CREATED)
@limiter.limit("1/minute")
def register(request: Request, payload: UserCredentials) -> dict[str, str]:
    return auth_service.register(payload)


@app.post("/login")
@limiter.limit("5/minute")
def login(request: Request, payload: UserCredentials) -> TokenResponse:
    return auth_service.login(payload)


@app.get("/protected_resource")
def protected_resource(username: str = Depends(get_current_username)) -> dict[str, str]:
    return {"message": f"Access granted for {username}"}
