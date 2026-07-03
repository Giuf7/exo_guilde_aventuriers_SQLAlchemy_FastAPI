from datetime import datetime
from typing import List

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from dal.models.base import Base


class Monstre(Base):
	__tablename__ = "monstres"

	id: Mapped[int] = mapped_column(primary_key=True)
	nom: Mapped[str] = mapped_column(String(100), nullable=False)
	type: Mapped[str] = mapped_column(String(50), nullable=False)
	niveau_danger: Mapped[int] = mapped_column(Integer, default=1)
	points_de_vie: Mapped[int] = mapped_column(Integer, default=10)
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

	quetes: Mapped[List["Quete"]] = relationship(back_populates="monstre")
