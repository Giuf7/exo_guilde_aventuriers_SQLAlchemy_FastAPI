from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field

from dal.models.quete import DifficulteQuete, StatutQuete
from api.schemas.monstre import MonstreOut


class QueteBase(BaseModel):
	titre: str = Field(min_length=1, max_length=150)
	description: Optional[str] = Field(default=None, max_length=500)
	difficulte: DifficulteQuete = DifficulteQuete.FACILE
	recompense_or: int = Field(default=0, ge=0)
	recompense_reputation: int = Field(default=0, ge=0)
	monstre_id: Optional[int] = None


class QueteCreate(QueteBase):
	pass


class QueteUpdate(BaseModel):
	titre: Optional[str] = Field(default=None, min_length=1, max_length=150)
	description: Optional[str] = Field(default=None, max_length=500)
	difficulte: Optional[DifficulteQuete] = None
	recompense_or: Optional[int] = Field(default=None, ge=0)
	recompense_reputation: Optional[int] = Field(default=None, ge=0)
	monstre_id: Optional[int] = None


class AventurierResume(BaseModel):
	id: int
	nom: str
	classe: str
	niveau: int

	model_config = {"from_attributes": True}


class QueteOut(QueteBase):
	id: int
	statut: StatutQuete
	created_at: datetime
	cloturee_le: Optional[datetime] = None

	model_config = {"from_attributes": True}


class QueteDetail(QueteOut):
	aventuriers: List[AventurierResume] = []
	monstre: Optional[MonstreOut] = None


class GainAventurier(BaseModel):
	aventurier_id: int
	nom: str
	or_recu: int


class ClotureQueteOut(BaseModel):
	quete: QueteOut
	gains_par_aventurier: List[GainAventurier]
	reputation_distribuee_aux_guildes: int
