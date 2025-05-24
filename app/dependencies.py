from fastapi import Request, HTTPException, Depends, Header, status
from app.repositories.user_repository import UserRepository
from app.db.database import SessionLocal
from sqlalchemy.orm import Session
from .config import Config
from .models.user import User
from .services.auth_service import AuthService
from .services.user_service import UserService

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(request: Request, db: Session = Depends(get_db)) -> User:
    user_id = int(getattr(request.state, "user_id", None))
    if not user_id:
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    user_repo = UserRepository(db)
    user = user_repo.get_user_by_id(user_id)
    if user is None:
        raise HTTPException(status_code=401, detail="User not found")
    
    return user

def verify_internal_request(x_internal_secret: str = Header(...)):
    if x_internal_secret != Config.INTERNAL_SECRET:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Unauthorized internal request"
        )
    
def get_auth_service(db: Session = Depends(get_db)) -> AuthService:
        return AuthService(UserRepository(db))

def get_user_service(db: Session = Depends(get_db)) -> UserService:
        return UserService(UserRepository(db))