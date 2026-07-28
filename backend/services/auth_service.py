from sqlalchemy.orm import Session

from backend.models.user import User
from backend.schemas.user import UserCreate
from backend.core.security import hash_password, verify_password
from backend.core.auth import create_access_token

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
            return None

        # print(verify_password(password, user.password))

        if not verify_password(password, user.password):
            return None

        token = create_access_token({
            "sub": user.email
        })

        return {
            "access_token": token,
            "token_type":"bearer"
        }