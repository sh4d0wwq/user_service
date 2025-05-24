from sqlalchemy import Column, Integer, String
from sqlalchemy.sql import func
from ..db.database import Base

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    nickname = Column(String)
    email = Column(String, unique=True)
    avatar_url = Column(String, unique=True)
    hashed_password = Column(String)
    created_at = Column(String, default=func.now())