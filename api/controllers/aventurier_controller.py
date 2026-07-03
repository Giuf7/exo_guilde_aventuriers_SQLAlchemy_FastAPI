from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from dal.models.aventurier import Aventurier
from dal.models.guilde import Guilde
from api.schemas.aventurier import AventurierCreate, AventurierUpdate


def get_aventurier_ou_404(db: Session, aventurier_id: int) -> Aventurier:
	aventurier = db.get(Aventurier, aventurier_id)
	if aventurier is None:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Aventurier introuvable")
	return aventurier


def valider_guilde_id(db: Session, guilde_id: int | None) -> None:
	if guilde_id is not None and db.get(Guilde, guilde_id) is None:
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Guilde inexistante")


def creer_aventurier(db: Session, payload: AventurierCreate) -> Aventurier:
	valider_guilde_id(db, payload.guilde_id)
	aventurier = Aventurier(**payload.model_dump())
	db.add(aventurier)
	db.flush()
	db.refresh(aventurier)
	return aventurier


def lister_aventuriers(db: Session) -> list[Aventurier]:
	return db.query(Aventurier).order_by(Aventurier.id).all()


def obtenir_aventurier(db: Session, aventurier_id: int) -> Aventurier:
	return get_aventurier_ou_404(db, aventurier_id)


def modifier_aventurier(db: Session, aventurier_id: int, payload: AventurierUpdate) -> Aventurier:
	aventurier = get_aventurier_ou_404(db, aventurier_id)
	donnees = payload.model_dump(exclude_unset=True)
	if "guilde_id" in donnees:
		valider_guilde_id(db, donnees["guilde_id"])
	for champ, valeur in donnees.items():
		setattr(aventurier, champ, valeur)
	db.flush()
	db.refresh(aventurier)
	return aventurier


def supprimer_aventurier(db: Session, aventurier_id: int) -> None:
	aventurier = get_aventurier_ou_404(db, aventurier_id)
	db.delete(aventurier)
