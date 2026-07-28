from backend.database.base import Base
from backend.database.connection import engine

from backend.models.user import User
from backend.models.refresh_token import RefreshToken

def initialize_database():
    Base.metadata.create_all(bind=engine)
    