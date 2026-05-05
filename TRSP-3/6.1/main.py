import secrets

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials

app = FastAPI(title="KR3 - Task 6.1")
security = HTTPBasic()

VALID_USERNAME = "admin"
VALID_PASSWORD = "qwerty"


def verify_credentials(
    credentials: HTTPBasicCredentials = Depends(security),
) -> str:
    username_ok = secrets.compare_digest(credentials.username, VALID_USERNAME)
    password_ok = secrets.compare_digest(credentials.password, VALID_PASSWORD)

    if not (username_ok and password_ok):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )

    return credentials.username


@app.get("/login")
def login(_: str = Depends(verify_credentials)) -> dict[str, str]:
    return {"message": "You got my secret, welcome"}
