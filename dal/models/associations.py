from datetime import datetime

from sqlalchemy import Column, ForeignKey, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from dal.models.base import Base


class QueteAventurier(Base):
	"""Table d'association N-N entre Quete et Aventurier (une quete peut avoir
	plusieurs aventuriers assignes, un aventurier peut participer a plusieurs quetes)."""

	__tablename__ = "quete_aventuriers"

	quete_id: Mapped[int] = mapped_column(ForeignKey("quetes.id"), primary_key=True)
	aventurier_id: Mapped[int] = mapped_column(ForeignKey("aventuriers.id"), primary_key=True)
	assigne_le: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
