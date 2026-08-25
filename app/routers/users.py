from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.user import User
from app.schemas.user import UserResponse, PresenceResponse
from app.dependencies.auth import get_current_user
from app.services.presence_service import PresenceService
from app.repositories.user_repository import UserRepository


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)



@router.get("/me",response_model=UserResponse,summary="Get my own profile")
def get_my_profile(current_user: User = Depends(get_current_user)):
    return current_user




@router.get("/{user_id}",response_model=UserResponse,summary="Get a user's profile by ID")
def get_user_profile(user_id: int,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    user_repo = UserRepository(db)
    user = user_repo.get_by_id(user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")
    return user




@router.get("/{user_id}/presence",response_model=PresenceResponse,summary="Get a user's online/offline presence")
def get_user_presence(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    presence_service = PresenceService(db)
    presence = presence_service.get_status(user_id)
    return presence