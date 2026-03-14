import asyncio

import asyncpg

from app.core.config import settings


class Database:
    """Асинхронный пул подключений к PostgreSQL с повторными попытками."""

    def __init__(self) -> None:
        self._pool: asyncpg.Pool | None = None

    async def connect(self, retries: int = 10, delay: float = 2.0) -> None:
        """Подключение с повторными попытками (PostgreSQL может ещё стартовать)."""
        for attempt in range(1, retries + 1):
            try:
                self._pool = await asyncpg.create_pool(
                    dsn=settings.database_url,
                    min_size=2,
                    max_size=10,
                )
                print(f"✅ PostgreSQL connected (attempt {attempt})")
                return
            except (asyncpg.CannotConnectNowError, OSError, ConnectionRefusedError) as e:
                if attempt == retries:
                    raise
                print(f"⏳ PostgreSQL not ready (attempt {attempt}/{retries}): {e}")
                await asyncio.sleep(delay)

    async def disconnect(self) -> None:
        if self._pool:
            await self._pool.close()

    @property
    def pool(self) -> asyncpg.Pool:
        if self._pool is None:
            raise RuntimeError("Database pool is not initialized")
        return self._pool


database = Database()
