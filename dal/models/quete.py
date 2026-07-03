import enum
from datetime import datetime
from typing import List, Optional

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from dal.models.base import Base


class DifficulteQuete(str, enum.Enum):
	FACILE = "facile"
	MOYENNE = "moyenne"
	DIFFICILE = "difficile"
	LEGENDAIRE = "legendaire"


class StatutQuete(str, enum.Enum):
	OUVERTE = "ouverte"
	EN_COURS = "en_cours"
	TERMINEE = "terminee"


class Quete(Base):
	__tablename__ = "quetes"

	id: Mapped[int] = mapped_column(primary_key=True)
	titre: Mapped[str] = mapped_column(String(150), nullable=False)
	description: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
	difficulte: Mapped[DifficulteQuete] = mapped_column(
		Enum(DifficulteQuete), default=DifficulteQuete.FACILE
	)
	statut: Mapped[StatutQuete] = mapped_column(Enum(StatutQuete), default=StatutQuete.OUVERTE)
	recompense_or: Mapped[int] = mapped_column(Integer, default=0)
	recompense_reputation: Mapped[int] = mapped_column(Integer, default=0)
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
	cloturee_le: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

	monstre_id: Mapped[Optional[int]] = mapped_column(ForeignKey("monstres.id"), nullable=True)
	monstre: Mapped[Optional["Monstre"]] = relationship(back_populates="quetes")

	aventuriers: Mapped[List["Aventurier"]] = relationship(
		secondary="quete_aventuriers", back_populates="quetes"
	)
