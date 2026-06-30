from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from src.database.database import get_db

from src.schemas.auth_schema import (
    RegisterRequest,
    LoginRequest,
    TokenResponse
)

from src.schemas.user_schema import UserResponse

from src.services.auth_service import AuthService
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201
)
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db)
):

    service = AuthService(db)

    return service.register(
        request.email,
        request.password
    )


@router.post(
    "/login",
    response_model=TokenResponse
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    service = AuthService(db)

    return service.login(
        form_data.username,
        form_data.password
    )   