from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship, Mapped, mapped_column

from backend.database.base import Base

class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id:Mapped[int] = mapped_column(Integer, primary_key=True, index= True)

    user_id:Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)

    token:Mapped[str] = mapped_column(String, unique=True, nullable=False)

    expires_at:Mapped[DateTime] = mapped_column(DateTime, nullable=False)
    
    created_at:Mapped[DateTime] = mapped_column(DateTime, server_default = func.now())

    user = relationship(
        "User",
        back_populates="refresh_tokens"
    )