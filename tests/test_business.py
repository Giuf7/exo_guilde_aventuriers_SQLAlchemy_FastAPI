def _creer_aventurier(client, nom, guilde_id=None, niveau=1):
	return client.post(
		"/aventuriers",
		json={"nom": nom, "classe": "Guerrier", "niveau": niveau, "guilde_id": guilde_id},
	).json()


def _creer_quete(client, titre, recompense_or=0, recompense_reputation=0):
	return client.post(
		"/quetes",
		json={"titre": titre, "recompense_or": recompense_or, "recompense_reputation": recompense_reputation},
	).json()


def test_assigner_aventurier_passe_la_quete_en_cours(client):
	aventurier = _creer_aventurier(client, "Vex")
	quete = _creer_quete(client, "Nettoyage des caves")
	assert quete["statut"] == "ouverte"

	reponse = client.post(f"/quetes/{quete['id']}/assigner/{aventurier['id']}")
	assert reponse.status_code == 200
	corps = reponse.json()
	assert corps["statut"] == "en_cours"
	assert [a["id"] for a in corps["aventuriers"]] == [aventurier["id"]]


def test_assigner_deux_fois_le_meme_aventurier_renvoie_400(client):
	aventurier = _creer_aventurier(client, "Vex")
	quete = _creer_quete(client, "Nettoyage des caves")

	client.post(f"/quetes/{quete['id']}/assigner/{aventurier['id']}")
	reponse = client.post(f"/quetes/{quete['id']}/assigner/{aventurier['id']}")
	assert reponse.status_code == 400


def test_assigner_aventurier_inexistant_renvoie_404(client):
	quete = _creer_quete(client, "Nettoyage des caves")

	reponse = client.post(f"/quetes/{quete['id']}/assigner/999")
	assert reponse.status_code == 404


def test_cloturer_quete_distribue_le_butin_a_parts_egales(client):
	a1 = _creer_aventurier(client, "Grommash")
	a2 = _creer_aventurier(client, "Lyra")
	quete = _creer_quete(client, "Chasse au troll", recompense_or=1000, recompense_reputation=50)

	client.post(f"/quetes/{quete['id']}/assigner/{a1['id']}")
	client.post(f"/quetes/{quete['id']}/assigner/{a2['id']}")

	reponse = client.post(f"/quetes/{quete['id']}/cloturer")
	assert reponse.status_code == 200
	corps = reponse.json()
	assert corps["quete"]["statut"] == "terminee"
	assert corps["quete"]["cloturee_le"] is not None
	assert sorted(g["or_recu"] for g in corps["gains_par_aventurier"]) == [500, 500]

	assert client.get(f"/aventuriers/{a1['id']}").json()["or_gagne"] == 500
	assert client.get(f"/aventuriers/{a2['id']}").json()["or_gagne"] == 500


def test_cloturer_quete_deja_terminee_renvoie_400(client):
	aventurier = _creer_aventurier(client, "Grommash")
	quete = _creer_quete(client, "Chasse au troll", recompense_or=100)
	client.post(f"/quetes/{quete['id']}/assigner/{aventurier['id']}")

	client.post(f"/quetes/{quete['id']}/cloturer")
	reponse = client.post(f"/quetes/{quete['id']}/cloturer")
	assert reponse.status_code == 400


def test_cloturer_quete_sans_aventurier_renvoie_400(client):
	quete = _creer_quete(client, "Quete solitaire", recompense_or=100)
	reponse = client.post(f"/quetes/{quete['id']}/cloturer")
	assert reponse.status_code == 400


def test_reputation_guilde_compte_chaque_quete_une_seule_fois(client):
	guilde = client.post("/guildes", json={"nom": "Les Lames d'Argent"}).json()
	a1 = _creer_aventurier(client, "Grommash", guilde_id=guilde["id"])
	a2 = _creer_aventurier(client, "Lyra", guilde_id=guilde["id"])
	quete = _creer_quete(client, "Chasse au dragon", recompense_or=1000, recompense_reputation=80)

	# les deux aventuriers de la MEME guilde participent a la MEME quete
	# la reputation ne doit etre comptee qu'une seule fois pour la guilde.
	client.post(f"/quetes/{quete['id']}/assigner/{a1['id']}")
	client.post(f"/quetes/{quete['id']}/assigner/{a2['id']}")
	client.post(f"/quetes/{quete['id']}/cloturer")

	reponse = client.get(f"/guildes/{guilde['id']}/reputation")
	assert reponse.status_code == 200
	corps = reponse.json()
	assert corps["quetes_terminees"] == 1
	assert corps["reputation_totale"] == 80


def test_reputation_guilde_sans_quete_terminee_est_nulle(client):
	guilde = client.post("/guildes", json={"nom": "Nouvelle Guilde"}).json()
	reponse = client.get(f"/guildes/{guilde['id']}/reputation")
	assert reponse.status_code == 200
	assert reponse.json()["reputation_totale"] == 0
