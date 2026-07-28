from contextlib import asynccontextmanager

from fastapi import FastAPI
from backend.config.settings import settings

from backend.api.v1.health import router as health_router
from backend.api.v1.user import router as user_router
from backend.api.v1.auth import router as auth_router

from fastapi import Depends
from sqlalchemy.orm import Session
from backend.database.init_db import initialize_database
from backend.database.session import get_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield
    print("Shutting Down Application...")

app = FastAPI(
    title=settings.project_name,
    version=settings.project_version,
    description=settings.description,
    lifespan=lifespan
)

app.include_router(
        health_router, 
        prefix=settings.api_v1_prefix
        )
app.include_router(
    user_router,
    prefix = settings.api_v1_prefix
)
app.include_router(
    auth_router,
    prefix = settings.api_v1_prefix
)

@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    return {"message": "Database connection successful!"}