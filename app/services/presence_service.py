from datetime import datetime, timezone
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository


class PresenceService:
    def __init__(self, db: Session):
        self.db = db
        self.user_repo = UserRepository(db)


    def set_online(self, user_id: int):
        user = self._get_user_or_404(user_id)
        return self.user_repo.set_online_status(user, is_online=True)


    def set_offline(self, user_id: int):
        user = self._get_user_or_404(user_id)
        updated_user = self.user_repo.set_online_status(user, is_online=False)
        return self.user_repo.update(updated_user, last_seen=datetime.now(timezone.utc))


    def get_status(self, user_id: int):
        user = self._get_user_or_404(user_id)
        return {"user_id": user.id, "is_online": user.is_online, "last_seen": user.last_seen}


    def _get_user_or_404(self, user_id: int):
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        return user