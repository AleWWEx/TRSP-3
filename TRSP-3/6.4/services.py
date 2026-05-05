from security import TokenManager


class AuthService:
    @staticmethod
    def authenticate_user(username: str, password: str) -> bool:
        return username == "john_doe" and password == "securepassword123"

    def login(self, username: str, password: str) -> str:
        if not self.authenticate_user(username, password):
            return ""
        return TokenManager.create_access_token(username)
