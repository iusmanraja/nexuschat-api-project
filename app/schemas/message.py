from datetime import datetime
from pydantic import BaseModel,ConfigDict


class MessageBase(BaseModel):
    content: str


class MessageCreate(MessageBase):
    pass


class MessageResponse(MessageBase):
    id: int
    room_id: int
    sender_id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class MessageReadBase(BaseModel):
    message_id: int


class MessageReadCreate(MessageReadBase):
    pass


class MessageReadResponse(MessageReadBase):
    id: int
    user_id: int
    read_at: datetime

    model_config = ConfigDict(from_attributes=True)