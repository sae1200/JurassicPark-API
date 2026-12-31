from models.users import User, AuthUser
import dino_database as ddb

from datetime import datetime, timedelta, timezone
import secrets
import hashlib
from pwdlib import PasswordHash


pass_hash = PasswordHash.recommended()


def hash_password(pWord: str):
    return pass_hash.hash(pWord)


def verify_password(pWord: str, pHash: str):
    return pass_hash.verify(pWord, pHash)


def get_all_users():
    """Returns all users in the database."""
    return ddb.get_all_users()


def add_user(uName: str, uPassStr: str, uRole: str):
    """Checks whether username is taken, hashes password, creates the user, then assigns role."""
    if ddb.get_user_by_name(uName):
        return False # Duplicate name

    uPassHash = hash_password(uPassStr)
    new_id = ddb.add_user(uName, uPassHash, uRole)

    if not new_id:
        return None # Unable to create
    return ddb.get_user_by_id(new_id)


def authenticate_user(uName: str, uPassStr: str):
    """ Authenticates a user by their password """
    user = ddb.get_user_by_name(uName)
    if not user:
        return False # Unknown username

    if not verify_password(uPassStr, user["uPassHash"]):
        return None # Incorrect Password

    return user


def add_session(uId: int):
    token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=30)
    ddb.add_session(uId, token_hash, expires_at.isoformat())
    return token


def logout_user(uId: int):
    return ddb.delete_sessions_by_uid(uId)


def get_user_by_session_token(token: str):
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    session = ddb.get_session_by_hash(token_hash)
    if not session: # session not found
        return None

    expires_at = datetime.fromisoformat(session["sExp"])
    if datetime.now(timezone.utc) >= expires_at:
        ddb.delete_session(session["sHash"])
        return False # session has expired
    
    return ddb.get_user_by_id(session["uId"])


def seed_users():
    users = [
        ("Owen Grady", "pass1", "Zookeeper"),
        ("Dr. Ian Malcom", "pass2", "Admin")
    ]

    for uName, uPassStr, uRole in users:
        add_user(uName, uPassStr, uRole)