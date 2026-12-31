from fastapi import APIRouter, HTTPException

from models.users import User, AuthUser
import services.auth_service as auth


router = APIRouter(
    prefix="/auth",
    tags=["Users"]
)


@router.get("/", response_model=list[User])
async def get_users():
    """READ: Get all users from the database. FOR DEMONSTRATION PURPOSES ONLY"""
    return auth.get_all_users()


@router.post("/register", response_model=User)
async def add_user(new_user: AuthUser):
    """CREATE: Create a new user. Username must be unique"""
    result = auth.add_user(new_user.uName, new_user.uPassString, "Zookeeper")
    if result is False:
        raise HTTPException(409, f"Username {new_user.uName} already exists")
    if result is None:
        raise HTTPException(422, f"Database schema violation")
    return result