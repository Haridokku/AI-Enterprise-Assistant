from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.schemas.user import UserCreate, UserResponse
from backend.services.auth_service import AuthService

from backend.schemas.token import Token
from backend.schemas.user import LoginRequest

from backend.models.user import User
from backend.core.auth import get_current_user

from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db:Session = Depends(get_db)):
    db_user = AuthService.register(db, user)
    return db_user

# @router.post("/login", response_model=Token)
# def login(request: LoginRequest, db: Session = Depends(get_db)):
#     return AuthService.login(db, request.email, request.password)

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    print("USERNAME:", form_data.username)
    print("PASSWORD:", form_data.password)
    return AuthService.login(
        db,
        form_data.username,
        form_data.password
    )

@router.get("/me")
def get_current_user_details(current_user: User = Depends(get_current_user)):
    return current_user