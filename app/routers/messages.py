from typing import List
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.user import User
from app.models.room import Room
from app.schemas.message import MessageCreate, MessageResponse
from app.dependencies.auth import get_current_user
from app.dependencies.permissions import require_room_member
from app.services.message_service import MessageService
from app.websockets.connection_manager import manager
from app.websockets.events import NewMessageEvent


router = APIRouter(
    prefix="/rooms/{room_id}/messages",
    tags=["Messages"],
)




@router.post("",response_model=MessageResponse,status_code=status.HTTP_201_CREATED,summary="Send a message in a room")
async def send_message(
    room_id: int,
    message_data: MessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    room: Room = Depends(require_room_member)
):
    message_service = MessageService(db)
    new_message = message_service.send_message(room_id=room.id,sender_id=current_user.id,content=message_data.content)

    event = NewMessageEvent(
        message_id=new_message.id,
        room_id=room.id,
        sender_id=current_user.id,
        sender_username=current_user.name,
        content=new_message.content,
        created_at=new_message.created_at,
    )
    await manager.broadcast_to_room(room.id, event.model_dump(mode="json"))

    return new_message




@router.get("",response_model=List[MessageResponse],summary="Get paginated message history for a room")
def get_message_history(
    room_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    room: Room = Depends(require_room_member),
    limit: int = Query(50, ge=1, le=100, description="How many messages do you need at once"),
    offset: int = Query(0, ge=0, description="How many messages should be skipped (for pagination)")
):
    message_service = MessageService(db)
    messages = message_service.get_message_history(
        room_id=room.id,
        requester_id=current_user.id,
        limit=limit,
        offset=offset
    )
    return messages