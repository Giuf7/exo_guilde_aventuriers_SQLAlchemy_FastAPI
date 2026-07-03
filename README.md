# API Guilde des Aventuriers

API REST (FastAPI + SQLAlchemy) pour gérer les guildes, aventuriers, quêtes et
monstres de la Guilde des Aventuriers.

Hors scope (volontaire) : authentification et autorisation.

## Stack technique

- Python 3 + **FastAPI** (remplace Flask) pour l'API et la validation (Pydantic)
- **SQLAlchemy 2.0** (ORM) pour l'accès aux données
- Base de données : SQL Server (via `pyodbc`), configurable via variable d'environnement — tout autre moteur supporté par SQLAlchemy (SQLite, PostgreSQL...) fonctionne en changeant simplement `CONNECTION_STRING`
- `pytest` + `httpx` (TestClient FastAPI) pour les tests automatisés

## Modèle de données

| Entité       | Relations                                                        |
|--------------|-------------------------------------------------------------------|
| `Guilde`     | 1 guilde → N aventuriers (`Aventurier.guilde_id`)                 |
| `Aventurier` | N aventuriers ↔ N quêtes (table d'association `quete_aventuriers`) |
| `Quete`      | 1 monstre → N quêtes (`Quete.monstre_id`), N quêtes ↔ N aventuriers |
| `Monstre`    | 1 monstre → N quêtes                                              |

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate      # Linux/Mac

pip install -r requirements.txt
```

### Variables d'environnement

Créer un fichier `.env` à la racine (déjà présent dans ce dépôt, à adapter) :

```
CONNECTION_STRING="mssql+pyodbc:///?odbc_connect=DRIVER={ODBC Driver 17 for SQL Server};SERVER=<votre_serveur>;DATABASE=<votre_base>;Trusted_Connection=yes;"
```

Pour utiliser SQLite à la place (zéro installation) :

```
CONNECTION_STRING="sqlite:///./guilde.db"
```

## Lancer le projet

```bash
python -m api.app
# ou : uvicorn api.app:app --reload --port 5000
```

Au démarrage, l'API teste la connexion à la base et crée les tables
manquantes automatiquement (sans supprimer les données existantes).

Documentation interactive générée automatiquement : http://localhost:5000/docs

## Peupler la base avec des données de démo

```bash
python -m scripts.seed
```

⚠️ Ce script **supprime puis recrée** toutes les tables avant d'insérer les
données de démo (3 guildes, 7 aventuriers, 4 monstres, 5 quêtes dont une déjà
en cours et une déjà clôturée).

## Lancer les tests

```bash
pytest
```

Les tests tournent sur une base SQLite en mémoire, totalement isolée de la
base configurée dans `.env` (aucun risque d'écrire dans la base réelle).
15 tests couvrent le CRUD (codes 200/201/400/404) et la logique métier :
assignation d'un aventurier à une quête, clôture d'une quête avec
distribution du butin, calcul de la réputation d'une guilde.

## Endpoints

Toutes les réponses sont en JSON. Codes utilisés : `200` (OK), `201` (créé),
`204` (supprimé), `400` (requête invalide / règle métier violée), `404`
(ressource introuvable), `422` (corps de requête mal formé, géré nativement
par FastAPI/Pydantic).

Base URL utilisée dans les exemples : `http://localhost:5000`

### Guildes

```bash
# Créer une guilde
curl -X POST http://localhost:5000/guildes \
  -H "Content-Type: application/json" \
  -d '{"nom": "Les Lames d''Argent", "description": "Guilde de combat"}'

# Lister les guildes
curl http://localhost:5000/guildes

# Détail d'une guilde (avec la liste de ses aventuriers)
curl http://localhost:5000/guildes/1

# Modifier une guilde
curl -X PUT http://localhost:5000/guildes/1 \
  -H "Content-Type: application/json" \
  -d '{"description": "Nouvelle description"}'

# Supprimer une guilde (cascade sur ses aventuriers)
curl -X DELETE http://localhost:5000/guildes/1

# Endpoint métier : réputation totale de la guilde
# (somme des recompense_reputation des quêtes terminées par ses membres,
#  chaque quête n'est comptée qu'une seule fois)
curl http://localhost:5000/guildes/1/reputation
```

### Aventuriers

```bash
# Créer un aventurier (guilde_id optionnel)
curl -X POST http://localhost:5000/aventuriers \
  -H "Content-Type: application/json" \
  -d '{"nom": "Grommash", "classe": "Guerrier", "niveau": 5, "guilde_id": 1}'

# Lister les aventuriers
curl http://localhost:5000/aventuriers

# Détail d'un aventurier
curl http://localhost:5000/aventuriers/1

# Modifier un aventurier
curl -X PUT http://localhost:5000/aventuriers/1 \
  -H "Content-Type: application/json" \
  -d '{"niveau": 6}'

# Supprimer un aventurier
curl -X DELETE http://localhost:5000/aventuriers/1
```

### Monstres

```bash
# Créer un monstre
curl -X POST http://localhost:5000/monstres \
  -H "Content-Type: application/json" \
  -d '{"nom": "Grondemort", "type": "Dragon", "niveau_danger": 9, "points_de_vie": 500}'

# Lister les monstres
curl http://localhost:5000/monstres

# Détail d'un monstre
curl http://localhost:5000/monstres/1

# Modifier un monstre
curl -X PUT http://localhost:5000/monstres/1 \
  -H "Content-Type: application/json" \
  -d '{"points_de_vie": 450}'

# Supprimer un monstre
curl -X DELETE http://localhost:5000/monstres/1
```

### Quêtes

```bash
# Créer une quête (monstre_id optionnel)
curl -X POST http://localhost:5000/quetes \
  -H "Content-Type: application/json" \
  -d '{"titre": "Chasse au dragon", "difficulte": "legendaire", "recompense_or": 5000, "recompense_reputation": 200, "monstre_id": 1}'

# Lister les quêtes
curl http://localhost:5000/quetes

# Détail d'une quête (avec aventuriers assignés + monstre lié)
curl http://localhost:5000/quetes/1

# Modifier une quête
curl -X PUT http://localhost:5000/quetes/1 \
  -H "Content-Type: application/json" \
  -d '{"recompense_or": 6000}'

# Supprimer une quête
curl -X DELETE http://localhost:5000/quetes/1

# Endpoint métier : assigner un aventurier à une quête (relation N-N)
# passe automatiquement la quête au statut "en_cours" si elle était "ouverte"
curl -X POST http://localhost:5000/quetes/1/assigner/1

# Retirer un aventurier d'une quête
curl -X DELETE http://localhost:5000/quetes/1/assigner/1

# Endpoint métier : clôturer une quête et distribuer le butin
# (l'or est réparti à parts égales entre les aventuriers assignés ;
#  échoue avec 400 si la quête est déjà terminée ou si personne n'est assigné)
curl -X POST http://localhost:5000/quetes/1/cloturer
```

## Structure du projet

```
api/
  app.py               point d'entrée FastAPI (lifespan, inclusion des routes)
  routes/              un routeur (APIRouter) par ressource, endpoints "fins"
                        qui delegue toute la logique aux controllers
  controllers/         logique metier et acces aux donnees pour chaque ressource
                        (validation, requetes SQLAlchemy, regles metier)
  schemas/             schémas Pydantic (validation des requêtes/réponses)
dal/
  database.py          engine SQLAlchemy, sessions, dependance FastAPI
  models/               modèles ORM (Guilde, Aventurier, Quete, Monstre, association N-N)
scripts/
  seed.py               script de peuplement de la base
tests/
  conftest.py           fixtures pytest (base SQLite isolée)
  test_crud.py           tests CRUD + codes d'erreur
  test_business.py       tests de la logique métier
```
