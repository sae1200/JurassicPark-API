from pydantic import BaseModel, Field


class User(BaseModel):
    """Pydantic model for a complete 'user' object"""
    uId: int = Field(gt=0)
    uName: str = Field(min_length=1)
    uPassHash: str = Field(min_length=1)
    uRole: str = Field(min_length=1)

class AuthUser(BaseModel):
    """Pydantic model for a login attempt & new username"""
    uName: str = Field(min_length=1)
    uPassString: str = Field(min_length=1)

class SessionToken(BaseModel):
    """Pydantic model for a session token"""
    access_token: str
    token_type: str = "bearer"