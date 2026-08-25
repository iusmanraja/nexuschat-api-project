from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.schemas.user import UserCreate, UserResponse
from app.schemas.auth import Token, LoginRequest, RefreshTokenRequest
from app.services.auth_service import AuthService



router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


@router.post("/register",response_model=UserResponse,status_code=status.HTTP_201_CREATED,summary="Register a new user")
def register(user_data: UserCreate,db: Session = Depends(get_db)):
    auth_service = AuthService(db)
    new_user = auth_service.register(user_data)
    return new_user




@router.post("/login",response_model=Token,summary="Login and get access + refresh tokens")
def login(credentials: LoginRequest,db: Session = Depends(get_db)):
    auth_service = AuthService(db)
    tokens = auth_service.login(credentials.email, credentials.password)
    return tokens




@router.post("/refresh",response_model=Token,summary="Get a new access token using a refresh token")
def refresh_token(refresh_data: RefreshTokenRequest,db: Session = Depends(get_db)):
    auth_service = AuthService(db)
    tokens = auth_service.refresh_access_token(refresh_data.refresh_token)
    return tokens