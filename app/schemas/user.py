from pydantic import BaseModel
from typing import Optional

class UserBase(BaseModel):
    email: str

class UserCreate(UserBase):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class NicknameUpdate(BaseModel):
    nickname: str

class PasswordUpdate(BaseModel):
    old_password: str
    new_password: str

class UserPreview(BaseModel):
    id: int
    nickname: str
    avatar_url: Optional[str] = None

    class Config:
        orm_mode = True

class UserOut(BaseModel):
    nickname: str
    avatar_url: Optional[str] = None
    username: str
    email: str

class UserSelf(BaseModel):
    id: int
    email: str
    name: str
    avatar: Optional[str] = None

class ProfileUpdateResponse(BaseModel):
    detail: str
    avatar_url: Optional[str] = None

class AuthResponse(BaseModel):
    user_id: int
