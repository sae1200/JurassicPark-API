from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm

from models.users import User, AuthUser, SessionToken
import services.auth_service as auth

from auth_dependencies import get_current_user, LoginForm


router = APIRouter(
    prefix="/auth",
    tags=["Users"]
)


@router.get("/", response_model=list[User])
async def get_users():
    """READ: Get all users from the database. FOR DEMONSTRATION PURPOSES ONLY"""
    return auth.get_all_users()


@router.get("/me", response_model=User)
async def get_me(user = Depends(get_current_user)):
    return user


@router.post("/register", response_model=User)
async def add_user(new_user: AuthUser):
    """CREATE: Create a new user. Username must be unique"""
    result = auth.add_user(new_user.uName, new_user.uPassString, "Zookeeper")
    if result is False:
        raise HTTPException(409, f"Username {new_user.uName} already exists")
    if result is None:
        raise HTTPException(422, f"Database schema violation")
    return result


@router.post("/login", response_model=SessionToken)
async def login_user(login_data: LoginForm = Depends()):
    """Send a login request. Provide a valid username/password combo.
       Server will return a session token that can be used to authenticate requests
       \nSEEDED LOGINS FOR DEMO:\n
       username: Owen Grady\t\tpassword: pass1\n
       username: Dr. Ian Malcom\t\tpassword: pass2"""
    user = auth.authenticate_user(login_data.username, login_data.password)
    if not user:
        raise HTTPException(401, f"Incorrect username or password")
    token = auth.add_session(user["uId"])
    return {
        "access_token": token,
        "token_type": "bearer"
    }