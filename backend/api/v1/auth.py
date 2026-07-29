from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.schemas.user import UserCreate, UserResponse
from backend.services.auth_service import AuthService

from backend.schemas.token import Token
from backend.schemas.user import LoginRequest
from backend.schemas.auth import RefreshTokenRequest

from backend.models.user import User
from backend.core.auth import get_current_user
from backend.core.permissions import require_role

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

@router.post("/refresh")
def refresh_token(request: RefreshTokenRequest, db: Session = Depends(get_db)):
    response = AuthService.refresh_access_token(db, request.refresh_token)
    if not response:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")

    return response

@router.get("/admin/users")
def get_all_users(current_user = Depends(require_role("admin"))):
    return {
        "message": "Welcome Admin"
    }

@router.get("/admin/dashboard")
def admin_dashboard(current_user=Depends(require_role("admin"))):
    return{
        "message": "Welcome to Admin Dashboard"
    }

@router.get("admin/profile")
def admin_profile(current_user = Depends(require_role("admin"))):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "role": current_user.role
    }

@router.put("/admin/users/{user_id}/role")
def update_role(user_id: int, role: str, db: Session = Depends(get_db), current_user= Depends(require_role("admin"))):
    user = db.query(User).filter(User.id == user_id).first()
    user.role = role
    db.commit()
    return {
        "message": "Role updated"
    }