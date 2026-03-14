from fastapi import APIRouter, Depends, status

from app.core.security import create_token, get_current_user_id
from app.core.service_dependencies import get_user_service
from app.schemas.user import (
    TokenResponse,
    UserCreate,
    UserCreateResponse,
    UserResponse,
    UserUpdate,
)
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["Пользователи"])


@router.post(
    "",
    response_model=UserCreateResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Создать пользователя",
)
async def create_user(
    body: UserCreate,
    service: UserService = Depends(get_user_service),
):
    user = await service.create(body.name)
    token = create_token(user["id"])
    return UserCreateResponse(user=UserResponse(**user), token=token)


@router.get(
    "/{user_id}/token",
    response_model=TokenResponse,
    summary="Получить токен по id (для тестирования)",
)
async def get_token(
    user_id: int,
    service: UserService = Depends(get_user_service),
):
    await service.get_by_id(user_id)  # проверка существования
    token = create_token(user_id)
    return TokenResponse(token=token)


@router.patch(
    "/me",
    response_model=UserResponse,
    summary="Изменить имя текущего пользователя",
)
async def update_user(
    body: UserUpdate,
    user_id: int = Depends(get_current_user_id),
    service: UserService = Depends(get_user_service),
):
    return await service.update_name(user_id, body.name)


@router.delete(
    "/me",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Удалить текущего пользователя",
)
async def delete_user(
    user_id: int = Depends(get_current_user_id),
    service: UserService = Depends(get_user_service),
):
    await service.delete(user_id)
