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
    return ddb.get_all_users()


def add_user(uName: str, uPassStr: str, uRole: str):
    """ Checks whether username is taken, hashes password, creates the user, then assigns role """
    if ddb.get_user_by_name(uName):
        return False # Duplicate name

    uPassHash = hash_password(uPassStr)
    new_id = ddb.add_user(uName, uPassHash, uRole) # TODO: implement role selection

    if not new_id:
        return None # Unable to create
    return ddb.get_user_by_id(new_id)


def authenticate_user(login: AuthUser):
    """ Authenticates a user by their password """
    user = ddb.get_user_by_name(login.uName)
    if not user:
        return False # Unknown username

    login_pwrd = hash_password(login.uPassString)
    if not login_pwrd == user.pHash:
        return None # Incorrect Password

    return True


def seed_users():
    users = [
        ("Owen Grady", "pass1", "Zookeeper"),
        ("Dr. Ian Malcom", "pass2", "Admin")
    ]

    for uName, uPassStr, uRole in users:
        add_user(uName, uPassStr, uRole)