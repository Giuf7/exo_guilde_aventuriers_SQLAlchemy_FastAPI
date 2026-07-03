from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from dal.database import get_db_session
from api.controllers import aventurier_controller
from api.schemas.aventurier import AventurierCreate, AventurierOut, AventurierUpdate

router = APIRouter(prefix="/aventuriers", tags=["Aventuriers"])


@router.post("", response_model=AventurierOut, status_code=status.HTTP_201_CREATED)
def creer_aventurier(payload: AventurierCreate, db: Session = Depends(get_db_session)):
	return aventurier_controller.creer_aventurier(db, payload)


@router.get("", response_model=list[AventurierOut])
def lister_aventuriers(db: Session = Depends(get_db_session)):
	return aventurier_controller.lister_aventuriers(db)


@router.get("/{aventurier_id}", response_model=AventurierOut)
def obtenir_aventurier(aventurier_id: int, db: Session = Depends(get_db_session)):
	return aventurier_controller.obtenir_aventurier(db, aventurier_id)


@router.put("/{aventurier_id}", response_model=AventurierOut)
def modifier_aventurier(aventurier_id: int, payload: AventurierUpdate, db: Session = Depends(get_db_session)):
	return aventurier_controller.modifier_aventurier(db, aventurier_id, payload)


@router.delete("/{aventurier_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_aventurier(aventurier_id: int, db: Session = Depends(get_db_session)):
	aventurier_controller.supprimer_aventurier(db, aventurier_id)
	return None
