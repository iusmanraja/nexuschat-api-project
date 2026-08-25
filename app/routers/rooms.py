from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.user import User
from app.models.room import Room
from app.schemas.room import RoomCreate, RoomResponse, RoomMemberResponse
from app.dependencies.auth import get_current_user
from app.dependencies.permissions import require_room_member
from app.services.room_service import RoomService


router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"],
)



@router.post("",response_model=RoomResponse,status_code=status.HTTP_201_CREATED,summary="Create a new room (direct or group)")
def create_room(room_data: RoomCreate,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    room_service = RoomService(db)
    new_room = room_service.create_room(room_data, creator=current_user)
    return new_room




@router.get("",response_model=List[RoomResponse],summary="List all rooms the current user is a member of")
def list_my_rooms(db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    room_service = RoomService(db)
    rooms = room_service.get_user_rooms(current_user.id)
    return rooms




@router.get("/{room_id}",response_model=RoomResponse,summary="Get a specific room's details")
def get_room(room_id: int,db: Session = Depends(get_db),room: Room = Depends(require_room_member)):
    return room




@router.post("/{room_id}/join",response_model=RoomMemberResponse,status_code=status.HTTP_201_CREATED,summary="Join a room")
def join_room(room_id: int,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    room_service = RoomService(db)
    membership = room_service.join_room(room_id=room_id, user_id=current_user.id)
    return membership




@router.get("/{room_id}/members",response_model=List[RoomMemberResponse],summary="List members of a room")
def list_room_members(room_id: int,db: Session = Depends(get_db),room: Room = Depends(require_room_member)):
    room_service = RoomService(db)
    members = room_service.get_room_members(room.id)
    return members