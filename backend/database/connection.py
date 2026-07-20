from sqlalchemy import create_engine
from backend.config.settings import settings

engine = create_engine(
    settings.database_url,
    echo=settings.database_echo
)