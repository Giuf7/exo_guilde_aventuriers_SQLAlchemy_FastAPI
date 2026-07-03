from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from dal.database import get_db_session
from api.controllers import quete_controller
from api.schemas.quete import ClotureQueteOut, QueteCreate, QueteDetail, QueteOut, QueteUpdate

router = APIRouter(prefix="/quetes", tags=["Quetes"])


@router.post("", response_model=QueteOut, status_code=status.HTTP_201_CREATED)
def creer_quete(payload: QueteCreate, db: Session = Depends(get_db_session)):
	return quete_controller.creer_quete(db, payload)


@router.get("", response_model=list[QueteOut])
def lister_quetes(db: Session = Depends(get_db_session)):
	return quete_controller.lister_quetes(db)


@router.get("/{quete_id}", response_model=QueteDetail)
def obtenir_quete(quete_id: int, db: Session = Depends(get_db_session)):
	return quete_controller.obtenir_quete(db, quete_id)


@router.put("/{quete_id}", response_model=QueteOut)
def modifier_quete(quete_id: int, payload: QueteUpdate, db: Session = Depends(get_db_session)):
	return quete_controller.modifier_quete(db, quete_id, payload)


@router.delete("/{quete_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_quete(quete_id: int, db: Session = Depends(get_db_session)):
	quete_controller.supprimer_quete(db, quete_id)
	return None


@router.post("/{quete_id}/assigner/{aventurier_id}", response_model=QueteDetail)
def assigner_aventurier(quete_id: int, aventurier_id: int, db: Session = Depends(get_db_session)):
	"""Endpoint metier : assigne un aventurier a une quete (relation N-N)."""
	return quete_controller.assigner_aventurier(db, quete_id, aventurier_id)


@router.delete("/{quete_id}/assigner/{aventurier_id}", response_model=QueteDetail)
def retirer_aventurier(quete_id: int, aventurier_id: int, db: Session = Depends(get_db_session)):
	return quete_controller.retirer_aventurier(db, quete_id, aventurier_id)


@router.post("/{quete_id}/cloturer", response_model=ClotureQueteOut)
def cloturer_quete(quete_id: int, db: Session = Depends(get_db_session)):
	"""Endpoint metier : cloture une quete et distribue le butin."""
	return quete_controller.cloturer_quete(db, quete_id)
