from fastapi import Depends, FastAPI, HTTPException, status
from schemas import LoginRequest, TokenResponse
from security import get_current_username
from services import AuthService

app = FastAPI(title="KR3 - Task 6.4")

auth_service = AuthService()


@app.post("/login")
def login(payload: LoginRequest) -> TokenResponse:
    token = auth_service.login(payload.username, payload.password)
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return TokenResponse(access_token=token)


@app.get("/protected_resource")
def protected_resource(username: str = Depends(get_current_username)) -> dict[str, str]:
    return {"message": f"Access granted for {username}"}
