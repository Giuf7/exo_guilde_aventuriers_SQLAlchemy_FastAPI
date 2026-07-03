from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from dal.models.aventurier import Aventurier
from dal.models.guilde import Guilde
from dal.models.quete import Quete, StatutQuete
from api.schemas.guilde import GuildeCreate, GuildeUpdate, ReputationOut


def get_guilde_ou_404(db: Session, guilde_id: int) -> Guilde:
	guilde = db.get(Guilde, guilde_id)
	if guilde is None:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Guilde introuvable")
	return guilde


def creer_guilde(db: Session, payload: GuildeCreate) -> Guilde:
	if db.query(Guilde).filter(Guilde.nom == payload.nom).first():
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Une guilde avec ce nom existe deja")
	guilde = Guilde(**payload.model_dump())
	db.add(guilde)
	db.flush()
	db.refresh(guilde)
	return guilde


def lister_guildes(db: Session) -> list[Guilde]:
	return db.query(Guilde).order_by(Guilde.id).all()


def obtenir_guilde(db: Session, guilde_id: int) -> Guilde:
	return get_guilde_ou_404(db, guilde_id)


def modifier_guilde(db: Session, guilde_id: int, payload: GuildeUpdate) -> Guilde:
	guilde = get_guilde_ou_404(db, guilde_id)
	for champ, valeur in payload.model_dump(exclude_unset=True).items():
		setattr(guilde, champ, valeur)
	db.flush()
	db.refresh(guilde)
	return guilde


def supprimer_guilde(db: Session, guilde_id: int) -> None:
	guilde = get_guilde_ou_404(db, guilde_id)
	db.delete(guilde)


def calculer_reputation(db: Session, guilde_id: int) -> ReputationOut:
	"""Reputation totale d'une guilde = somme des recompense_reputation des
	quetes terminees par ses aventuriers, chaque quete comptant une seule fois."""
	guilde = get_guilde_ou_404(db, guilde_id)

	quetes_terminees = (
		db.query(Quete)
		.join(Quete.aventuriers)
		.filter(Aventurier.guilde_id == guilde_id, Quete.statut == StatutQuete.TERMINEE)
		.distinct()
		.all()
	)
	reputation_totale = sum(q.recompense_reputation for q in quetes_terminees)

	return ReputationOut(
		guilde_id=guilde.id,
		guilde_nom=guilde.nom,
		nombre_aventuriers=len(guilde.aventuriers),
		quetes_terminees=len(quetes_terminees),
		reputation_totale=reputation_totale,
	)
