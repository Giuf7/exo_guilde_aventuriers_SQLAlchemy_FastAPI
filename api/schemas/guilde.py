from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class GuildeBase(BaseModel):
	nom: str = Field(min_length=1, max_length=100)
	description: Optional[str] = Field(default=None, max_length=500)


class GuildeCreate(GuildeBase):
	pass


class GuildeUpdate(BaseModel):
	nom: Optional[str] = Field(default=None, min_length=1, max_length=100)
	description: Optional[str] = Field(default=None, max_length=500)


class GuildeOut(GuildeBase):
	id: int
	created_at: datetime

	model_config = {"from_attributes": True}


class AventurierResume(BaseModel):
	id: int
	nom: str
	classe: str
	niveau: int

	model_config = {"from_attributes": True}


class GuildeDetail(GuildeOut):
	aventuriers: List[AventurierResume] = []


class ReputationOut(BaseModel):
	guilde_id: int
	guilde_nom: str
	nombre_aventuriers: int
	quetes_terminees: int
	reputation_totale: int
