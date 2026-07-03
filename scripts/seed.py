"""Peuple la base de données avec des données.

Usage :
    python -m scripts.seed
"""

from dal.database import get_db, init_db
from dal.models import Aventurier, Guilde, Monstre, Quete
from dal.models.quete import DifficulteQuete, StatutQuete


def seed():
	init_db(delete=True)

	with get_db() as db:
		guilde_lames = Guilde(nom="Les Lames d'Argent", description="Guilde d'élite spécialisée dans le combat rapproché")
		guilde_arcanes = Guilde(nom="Cercle des Arcanes", description="Guilde de mages et d'érudits")
		guilde_ombres = Guilde(nom="Confrérie des Ombres", description="Guilde de rôdeurs et de voleurs discrets")
		db.add_all([guilde_lames, guilde_arcanes, guilde_ombres])
		db.flush()

		aventuriers = [
			Aventurier(nom="Grommash Poing-de-Fer", classe="Guerrier", niveau=8, guilde=guilde_lames),
			Aventurier(nom="Lyra Coeur-Vaillant", classe="Paladin", niveau=6, guilde=guilde_lames),
			Aventurier(nom="Elandril Vent-Argenté", classe="Mage", niveau=9, guilde=guilde_arcanes),
			Aventurier(nom="Mystra Filaneuve", classe="Enchanteresse", niveau=5, guilde=guilde_arcanes),
			Aventurier(nom="Vex l'Insaisissable", classe="Voleur", niveau=7, guilde=guilde_ombres),
			Aventurier(nom="Nyx Pas-Silencieux", classe="Rôdeur", niveau=4, guilde=guilde_ombres),
			Aventurier(nom="Bramble Sans-Attache", classe="Barde", niveau=3, guilde=None),
		]
		db.add_all(aventuriers)
		db.flush()

		monstres = [
			Monstre(nom="Grondemort", type="Dragon", niveau_danger=9, points_de_vie=500),
			Monstre(nom="Gobelin Ricaneur", type="Gobelin", niveau_danger=2, points_de_vie=20),
			Monstre(nom="Lich Ossenoir", type="Mort-vivant", niveau_danger=8, points_de_vie=350),
			Monstre(nom="Troll des Marais", type="Troll", niveau_danger=5, points_de_vie=150),
		]
		db.add_all(monstres)
		db.flush()

		quetes = [
			Quete(
				titre="La Terreur de la Montagne Fumante",
				description="Vaincre le dragon Grondemort qui terrorise les villages alentour",
				difficulte=DifficulteQuete.LEGENDAIRE,
				recompense_or=5000,
				recompense_reputation=200,
				monstre=monstres[0],
			),
			Quete(
				titre="Nettoyage des Cavernes",
				description="Débarrasser les cavernes voisines d'une bande de gobelins",
				difficulte=DifficulteQuete.FACILE,
				recompense_or=150,
				recompense_reputation=10,
				monstre=monstres[1],
			),
			Quete(
				titre="Le Secret de la Crypte Oubliée",
				description="Explorer la crypte et mettre fin aux agissements du Lich Ossenoir",
				difficulte=DifficulteQuete.DIFFICILE,
				recompense_or=1800,
				recompense_reputation=80,
				monstre=monstres[2],
			),
			Quete(
				titre="Embuscade au Marais Croupissant",
				description="Chasser le troll qui attaque les caravanes marchandes",
				difficulte=DifficulteQuete.MOYENNE,
				recompense_or=600,
				recompense_reputation=30,
				monstre=monstres[3],
			),
			Quete(
				titre="Escorte de la Caravane Royale",
				description="Protéger une caravane de marchandises jusqu'à la capitale",
				difficulte=DifficulteQuete.FACILE,
				recompense_or=200,
				recompense_reputation=15,
			),
		]
		db.add_all(quetes)
		db.flush()

		quetes[1].aventuriers.extend([aventuriers[4], aventuriers[5]])
		quetes[1].statut = StatutQuete.EN_COURS

		quetes[3].aventuriers.append(aventuriers[0])
		quetes[3].statut = StatutQuete.TERMINEE
		aventuriers[0].or_gagne += quetes[3].recompense_or

		print("[OK] Donnees de demo inserees :")
		print(f"  - {len(db.query(Guilde).all())} guildes")
		print(f"  - {len(db.query(Aventurier).all())} aventuriers")
		print(f"  - {len(db.query(Monstre).all())} monstres")
		print(f"  - {len(db.query(Quete).all())} quetes")


if __name__ == "__main__":
	seed()
