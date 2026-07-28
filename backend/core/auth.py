from datetime import datetime, timedelta
from jose import jwt,JWTError
from fastapi import Depends, HTTPException

from backend.models.user import User
from backend.database.session import get_db
from backend.core.dependencies import oauth2_scheme
from sqlalchemy.orm import Session

from backend.config.settings import settings

def create_access_token(data:dict):
    payload = data.copy()
    expire = datetime.utcnow() + timedelta(
        minutes = settings.access_token_expire_minutes
    )

    payload.update(
        {
            "exp": expire
        }
    )

    return jwt.encode(
        payload,
        settings.secret_key,
        algorithm=settings.algorithm
    )

def get_current_user(token: str=Depends(oauth2_scheme), db:Session = Depends(get_db)):

    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        email = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Invalid token")
    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate token")

    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    return user