""" After logging in, the API generates a session token and returns it to the client. 
    Swagger UI allows me to provide that token through its Authorize feature. 
    It then automatically includes the token in subsequent requests to protected endpoints."""

from fastapi import Depends, HTTPException, Form
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

import services.auth_service as auth


bearer_scheme = HTTPBearer()


class LoginForm:
    def __init__(self, username: str = Form(), password: str = Form()):
        self.username = username
        self.password = password


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)):
    """Checks the if the provided session token is valid."""
    token = credentials.credentials
    user = auth.get_user_by_session_token(token)
    if not user:
        raise HTTPException(401, detail="Invalid or expired token")
    return user


def get_admin_user(user = Depends(get_current_user)):
    """Checks if the user has 'admin' permissions."""
    if user["uRole"] != "Admin":
        raise HTTPException(403, detail="Admin privileges required")
    return user