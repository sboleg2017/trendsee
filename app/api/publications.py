from fastapi import APIRouter, Depends, Query, status

from app.core.security import get_current_user_id
from app.core.service_dependencies import get_publication_service
from app.schemas.publication import (
    PublicationCreate,
    PublicationListResponse,
    PublicationResponse,
    PublicationUpdate,
)
from app.services.publication_service import PublicationService

router = APIRouter(prefix="/publications", tags=["Публикации"])


@router.post(
    "",
    response_model=PublicationResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Создать публикацию",
)
async def create_publication(
    body: PublicationCreate,
    user_id: int = Depends(get_current_user_id),
    service: PublicationService = Depends(get_publication_service),
):
    return await service.create(user_id, body.title, body.text)


@router.patch(
    "/{pub_id}",
    response_model=PublicationResponse,
    summary="Изменить публикацию",
)
async def update_publication(
    pub_id: int,
    body: PublicationUpdate,
    user_id: int = Depends(get_current_user_id),
    service: PublicationService = Depends(get_publication_service),
):
    return await service.update(pub_id, user_id, body.title, body.text)


@router.delete(
    "/{pub_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Удалить публикацию",
)
async def delete_publication(
    pub_id: int,
    user_id: int = Depends(get_current_user_id),
    service: PublicationService = Depends(get_publication_service),
):
    await service.delete(pub_id, user_id)


@router.get(
    "/user/{user_id}",
    response_model=PublicationListResponse,
    summary="Получить все публикации пользователя",
)
async def get_user_publications(
    user_id: int,
    page: int = Query(1, ge=1, description="Номер страницы"),
    per_page: int = Query(10, ge=1, le=100, description="Записей на странице"),
    _current_user: int = Depends(get_current_user_id),
    service: PublicationService = Depends(get_publication_service),
):
    return await service.get_by_user(user_id, page, per_page)
