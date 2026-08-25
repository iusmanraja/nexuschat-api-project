from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.room import Room
from app.models.room_member import RoomMember


class RoomRepository:
    def __init__(self, db: Session):
        self.db = db


    def create(self, name: Optional[str], is_group: bool, created_by: int) -> Room:
        room = Room(name=name, is_group=is_group, created_by=created_by)
        self.db.add(room)
        self.db.commit()
        self.db.refresh(room)
        return room


    def get_by_id(self, room_id: int) -> Optional[Room]:
        result = self.db.execute(select(Room).where(Room.id == room_id))
        return result.scalar_one_or_none()


    def get_rooms_for_user(self, user_id: int) -> List[Room]:
        result = self.db.execute(
            select(Room)
            .join(RoomMember, RoomMember.room_id == Room.id)
            .where(RoomMember.user_id == user_id)
        )
        return list(result.scalars().all())


    def add_member(self, room_id: int, user_id: int) -> RoomMember:
        member = RoomMember(room_id=room_id, user_id=user_id)
        self.db.add(member)
        self.db.commit()
        self.db.refresh(member)
        return member


    def get_member(self, room_id: int, user_id: int) -> Optional[RoomMember]:
        result = self.db.execute(
            select(RoomMember).where(
                RoomMember.room_id == room_id,
                RoomMember.user_id == user_id,
            )
        )
        return result.scalar_one_or_none()


    def get_room_members(self, room_id: int) -> List[RoomMember]:
        result = self.db.execute(
            select(RoomMember).where(RoomMember.room_id == room_id)
        )
        return list(result.scalars().all())


    def remove_member(self, member: RoomMember) -> None:
        self.db.delete(member)
        self.db.commit()


    def delete(self, room: Room) -> None:
        self.db.delete(room)
        self.db.commit()