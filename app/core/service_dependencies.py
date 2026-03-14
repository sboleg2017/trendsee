import asyncpg
import redis.asyncio as aioredis
from fastapi import Depends

from app.core.dependencies import get_db_pool, get_redis
from app.services.publication_service import PublicationService
from app.services.user_service import UserService


async def get_user_service(
    pool: asyncpg.Pool = Depends(get_db_pool),
) -> UserService:
    """DI: сервис пользователей."""
    return UserService(pool)


async def get_publication_service(
    pool: asyncpg.Pool = Depends(get_db_pool),
    redis: aioredis.Redis = Depends(get_redis),
) -> PublicationService:
    """DI: сервис публикаций."""
    return PublicationService(pool, redis)
