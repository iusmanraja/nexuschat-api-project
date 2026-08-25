from datetime import datetime
from pydantic import BaseModel, EmailStr, ConfigDict, Field



class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr



class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=72)



class UserUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=50)
    email: EmailStr | None = None



class UserResponse(UserBase):
    id: int
    is_online: bool
    last_seen: datetime | None
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)



class UserPublic(BaseModel):
    id: int
    name: str
    is_online: bool
    last_seen: datetime | None
    model_config = ConfigDict(from_attributes=True)



class PresenceResponse(BaseModel):
    user_id: int
    is_online: bool
    last_seen: datetime | None = None
    model_config = ConfigDict(from_attributes=True)