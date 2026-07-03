from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class AventurierBase(BaseModel):
	nom: str = Field(min_length=1, max_length=100)
	classe: str = Field(min_length=1, max_length=50)
	niveau: int = Field(default=1, ge=1)
	guilde_id: Optional[int] = None


class AventurierCreate(AventurierBase):
	pass


class AventurierUpdate(BaseModel):
	nom: Optional[str] = Field(default=None, min_length=1, max_length=100)
	classe: Optional[str] = Field(default=None, min_length=1, max_length=50)
	niveau: Optional[int] = Field(default=None, ge=1)
	guilde_id: Optional[int] = None


class AventurierOut(AventurierBase):
	id: int
	or_gagne: int
	created_at: datetime

	model_config = {"from_attributes": True}
