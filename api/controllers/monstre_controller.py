from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from dal.models.monstre import Monstre
from api.schemas.monstre import MonstreCreate, MonstreUpdate


def get_monstre_ou_404(db: Session, monstre_id: int) -> Monstre:
	monstre = db.get(Monstre, monstre_id)
	if monstre is None:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Monstre introuvable")
	return monstre


def creer_monstre(db: Session, payload: MonstreCreate) -> Monstre:
	monstre = Monstre(**payload.model_dump())
	db.add(monstre)
	db.flush()
	db.refresh(monstre)
	return monstre


def lister_monstres(db: Session) -> list[Monstre]:
	return db.query(Monstre).order_by(Monstre.id).all()


def obtenir_monstre(db: Session, monstre_id: int) -> Monstre:
	return get_monstre_ou_404(db, monstre_id)


def modifier_monstre(db: Session, monstre_id: int, payload: MonstreUpdate) -> Monstre:
	monstre = get_monstre_ou_404(db, monstre_id)
	for champ, valeur in payload.model_dump(exclude_unset=True).items():
		setattr(monstre, champ, valeur)
	db.flush()
	db.refresh(monstre)
	return monstre


def supprimer_monstre(db: Session, monstre_id: int) -> None:
	monstre = get_monstre_ou_404(db, monstre_id)
	db.delete(monstre)
