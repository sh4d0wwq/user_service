from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from ..db.database import SessionLocal
from ..services.auth_service import AuthService
from ..schemas.user import UserCreate, UserLogin, AuthResponse
from ..services.jwt_service import JWTService
from ..dependencies import get_db, get_auth_service

class AuthAPI:
    def __init__(self):
        self.router = APIRouter(prefix="/auth", tags=["Authentication"])
        self.router.add_api_route(
            "/register",
            self.register_user,
            methods=["POST"],
            summary="Регистрация нового пользователя",
            description="Создает нового пользователя и устанавливает access и refresh токены в cookies.",
            response_model=AuthResponse
        )
        self.router.add_api_route(
            "/login",
            self.login_user,
            methods=["POST"],
            summary="Авторизация пользователя",
            description="Аутентифицирует пользователя и устанавливает токены в cookies.",
            response_model=AuthResponse
        )
        self.router.add_api_route(
            "/logout",
            self.logout,
            methods=["POST"],
            summary="Выход из системы",
            description="Удаляет access и refresh токены из cookies.",
        )

    def register_user(
            self, 
            response: Response, 
            user: UserCreate, 
            auth_service: AuthService = Depends(get_auth_service)
    ):
        user_db = auth_service.register_user(user)
        access_token = JWTService.create_access_token({"sub": str(user_db.id)})
        refresh_token = JWTService.create_refresh_token({"sub": str(user_db.id)})

        response.set_cookie(
            key="access_token",
            value=access_token,
            httponly=True, 
            max_age=60 * 15  
        )

        response.set_cookie(
            key="refresh_token",
            value=refresh_token,
            httponly=True,
            max_age=60 * 60 * 24 * 15 
        )

        return {"user_id": user_db.id}


    def login_user(
            self, 
            response: Response, 
            user: UserLogin, 
            auth_service: AuthService = Depends(get_auth_service)
    ):
        user_db = auth_service.authenticate_user(user)
        if not user_db:
            raise HTTPException(status_code=401, detail="Invalid username or password")
        
        access_token = JWTService.create_access_token({"sub": str(user_db.id)})
        refresh_token = JWTService.create_refresh_token({"sub": str(user_db.id)})

        response.set_cookie(
            key="access_token",
            value=access_token,
            httponly=True, 
            max_age=60 * 15  
        )

        response.set_cookie(
            key="refresh_token",
            value=refresh_token,
            httponly=True,
            max_age=60 * 60 * 24 * 15 
        )

        return {"user_id": user_db.id}
    
    def logout(
            self, 
            response: Response
    ):
        response.delete_cookie("access_token")
        response.delete_cookie("refresh_token")
        return {"message": "Logged out successfully"}



auth_api = AuthAPI()
router = auth_api.router    