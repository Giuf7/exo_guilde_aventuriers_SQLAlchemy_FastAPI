from datetime import datetime
from typing import List, Optional

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from dal.models.base import Base


class Aventurier(Base):
	__tablename__ = "aventuriers"

	id: Mapped[int] = mapped_column(primary_key=True)
	nom: Mapped[str] = mapped_column(String(100), nullable=False)
	classe: Mapped[str] = mapped_column(String(50), nullable=False)
	niveau: Mapped[int] = mapped_column(Integer, default=1)
	or_gagne: Mapped[int] = mapped_column(Integer, default=0)
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

	guilde_id: Mapped[Optional[int]] = mapped_column(ForeignKey("guildes.id"), nullable=True)
	guilde: Mapped[Optional["Guilde"]] = relationship(back_populates="aventuriers")

	quetes: Mapped[List["Quete"]] = relationship(
		secondary="quete_aventuriers", back_populates="aventuriers"
	)
