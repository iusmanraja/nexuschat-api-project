from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class RoomBase(BaseModel):
    name: Optional[str] = None
    is_group: bool = False


class RoomCreate(RoomBase):
    pass


class RoomUpdate(BaseModel):
    name: Optional[str] = None


class RoomResponse(RoomBase):
    id: int
    created_by: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class RoomMemberBase(BaseModel):
    room_id: int
    user_id: int


class RoomMemberCreate(RoomMemberBase):
    pass


class RoomMemberResponse(RoomMemberBase):
    id: int
    joined_at: datetime
    model_config = ConfigDict(from_attributes=True)