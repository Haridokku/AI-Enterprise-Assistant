from sqlalchemy import Boolean
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime
from sqlalchemy import func
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.orm import mapped_column

from backend.database.base import Base

class User(Base):
    __tablename__ = "users"

    id:Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    username:Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email:Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    password:Mapped[str]= mapped_column(
        String(250),
        nullable=False
    )

    role:Mapped[str] = mapped_column(
        String(50),
        default="user"
    )

    is_active:Mapped[bool] = mapped_column(
        Boolean,
        default= True
    )

    created_at:Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default = func.now()
    )

    updated_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    refresh_tokens = relationship(
        "RefreshToken",
        back_populates="user",
        cascade="all, delete-orphan"
    )