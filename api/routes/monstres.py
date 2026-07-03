from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from dal.database import get_db_session
from api.controllers import monstre_controller
from api.schemas.monstre import MonstreCreate, MonstreOut, MonstreUpdate

router = APIRouter(prefix="/monstres", tags=["Monstres"])


@router.post("", response_model=MonstreOut, status_code=status.HTTP_201_CREATED)
def creer_monstre(payload: MonstreCreate, db: Session = Depends(get_db_session)):
	return monstre_controller.creer_monstre(db, payload)


@router.get("", response_model=list[MonstreOut])
def lister_monstres(db: Session = Depends(get_db_session)):
	return monstre_controller.lister_monstres(db)


@router.get("/{monstre_id}", response_model=MonstreOut)
def obtenir_monstre(monstre_id: int, db: Session = Depends(get_db_session)):
	return monstre_controller.obtenir_monstre(db, monstre_id)


@router.put("/{monstre_id}", response_model=MonstreOut)
def modifier_monstre(monstre_id: int, payload: MonstreUpdate, db: Session = Depends(get_db_session)):
	return monstre_controller.modifier_monstre(db, monstre_id, payload)


@router.delete("/{monstre_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_monstre(monstre_id: int, db: Session = Depends(get_db_session)):
	monstre_controller.supprimer_monstre(db, monstre_id)
	return None
