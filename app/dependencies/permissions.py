from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.auth import get_current_user
from app.repositories.room_repository import RoomRepository


def require_room_member(
    room_id: int, 
    db: Session = Depends(get_db), 
    current_user=Depends(get_current_user)
):
    room_repo = RoomRepository(db)
    room = room_repo.get_by_id(room_id)
    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found",
        )
    member = room_repo.get_member(room_id, current_user.id)
    if not member:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not a member of this room",
        )
    return room