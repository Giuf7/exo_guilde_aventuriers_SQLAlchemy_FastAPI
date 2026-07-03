from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class MonstreBase(BaseModel):
	nom: str = Field(min_length=1, max_length=100)
	type: str = Field(min_length=1, max_length=50)
	niveau_danger: int = Field(default=1, ge=1)
	points_de_vie: int = Field(default=10, ge=1)


class MonstreCreate(MonstreBase):
	pass


class MonstreUpdate(BaseModel):
	nom: Optional[str] = Field(default=None, min_length=1, max_length=100)
	type: Optional[str] = Field(default=None, min_length=1, max_length=50)
	niveau_danger: Optional[int] = Field(default=None, ge=1)
	points_de_vie: Optional[int] = Field(default=None, ge=1)


class MonstreOut(MonstreBase):
	id: int
	created_at: datetime

	model_config = {"from_attributes": True}
