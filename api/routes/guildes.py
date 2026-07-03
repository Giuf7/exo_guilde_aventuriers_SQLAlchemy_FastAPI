from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from dal.database import get_db_session
from api.controllers import guilde_controller
from api.schemas.guilde import GuildeCreate, GuildeDetail, GuildeOut, GuildeUpdate, ReputationOut

router = APIRouter(prefix="/guildes", tags=["Guildes"])


@router.post("", response_model=GuildeOut, status_code=status.HTTP_201_CREATED)
def creer_guilde(payload: GuildeCreate, db: Session = Depends(get_db_session)):
	return guilde_controller.creer_guilde(db, payload)


@router.get("", response_model=list[GuildeOut])
def lister_guildes(db: Session = Depends(get_db_session)):
	return guilde_controller.lister_guildes(db)


@router.get("/{guilde_id}", response_model=GuildeDetail)
def obtenir_guilde(guilde_id: int, db: Session = Depends(get_db_session)):
	return guilde_controller.obtenir_guilde(db, guilde_id)


@router.put("/{guilde_id}", response_model=GuildeOut)
def modifier_guilde(guilde_id: int, payload: GuildeUpdate, db: Session = Depends(get_db_session)):
	return guilde_controller.modifier_guilde(db, guilde_id, payload)


@router.delete("/{guilde_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_guilde(guilde_id: int, db: Session = Depends(get_db_session)):
	guilde_controller.supprimer_guilde(db, guilde_id)
	return None


@router.get("/{guilde_id}/reputation", response_model=ReputationOut)
def reputation_guilde(guilde_id: int, db: Session = Depends(get_db_session)):
	"""Endpoint metier : calcule la reputation totale d'une guilde."""
	return guilde_controller.calculer_reputation(db, guilde_id)
