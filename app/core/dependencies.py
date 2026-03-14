import asyncpg
import redis.asyncio as aioredis

from app.db.postgres import database
from app.db.redis import redis_client


async def get_db_pool() -> asyncpg.Pool:
    """DI: пул подключений к PostgreSQL."""
    return database.pool


async def get_redis() -> aioredis.Redis:
    """DI: клиент Redis."""
    return redis_client.client
