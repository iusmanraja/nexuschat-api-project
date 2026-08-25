from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories.message_repository import MessageRepository
from app.repositories.room_repository import RoomRepository


class MessageService:
    def __init__(self, db: Session):
        self.db = db
        self.message_repo = MessageRepository(db)
        self.room_repo = RoomRepository(db)


    def send_message(self, room_id: int, sender_id: int, content: str):
        member = self.room_repo.get_member(room_id, sender_id)
        if not member:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not a member of this room",
            )
        if not content.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Message content cannot be empty",
            )
        return self.message_repo.create(room_id=room_id, sender_id=sender_id, content=content)


    def get_message_history(self, room_id: int, requester_id: int, limit: int = 50, offset: int = 0):
        member = self.room_repo.get_member(room_id, requester_id)
        if not member:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not a member of this room",
            )
        return self.message_repo.get_messages_for_room(room_id, limit=limit, offset=offset)


    def mark_message_read(self, message_id: int, user_id: int):
        existing = self.message_repo.is_read_by_user(message_id, user_id)
        if existing:
            return existing  # already marked, no error needed
        return self.message_repo.mark_as_read(message_id, user_id)


    def get_read_receipts(self, message_id: int):
        return self.message_repo.get_read_receipts(message_id)