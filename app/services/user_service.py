from ..repositories.user_repository import UserRepository
from .auth_service import pwd_context
from ..models.user import User

class UserService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)

    def hash_password(self, password: str) -> str:
        return pwd_context.hash(password)

    def get_user_info(self, user_id: int):
        user = self.user_repo.get_user_by_id(user_id)
        return {field: getattr(user, field) for field in ["username", "nickname", "avatar_url", "email", "created_at"]}
    
    def update_nickname(self, user_id: int, nickname: str) -> User:
        return self.user_repo.update_user_info(user_id, {"nickname": nickname})

    def update_avatar(self, user_id: int, avatar_url: str) -> User:
        return self.user_repo.update_user_info(user_id, {"avatar_url": avatar_url})
    
    def search_users(self, query: str, cur_user_id: int):
        users = self.user_repo.search_users_by_username(query, cur_user_id)
        return [
            {
                "id": user.id,
                "nickname": user.nickname,
                "avatar_url": user.avatar_url,
            }
            for user in users
        ]