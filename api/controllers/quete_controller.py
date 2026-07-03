from datetime import datetime

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from dal.models.aventurier import Aventurier
from dal.models.monstre import Monstre
from dal.models.quete import Quete, StatutQuete
from api.schemas.quete import ClotureQueteOut, GainAventurier, QueteCreate, QueteUpdate


def get_quete_ou_404(db: Session, quete_id: int) -> Quete:
	quete = db.get(Quete, quete_id)
	if quete is None:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quete introuvable")
	return quete


def valider_monstre_id(db: Session, monstre_id: int | None) -> None:
	if monstre_id is not None and db.get(Monstre, monstre_id) is None:
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Monstre inexistant")


def creer_quete(db: Session, payload: QueteCreate) -> Quete:
	valider_monstre_id(db, payload.monstre_id)
	quete = Quete(**payload.model_dump())
	db.add(quete)
	db.flush()
	db.refresh(quete)
	return quete


def lister_quetes(db: Session) -> list[Quete]:
	return db.query(Quete).order_by(Quete.id).all()


def obtenir_quete(db: Session, quete_id: int) -> Quete:
	return get_quete_ou_404(db, quete_id)


def modifier_quete(db: Session, quete_id: int, payload: QueteUpdate) -> Quete:
	quete = get_quete_ou_404(db, quete_id)
	donnees = payload.model_dump(exclude_unset=True)
	if "monstre_id" in donnees:
		valider_monstre_id(db, donnees["monstre_id"])
	for champ, valeur in donnees.items():
		setattr(quete, champ, valeur)
	db.flush()
	db.refresh(quete)
	return quete


def supprimer_quete(db: Session, quete_id: int) -> None:
	quete = get_quete_ou_404(db, quete_id)
	db.delete(quete)


def assigner_aventurier(db: Session, quete_id: int, aventurier_id: int) -> Quete:
	"""Assigne un aventurier a une quete (relation N-N)."""
	quete = get_quete_ou_404(db, quete_id)
	aventurier = db.get(Aventurier, aventurier_id)
	if aventurier is None:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Aventurier introuvable")

	if quete.statut == StatutQuete.TERMINEE:
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cette quete est deja terminee")
	if aventurier in quete.aventuriers:
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Aventurier deja assigne a cette quete")

	quete.aventuriers.append(aventurier)
	if quete.statut == StatutQuete.OUVERTE:
		quete.statut = StatutQuete.EN_COURS
	db.flush()
	db.refresh(quete)
	return quete


def retirer_aventurier(db: Session, quete_id: int, aventurier_id: int) -> Quete:
	quete = get_quete_ou_404(db, quete_id)
	aventurier = db.get(Aventurier, aventurier_id)
	if aventurier is None or aventurier not in quete.aventuriers:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Assignation introuvable")

	quete.aventuriers.remove(aventurier)
	db.flush()
	db.refresh(quete)
	return quete


def cloturer_quete(db: Session, quete_id: int) -> ClotureQueteOut:
	"""Cloture une quete et distribue le butin (or) a parts egales entre
	tous les aventuriers assignes."""
	quete = get_quete_ou_404(db, quete_id)

	if quete.statut == StatutQuete.TERMINEE:
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cette quete est deja terminee")
	if not quete.aventuriers:
		raise HTTPException(
			status_code=status.HTTP_400_BAD_REQUEST,
			detail="Impossible de cloturer une quete sans aventurier assigne",
		)

	part = quete.recompense_or // len(quete.aventuriers)
	gains = []
	for aventurier in quete.aventuriers:
		aventurier.or_gagne += part
		gains.append(GainAventurier(aventurier_id=aventurier.id, nom=aventurier.nom, or_recu=part))

	quete.statut = StatutQuete.TERMINEE
	quete.cloturee_le = datetime.utcnow()
	db.flush()
	db.refresh(quete)

	return ClotureQueteOut(
		quete=quete,
		gains_par_aventurier=gains,
		reputation_distribuee_aux_guildes=quete.recompense_reputation,
	)
