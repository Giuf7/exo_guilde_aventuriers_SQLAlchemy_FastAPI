def test_creer_et_lister_guilde(client):
	reponse = client.post("/guildes", json={"nom": "Les Lames d'Argent", "description": "Guilde de test"})
	assert reponse.status_code == 201
	corps = reponse.json()
	assert corps["nom"] == "Les Lames d'Argent"
	assert "id" in corps

	reponse = client.get("/guildes")
	assert reponse.status_code == 200
	assert len(reponse.json()) == 1


def test_creer_guilde_nom_duplique_renvoie_400(client):
	client.post("/guildes", json={"nom": "Les Lames d'Argent"})
	reponse = client.post("/guildes", json={"nom": "Les Lames d'Argent"})
	assert reponse.status_code == 400


def test_obtenir_guilde_inexistante_renvoie_404(client):
	reponse = client.get("/guildes/999")
	assert reponse.status_code == 404


def test_creer_aventurier_avec_guilde_inexistante_renvoie_400(client):
	reponse = client.post(
		"/aventuriers",
		json={"nom": "Grommash", "classe": "Guerrier", "niveau": 5, "guilde_id": 999},
	)
	assert reponse.status_code == 400


def test_cycle_complet_aventurier(client):
	guilde = client.post("/guildes", json={"nom": "Cercle des Arcanes"}).json()

	reponse = client.post(
		"/aventuriers",
		json={"nom": "Elandril", "classe": "Mage", "niveau": 9, "guilde_id": guilde["id"]},
	)
	assert reponse.status_code == 201
	aventurier = reponse.json()

	reponse = client.put(f"/aventuriers/{aventurier['id']}", json={"niveau": 10})
	assert reponse.status_code == 200
	assert reponse.json()["niveau"] == 10

	reponse = client.delete(f"/aventuriers/{aventurier['id']}")
	assert reponse.status_code == 204

	reponse = client.get(f"/aventuriers/{aventurier['id']}")
	assert reponse.status_code == 404


def test_creer_et_supprimer_monstre(client):
	reponse = client.post("/monstres", json={"nom": "Gobelin", "type": "Gobelin", "niveau_danger": 2, "points_de_vie": 20})
	assert reponse.status_code == 201
	monstre = reponse.json()

	reponse = client.delete(f"/monstres/{monstre['id']}")
	assert reponse.status_code == 204


def test_creer_quete_avec_monstre_inexistant_renvoie_400(client):
	reponse = client.post("/quetes", json={"titre": "Chasse au dragon", "monstre_id": 999})
	assert reponse.status_code == 400
