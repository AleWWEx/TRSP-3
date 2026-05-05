from fastapi import Depends, FastAPI, Request, status
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from repositories import UserRepository
from schemas import CurrentUser, LoginRequest, RegisterRequest, TokenResponse
from security import require_roles
from services import AuthService

app = FastAPI(title="KR3 - Task 7.1")
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

ROLE_PERMISSIONS = {
    "admin": ["create", "read", "update", "delete"],
    "user": ["read", "update"],
    "guest": ["read"],
}

auth_service = AuthService(UserRepository())


@app.post("/register", status_code=status.HTTP_201_CREATED)
@limiter.limit("1/minute")
def register(request: Request, payload: RegisterRequest) -> dict[str, str]:
    return auth_service.register(payload)


@app.post("/login")
@limiter.limit("5/minute")
def login(request: Request, payload: LoginRequest) -> TokenResponse:
    return auth_service.login(payload)


@app.get("/protected_resource")
def protected_resource(
    current_user: CurrentUser = Depends(require_roles({"admin", "user"})),
) -> dict[str, str]:
    return {
        "message": "Access granted",
        "username": current_user.username,
        "role": current_user.role,
    }


@app.post("/admin/resource")
def admin_create_resource(
    current_user: CurrentUser = Depends(require_roles({"admin"})),
) -> dict[str, str]:
    return {
        "message": "Admin can create resource",
        "username": current_user.username,
    }


@app.get("/user/resource")
def user_read_update_resource(
    current_user: CurrentUser = Depends(require_roles({"admin", "user"})),
) -> dict[str, str]:
    return {
        "message": "User/Admin can read and update resource",
        "permissions": ", ".join(ROLE_PERMISSIONS[current_user.role]),
    }


@app.get("/guest/resource")
def guest_read_resource(
    current_user: CurrentUser = Depends(require_roles({"admin", "user", "guest"})),
) -> dict[str, str]:
    return {
        "message": "Guest/User/Admin can read resource",
        "permissions": ", ".join(ROLE_PERMISSIONS[current_user.role]),
    }
