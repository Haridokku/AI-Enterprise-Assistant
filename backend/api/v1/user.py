from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.schemas.user import UserCreate, UserResponse

from backend.services.user_service import UserService

router = APIRouter(
    prefix= "/users",
    tags = ["Users"]
)

@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    created_user = UserService.create_user(db=db, user=user)
    return created_user