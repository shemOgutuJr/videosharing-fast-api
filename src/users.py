import uuid
from typing import Optional
from fastapi import Depends, Response, HTTPException
from fastapi_users import BaseUserManager, FastAPIUsers , UUIDIDMixin , models
from fastapi_users.authentication import (AuthenticationBackend , BearerTransport , JWTStrategy)
from fastapi_users.db import SQLAlchemyUserDatabase
from starlette.requests import Request

from src.database import  User, get_user_db


SECRET = "MySecretKey"


class UserManager(UUIDIDMixin, BaseUserManager[User, uuid.UUID]):
    reset_password_token_secret =  SECRET
    verification_token_secret = SECRET

    async def on_after_register(
        self, user: models.UP, request: Request | None = None
    ) -> None:
        print(f'User {user} has registered')

    async def on_after_forgot_password(
        self, user: models.UP, token: str, request: Request | None = None
    ) -> None:
        print(f'User {user} has forgot their password')

    async def on_after_verify(
        self, user: models.UP, request: Request | None = None
    ) -> None:
        print(f'User {user} has verified')

async def get_user_manager(user_db:SQLAlchemyUserDatabase = Depends(get_user_db)):
    yield UserManager(user_db)

bearer_transport = BearerTransport(tokenUrl="auth/jwt/login")

def get_jwt_strategy():
    return JWTStrategy( secret=SECRET, lifetime_seconds=86400 )

auth_backend = AuthenticationBackend(
    name="jwt",
    transport=bearer_transport,
    get_strategy=get_jwt_strategy,
)

fastapi_users = FastAPIUsers[User, uuid.UUID](get_user_manager, [auth_backend])
current_active_user = fastapi_users.current_user(active=True)

