from datetime import datetime
from enum import Enum
from pydantic import BaseModel


class EventType(str, Enum):
    NEW_MESSAGE = "new_message"
    USER_JOINED = "user_joined"
    USER_LEFT = "user_left"
    PRESENCE_UPDATE = "presence_update"
    TYPING = "typing"
    READ_RECEIPT = "read_receipt"
    ERROR = "error"


class NewMessageEvent(BaseModel):
    type: EventType = EventType.NEW_MESSAGE
    message_id: int
    room_id: int
    sender_id: int
    sender_username: str
    content: str
    created_at: datetime

    class Config:
        use_enum_values = True


class UserJoinedEvent(BaseModel):
    type: EventType = EventType.USER_JOINED
    room_id: int
    user_id: int
    username: str

    class Config:
        use_enum_values = True


class UserLeftEvent(BaseModel):
    type: EventType = EventType.USER_LEFT
    room_id: int
    user_id: int
    username: str

    class Config:
        use_enum_values = True


class PresenceUpdateEvent(BaseModel):
    type: EventType = EventType.PRESENCE_UPDATE
    user_id: int
    username: str
    is_online: bool
    last_seen: datetime | None = None

    class Config:
        use_enum_values = True


class TypingEvent(BaseModel):
    type: EventType = EventType.TYPING
    room_id: int
    user_id: int
    username: str
    is_typing: bool

    class Config:
        use_enum_values = True


class ReadReceiptEvent(BaseModel):
    type: EventType = EventType.READ_RECEIPT
    room_id: int
    message_id: int
    user_id: int
    username: str

    class Config:
        use_enum_values = True


class ErrorEvent(BaseModel):
    type: EventType = EventType.ERROR
    detail: str

    class Config:
        use_enum_values = True