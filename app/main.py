from fastapi import FastAPI
from sqlalchemy import text

from app.config import settings
from app.database import engine
from app.routers.tasks import router as tasks_router

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="API REST para gerenciamento de tarefas.",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.include_router(tasks_router)


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/ready", tags=["Health"])
def readiness_check() -> dict[str, str]:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"status": "ready", "database": "connected"}
