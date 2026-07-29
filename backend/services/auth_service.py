from sqlalchemy.orm import Session
from fastapi import HTTPException

from backend.models.user import User
from backend.schemas.user import UserCreate
from backend.core.security import hash_password, verify_password
from backend.core.auth import create_access_token

from datetime import datetime, timedelta
from backend.models.refresh_token import RefreshToken
from backend.core.security import create_refresh_token, create_refresh_token, verify_password

class AuthService:
    @staticmethod
    def register(db: Session, user: UserCreate):
        db_user = User(
            username=user.username,
            email=user.email,
            password=hash_password(user.password)
        )

        db.add(db_user)
        db.commit()
        db.refresh(db_user)

        return db_user

    @staticmethod
    def login(db:Session, email: str, password: str):
        user = (
            db.query(User)
            .filter(User.email == email)
            .first()
        )
        # print(user)

        if not user:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        # print(verify_password(password, user.password))

        if not verify_password(password, user.password):
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        token = create_access_token({
            "sub": user.email
        })

        refresh_token = create_refresh_token()

        expires_at = datetime.utcnow()+ timedelta(days=7)

        db_refresh_token = RefreshToken(
            user_id = user.id,
            token= refresh_token,
            expires_at = expires_at
        )
        db.add(db_refresh_token)
        db.commit()

        return {
            "access_token": token,
            "refresh_token": refresh_token,
            "token_type":"bearer"
        }

    def refresh_access_token(db: Session, refresh_token: str):
        db_token = db.query(RefreshToken).filter(RefreshToken.token == refresh_token).first()

        if not db_token:
            raise HTTPException(
                status_code=401,
                detail="Refresh token details not found"
            )
        print("time left to expiry", db_token.expires_at < datetime.utcnow())
        if db_token.expires_at < datetime.utcnow():
            raise HTTPException(
                status_code=401,
                detail="Invalid or expired refresh token"
            )
        
        user = db.query(User).filter(User.id == db_token.user_id).first()

        new_access_token = create_access_token({"sub": user.email})

        new_refresh_token = create_refresh_token()

        print(db_token)
        print("Deleting:", db_token.token)
        db.delete(db_token)

        new_db_token = RefreshToken(
            user_id = user.id,
            token= new_refresh_token,
            expires_at = datetime.utcnow() + timedelta(days=7)
        )
        print("Deleted Successfully")
        db.add(new_db_token)
        db.commit()
        print(
            db.query(RefreshToken)
            .all()
        )

        return {
            "access_token": new_access_token,
            "refresh_token": new_refresh_token,
            "token_type": "Bearer"
        }