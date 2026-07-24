from sqlalchemy.orm import Session

from backend.models.user import User
from backend.schemas.user import UserCreate

class UserService:

    @staticmethod
    def create_user(db: Session, user: UserCreate):
        db_user = User(
            username=user.username,
            email=user.email,
            password=user.password
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user