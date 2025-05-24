from fastapi import APIRouter, Depends, Form, UploadFile, File, Query
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from ..services.user_service import UserService
from ..dependencies import get_db, verify_internal_request, get_current_user, get_user_service
from ..models.user import User
from ..utils.download_file import get_avatar_file
from typing import List
from ..schemas.user import UserOut, UserSelf, ProfileUpdateResponse, UserPreview

class UserAPI:
    def __init__(self):
        self.router = APIRouter(prefix="/users", tags=["Users"])
        self.router.add_api_route(
            "/{user_id}/",
            self.get_user,
            methods=["GET"],
            response_model=UserOut,
            summary="Получить информацию о пользователе",
            description="Возвращает публичную информацию о пользователе по его ID."
        )

        self.router.add_api_route(
            "/internal/{user_id}",
            self.get_user_internal,
            methods=["GET"],
            response_model=UserOut,
            summary="Внутренний запрос пользователя",
            description="Используется другими сервисами. Требует валидации внутреннего запроса."
        )

        self.router.add_api_route(
            "/me",
            self.get_current_user_data,
            methods=["GET"],
            response_model=UserSelf,
            summary="Получить свой профиль",
            description="Возвращает профиль текущего авторизованного пользователя."
        )

        self.router.add_api_route(
            "/update",
            self.update_profile,
            methods=["PATCH"],
            response_model=ProfileUpdateResponse,
            summary="Обновить профиль",
            description="Позволяет изменить имя и/или аватар текущего пользователя."
        )

        self.router.add_api_route(
            "/avatar/{filename}",
            self.get_avatar,
            methods=["GET"],
            summary="Получить аватар пользователя",
            description="Скачивает аватар пользователя по имени файла."
        )

        self.router.add_api_route(
            "/search",
            self.search_users,
            methods=["GET"],
            response_model=List[UserPreview],
            summary="Поиск пользователей",
            description="Ищет пользователей по строке запроса, исключая текущего пользователя."
        )

    def get_user(
            self, 
            user_id: int, 
            user_service: UserService = Depends(get_user_service)
    ):
        return user_service.get_user_info(user_id)
    
    def get_user_internal(
            self, 
            user_id: int,
            user_service: UserService = Depends(get_user_service), 
            dep=Depends(verify_internal_request)
    ):
        return user_service.get_user_info(user_id)

    def get_current_user_data(
            self, 
            current_user: User = Depends(get_current_user)
    ):
        return {
            "id": current_user.id,
            "email": current_user.email,
            "name": current_user.nickname,
            "avatar": current_user.avatar_url,
        }

    async def update_profile(
        self,
        name: str = Form(...),
        avatar: UploadFile | None = File(None),
        current_user: User = Depends(get_current_user),
        user_service: UserService = Depends(get_user_service)
    ):

        avatar_url = None
        if avatar:
            from ..utils.upload_file import upload_file_to_minio
            avatar_url = await upload_file_to_minio(avatar, "avatars")
            user_service.update_avatar(current_user.id, avatar_url)

        user_service.update_nickname(current_user.id, name)

        return {"detail": "Profile updated", "avatar_url": avatar_url}
    
    def get_avatar(
            self, 
            filename: str
    ):
        return get_avatar_file(filename)
    
    def search_users(
            self, 
            query: str = Query(..., min_length=1), 
            db: Session = Depends(get_db), 
            current_user: User = Depends(get_current_user), 
            user_service: UserService = Depends(get_user_service)
            ):
        return user_service.search_users(query, current_user.id)

user_api = UserAPI()
router = user_api.router    