from fastapi import APIRouter

from backend.schemas.health import HealthResponse

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)

@router.get("/", response_model=HealthResponse)
def health_check():
    return HealthResponse(
        status="running",
        message="AI Enterprise Assistant is up and running!"
    )