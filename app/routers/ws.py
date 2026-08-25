from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Query, status
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.user import User
from app.repositories.room_repository import RoomRepository
from app.dependencies.auth import get_user_from_token
from app.services.presence_service import PresenceService
from app.services.message_service import MessageService
from app.websockets.connection_manager import manager
from app.websockets.events import (
    UserJoinedEvent,
    UserLeftEvent,
    PresenceUpdateEvent,
    TypingEvent,
    ReadReceiptEvent,
    ErrorEvent,
)

router = APIRouter(tags=["WebSocket"])


@router.websocket("/ws/{room_id}")
async def websocket_room_endpoint(
    websocket: WebSocket,
    room_id: int,
    token: str = Query(..., description="JWT access token (query parameter, because setting headers for WebSockets can be difficult)"),
):
    db: Session = next(get_db())

    try:
        current_user: User = get_user_from_token(token, db)
    except Exception:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION, reason="Invalid or expired token")
        return

    room_repo = RoomRepository(db)
    member = room_repo.get_member(room_id, current_user.id)
    if not member:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION, reason="Not a member of this room")
        return

    presence_service = PresenceService(db)
    message_service = MessageService(db)

    await manager.connect(room_id, websocket)

    presence_service.set_online(current_user.id)
    join_event = UserJoinedEvent(room_id=room_id, user_id=current_user.id, username=current_user.name)
    await manager.broadcast_to_room(room_id, join_event.model_dump(), exclude=websocket)

    presence_event = PresenceUpdateEvent(
        user_id=current_user.id,
        username=current_user.name,
        is_online=True,
        last_seen=None,
    )
    await manager.broadcast_to_room(room_id, presence_event.model_dump(mode="json"), exclude=websocket)

    try:
        while True:
            raw_data = await websocket.receive_json()
            event_type = raw_data.get("type")

            if event_type == "typing":
                is_typing = bool(raw_data.get("is_typing", False))
                typing_event = TypingEvent(
                    room_id=room_id,
                    user_id=current_user.id,
                    username=current_user.name,
                    is_typing=is_typing,
                )
                await manager.broadcast_to_room(room_id, typing_event.model_dump(), exclude=websocket)

            elif event_type == "read":
                message_id = raw_data.get("message_id")
                if message_id is None:
                    error_event = ErrorEvent(detail="read event requires 'message_id'")
                    await websocket.send_json(error_event.model_dump())
                    continue

                message_service.mark_message_read(message_id=message_id, user_id=current_user.id)
                read_event = ReadReceiptEvent(
                    room_id=room_id,
                    message_id=message_id,
                    user_id=current_user.id,
                    username=current_user.name,
                )
                await manager.broadcast_to_room(room_id, read_event.model_dump(), exclude=websocket)

            else:
                error_event = ErrorEvent(detail=f"Unknown event type: {event_type}")
                await websocket.send_json(error_event.model_dump())

    except WebSocketDisconnect:
        manager.disconnect(room_id, websocket)

        updated_user = presence_service.set_offline(current_user.id)

        left_event = UserLeftEvent(room_id=room_id, user_id=current_user.id, username=current_user.name)
        await manager.broadcast_to_room(room_id, left_event.model_dump())

        offline_event = PresenceUpdateEvent(
            user_id=current_user.id,
            username=current_user.name,
            is_online=False,
            last_seen=updated_user.last_seen,
        )
        await manager.broadcast_to_room(room_id, offline_event.model_dump(mode="json"))