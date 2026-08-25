from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Literal



class WSMessageEvent(BaseModel):
    type: Literal["message"] = "message"
    room_id: int
    sender_id: int
    content: str
    created_at: datetime



class WSTypingEvent(BaseModel):
    type: Literal["typing"] = "typing"
    room_id: int
    user_id: int
    is_typing: bool



class WSPresenceEvent(BaseModel):
    type: Literal["presence"] = "presence"
    user_id: int
    is_online: bool
    last_seen: Optional[datetime] = None



class WSReadReceiptEvent(BaseModel):
    type: Literal["read_receipt"] = "read_receipt"
    message_id: int
    user_id: int
    read_at: datetime