import asyncpg
from fastapi import HTTPException, status


class UserService:
    """Сервис для работы с пользователями."""

    def __init__(self, pool: asyncpg.Pool) -> None:
        self._pool = pool

    async def create(self, name: str) -> dict:
        async with self._pool.acquire() as conn:
            row = await conn.fetchrow(
                """
                INSERT INTO users (name)
                VALUES ($1)
                RETURNING id, name, created_at, updated_at
                """,
                name,
            )
            return dict(row)

    async def get_by_id(self, user_id: int) -> dict:
        async with self._pool.acquire() as conn:
            row = await conn.fetchrow(
                "SELECT id, name, created_at, updated_at FROM users WHERE id = $1",
                user_id,
            )
            if not row:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Пользователь не найден",
                )
            return dict(row)

    async def update_name(self, user_id: int, name: str) -> dict:
        async with self._pool.acquire() as conn:
            row = await conn.fetchrow(
                """
                UPDATE users
                SET name = $1, updated_at = NOW()
                WHERE id = $2
                RETURNING id, name, created_at, updated_at
                """,
                name,
                user_id,
            )
            if not row:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Пользователь не найден",
                )
            return dict(row)

    async def delete(self, user_id: int) -> None:
        async with self._pool.acquire() as conn:
            result = await conn.execute(
                "DELETE FROM users WHERE id = $1", user_id
            )
            if result == "DELETE 0":
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Пользователь не найден",
                )

    async def exists(self, user_id: int) -> bool:
        async with self._pool.acquire() as conn:
            row = await conn.fetchrow(
                "SELECT 1 FROM users WHERE id = $1", user_id
            )
            return row is not None
