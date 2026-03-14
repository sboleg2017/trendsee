from datetime import datetime

from pydantic import BaseModel, Field


class PublicationCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=500, examples=["Мой первый пост"])
    text: str = Field(..., min_length=1, examples=["Содержание публикации..."])


class PublicationUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=500)
    text: str | None = Field(None, min_length=1)


class PublicationResponse(BaseModel):
    id: int
    user_id: int
    title: str
    text: str
    created_at: datetime
    updated_at: datetime
    source: str = Field(
        default="postgres",
        description="Источник данных: redis (горячая) или postgres",
    )


class PublicationListResponse(BaseModel):
    items: list[PublicationResponse]
    total: int
    page: int
    per_page: int
    has_more: bool
