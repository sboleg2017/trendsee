from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.publications import router as publications_router
from app.api.users import router as users_router
from app.db.init_db import init_tables
from app.db.postgres import database
from app.db.redis import redis_client


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifecycle: подключение к БД и Redis при старте, отключение при остановке."""
    await database.connect()
    await redis_client.connect()
    await init_tables(database.pool)
    yield
    await redis_client.disconnect()
    await database.disconnect()


app = FastAPI(
    title="Trendsee API",
    description="Сервис ленты публикаций с кэшированием и JWT-авторизацией",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS для фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Роутеры
app.include_router(users_router, prefix="/api")
app.include_router(publications_router, prefix="/api")


@app.get("/", tags=["Health"])
async def root():
    return {"status": "ok", "service": "Trendsee API"}
