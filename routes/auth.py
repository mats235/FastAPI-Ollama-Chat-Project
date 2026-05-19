from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import UserRegistration, UserLogin, TokenResponse
from services.auth_service import register_user, login_user

router = APIRouter(prefix = "/auth", tags =["Authentication"])


@router.post("/register", status_code = status.HTTP_201_CREATED)
def register(user: UserRegistration, db: Session = Depends(get_db)):
    new_user, error = register_user(user, db)
    if error:
        raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST, detail = error)
    return {
        "message" : "User registered successfully",
    "name": new_user.name,
    "email" : new_user.email
    }


@router.post("/login", response_model=TokenResponse)
def login(user: UserLogin, db: Session = Depends(get_db)):
    token, error = login_user(user.email, user.password, db)
    if error:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=error
        )
    return {
        "access_token": token,
        "token_type": "bearer"
    }