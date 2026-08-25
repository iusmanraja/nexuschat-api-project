from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories.room_repository import RoomRepository


class RoomService:
    def __init__(self, db: Session):
        self.db = db
        self.room_repo = RoomRepository(db)


    def create_room(self, room_data, creator):
        room = self.room_repo.create(
            name=room_data.name,
            is_group=room_data.is_group,
            created_by=creator.id,
        )
        self.room_repo.add_member(room.id, creator.id)
        return room


    def create_direct_room(self, user_a_id: int, user_b_id: int):
        room = self.room_repo.create(name=None, is_group=False, created_by=user_a_id)
        self.room_repo.add_member(room.id, user_a_id)
        self.room_repo.add_member(room.id, user_b_id)
        return room


    def create_group_room(self, name: str, creator_id: int, member_ids: list[int]):
        room = self.room_repo.create(name=name, is_group=True, created_by=creator_id)
        self.room_repo.add_member(room.id, creator_id)
        for member_id in member_ids:
            if member_id != creator_id:
                self.room_repo.add_member(room.id, member_id)
        return room


    def get_user_rooms(self, user_id: int):
        return self.room_repo.get_rooms_for_user(user_id)


    def join_room(self, room_id: int, user_id: int):
        room = self._get_room_or_404(room_id)
        existing = self.room_repo.get_member(room_id, user_id)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="You are already a member of this room",
            )
        return self.room_repo.add_member(room_id, user_id)


    def get_room_members(self, room_id: int):
        return self.room_repo.get_room_members(room_id)


    def add_member_to_room(self, room_id: int, user_id: int, requester_id: int):
        self._ensure_is_member(room_id, requester_id)
        room = self._get_room_or_404(room_id)
        if not room.is_group:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot add members to a direct (1-on-1) room",
            )
        existing = self.room_repo.get_member(room_id, user_id)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User is already a member of this room",
            )
        return self.room_repo.add_member(room_id, user_id)


    def remove_member_from_room(self, room_id: int, user_id: int, requester_id: int):
        self._ensure_is_member(room_id, requester_id)
        member = self.room_repo.get_member(room_id, user_id)
        if not member:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Member not found in this room",
            )
        self.room_repo.remove_member(member)


    def _get_room_or_404(self, room_id: int):
        room = self.room_repo.get_by_id(room_id)
        if not room:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")
        return room


    def _ensure_is_member(self, room_id: int, user_id: int):
        member = self.room_repo.get_member(room_id, user_id)
        if not member:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not a member of this room",
            )