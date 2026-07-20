from fastapi import FastAPI
from backend.config import settings
from backend.api.v1.health import router as health_router

app = FastAPI(
    title=settings.project_name,
    version=settings.project_version,
    description=settings.description
)

app.include_router(
        health_router, 
        prefix=settings.api_v1_prefix)