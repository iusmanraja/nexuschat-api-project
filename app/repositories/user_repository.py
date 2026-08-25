from typing import Optional
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.user import User


class UserRepository:
    def __init__(self, db: Session):
        self.db = db


    def create(self, name: str, email: str, hashed_password: str) -> User:
        user = User(name=name, email=email, password=hashed_password)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user


    def get_by_id(self, user_id: int) -> Optional[User]:
        result = self.db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()


    def get_by_email(self, email: str) -> Optional[User]:
        result = self.db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()


    def update(self, user: User, **kwargs) -> User:
        for key, value in kwargs.items():
            setattr(user, key, value)
        self.db.commit()
        self.db.refresh(user)
        return user


    def set_online_status(self, user: User, is_online: bool) -> User:
        user.is_online = is_online
        self.db.commit()
        self.db.refresh(user)
        return user


    def delete(self, user: User) -> None:
        self.db.delete(user)
        self.db.commit()