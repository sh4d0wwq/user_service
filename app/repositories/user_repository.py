from sqlalchemy.orm import Session
from app.models.user import User
from typing import List

class UserRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_user_by_email(self, email: str) -> User | None:
        return self.db.query(User).where(User.email == email).first()
    
    def get_user_by_username(self, username: str) -> User | None:
        return self.db.query(User).where(User.username == username).first()
    
    def get_user_by_id(self, id: int) -> User | None:
        return self.db.query(User).where(User.id == id).first()

    def create_user(self, username: str, email: str, hashed_password: str) -> User | None:
        if not self.db.query(User).where(User.email==email).first():
            new_user = User(username=username, email=email, hashed_password=hashed_password, nickname=username)
            self.db.add(new_user)
            self.db.commit()
            self.db.refresh(new_user)
            return new_user
        return None
    
    def update_user_info(self, user_id: int, updates: dict) -> User | None:
        user = self.get_user_by_id(user_id)
        if not user:
            return None
        for key, value in updates.items():
            setattr(user, key, value)
        self.db.commit()
        self.db.refresh(user)
        return user
    
    def search_users_by_username(self, query: str, cur_user_id: int, limit: int = 10) -> List[User] | None:
        return (
            self.db.query(User)
            .filter(User.username.ilike(f"%{query}%"), User.id != cur_user_id)
            .limit(limit)
            .all()
        )
