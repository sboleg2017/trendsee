import asyncio
import json
from datetime import datetime, timezone

import asyncpg
import redis.asyncio as aioredis
from fastapi import HTTPException, status

# TTL кэша — 10 минут (в секундах).
_HOT_TTL = 600


class PublicationService:
    """Сервис публикаций с логикой горячего кэширования."""

    def __init__(self, pool: asyncpg.Pool, redis: aioredis.Redis) -> None:
        self._pool = pool
        self._redis = redis

    # ── Helpers ──────────────────────────────────────────────

    @staticmethod
    def _serialize(row: dict) -> str:
        """Сериализовать запись в JSON для Redis."""
        data = dict(row)
        for key, value in data.items():
            if isinstance(value, datetime):
                data[key] = value.isoformat()
        return json.dumps(data, ensure_ascii=False)

    @staticmethod
    def _deserialize(raw: str) -> dict:
        """Десериализовать JSON из Redis."""
        return json.loads(raw)

    def _cache_key(self, pub_id: int) -> str:
        return f"pub:{pub_id}"

    def _user_pubs_key(self, user_id: int) -> str:
        return f"user_pubs:{user_id}"

    # ── Create ──────────────────────────────────────────────

    async def create(self, user_id: int, title: str, text: str) -> dict:
        async with self._pool.acquire() as conn:
            row = await conn.fetchrow(
                """
                INSERT INTO publications (user_id, title, text)
                VALUES ($1, $2, $3)
                RETURNING id, user_id, title, text, created_at, updated_at
                """,
                user_id,
                title,
                text,
            )
            pub = dict(row)

        # Кэшируем в Redis на 10 минут.
        await self._redis.setex(
            self._cache_key(pub["id"]),
            _HOT_TTL,
            self._serialize(pub),
        )
        # Добавляем id в множество «горячих» публикаций пользователя.
        await self._redis.sadd(self._user_pubs_key(user_id), pub["id"])
        await self._redis.expire(self._user_pubs_key(user_id), _HOT_TTL)

        pub["source"] = "redis"
        return pub

    # ── Update ──────────────────────────────────────────────

    async def update(
        self, pub_id: int, user_id: int, title: str | None, text: str | None
    ) -> dict:
        # Собираем SET-часть динамически.
        fields: list[str] = []
        values: list = []
        idx = 1

        if title is not None:
            fields.append(f"title = ${idx}")
            values.append(title)
            idx += 1
        if text is not None:
            fields.append(f"text = ${idx}")
            values.append(text)
            idx += 1

        if not fields:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Нечего обновлять",
            )

        fields.append(f"updated_at = NOW()")
        values.append(pub_id)
        values.append(user_id)

        query = f"""
            UPDATE publications
            SET {', '.join(fields)}
            WHERE id = ${idx} AND user_id = ${idx + 1}
            RETURNING id, user_id, title, text, created_at, updated_at
        """

        async with self._pool.acquire() as conn:
            row = await conn.fetchrow(query, *values)

        if not row:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Публикация не найдена",
            )

        pub = dict(row)

        # Обновляем кэш, если он ещё жив.
        cache_key = self._cache_key(pub_id)
        ttl = await self._redis.ttl(cache_key)
        if ttl > 0:
            await self._redis.setex(cache_key, ttl, self._serialize(pub))

        pub["source"] = "postgres"
        return pub

    # ── Delete ──────────────────────────────────────────────

    async def delete(self, pub_id: int, user_id: int) -> None:
        async with self._pool.acquire() as conn:
            result = await conn.execute(
                "DELETE FROM publications WHERE id = $1 AND user_id = $2",
                pub_id,
                user_id,
            )
        if result == "DELETE 0":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Публикация не найдена",
            )

        # Удаляем из кэша.
        await self._redis.delete(self._cache_key(pub_id))
        await self._redis.srem(self._user_pubs_key(user_id), pub_id)

    # ── Get all by user (HOT CACHE LOGIC) ──────────────────

    async def get_by_user(
        self, user_id: int, page: int = 1, per_page: int = 10
    ) -> dict:
        """
        Получить публикации пользователя.

        Логика:
        1. Из Postgres забираем полный список id + created_at (постранично).
        2. Для каждой публикации проверяем Redis.
        3. Если есть в Redis (горячая) — берём оттуда.
        4. Если нет — берём из Postgres + искусственная задержка 2 сек.
        """
        offset = (page - 1) * per_page

        async with self._pool.acquire() as conn:
            # Общее количество публикаций пользователя.
            total = await conn.fetchval(
                "SELECT COUNT(*) FROM publications WHERE user_id = $1",
                user_id,
            )

            # Список id для текущей страницы.
            rows = await conn.fetch(
                """
                SELECT id FROM publications
                WHERE user_id = $1
                ORDER BY created_at DESC
                LIMIT $2 OFFSET $3
                """,
                user_id,
                per_page,
                offset,
            )

        pub_ids = [row["id"] for row in rows]
        publications: list[dict] = []

        # Разделяем: горячие (Redis) и холодные (Postgres).
        hot_ids: list[int] = []
        cold_ids: list[int] = []

        for pub_id in pub_ids:
            cached = await self._redis.get(self._cache_key(pub_id))
            if cached:
                pub = self._deserialize(cached)
                pub["source"] = "redis"
                publications.append(pub)
                hot_ids.append(pub_id)
            else:
                cold_ids.append(pub_id)

        # Холодные публикации — из Postgres с задержкой.
        if cold_ids:
            await asyncio.sleep(2)  # Симуляция нагрузки

            async with self._pool.acquire() as conn:
                cold_rows = await conn.fetch(
                    """
                    SELECT id, user_id, title, text, created_at, updated_at
                    FROM publications
                    WHERE id = ANY($1)
                    ORDER BY created_at DESC
                    """,
                    cold_ids,
                )
            for row in cold_rows:
                pub = dict(row)
                pub["source"] = "postgres"
                publications.append(pub)

        # Сортируем по дате создания (desc) — чтобы порядок был единый.
        publications.sort(key=lambda p: p["created_at"], reverse=True)

        has_more = (offset + per_page) < total

        return {
            "items": publications,
            "total": total,
            "page": page,
            "per_page": per_page,
            "has_more": has_more,
        }
