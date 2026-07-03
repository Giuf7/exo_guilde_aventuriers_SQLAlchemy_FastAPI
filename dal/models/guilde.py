from datetime import datetime
from typing import List, Optional

from sqlalchemy import DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from dal.models.base import Base


class Guilde(Base):
	__tablename__ = "guildes"

	id: Mapped[int] = mapped_column(primary_key=True)
	nom: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
	description: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

	aventuriers: Mapped[List["Aventurier"]] = relationship(
		back_populates="guilde", cascade="all, delete-orphan"
	)
