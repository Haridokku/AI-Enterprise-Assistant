from passlib.context import CryptContext

from datetime import datetime, timedelta
import secrets

pwd_context = CryptContext(
    schemes= ["bcrypt"],
    deprecated= "auto"
)

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password) -> bool:
    return pwd_context.verify(
        plain_password,
        hashed_password
    )
def create_refresh_token():
    return secrets.token_urlsafe(64)

