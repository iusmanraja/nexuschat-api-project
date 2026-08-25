from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.message import Message
from app.models.message_read import MessageRead


class MessageRepository:
    def __init__(self, db: Session):
        self.db = db


    def create(self, room_id: int, sender_id: int, content: str) -> Message:
        message = Message(room_id=room_id, sender_id=sender_id, content=content)
        self.db.add(message)
        self.db.commit()
        self.db.refresh(message)
        return message


    def get_by_id(self, message_id: int) -> Optional[Message]:
        result = self.db.execute(select(Message).where(Message.id == message_id))
        return result.scalar_one_or_none()


    def get_messages_for_room(self, room_id: int, limit: int = 50, offset: int = 0) -> List[Message]:
        result = self.db.execute(
            select(Message)
            .where(Message.room_id == room_id)
            .order_by(Message.created_at.desc())
            .limit(limit)
            .offset(offset)
        )
        return list(reversed(result.scalars().all()))


    def delete(self, message: Message) -> None:
        self.db.delete(message)
        self.db.commit()


    def mark_as_read(self, message_id: int, user_id: int) -> MessageRead:
        read_entry = MessageRead(message_id=message_id, user_id=user_id)
        self.db.add(read_entry)
        self.db.commit()
        self.db.refresh(read_entry)
        return read_entry


    def get_read_receipts(self, message_id: int) -> List[MessageRead]:
        result = self.db.execute(
            select(MessageRead).where(MessageRead.message_id == message_id)
        )
        return list(result.scalars().all())

    def is_read_by_user(self, message_id: int, user_id: int) -> Optional[MessageRead]:
        result = self.db.execute(
            select(MessageRead).where(
                MessageRead.message_id == message_id,
                MessageRead.user_id == user_id,
            )
        )
        return result.scalar_one_or_none()