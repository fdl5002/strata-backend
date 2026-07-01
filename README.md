# STRATA API — backend

Backend FastAPI pour l'application d'identification et de cadastre minier de l'Adamaoua (Cameroun).

## Démarrage rapide

```bash
pip install -r requirements.txt
python -m app.seed_data          # peuple la base avec les 12 minéraux de référence
uvicorn app.main:app --reload    # démarre le serveur sur http://localhost:8000
```

Documentation interactive (Swagger) générée automatiquement : **http://localhost:8000/docs**
Tu peux tester chaque endpoint directement depuis cette page, sans écrire de code.

## Endpoints disponibles

| Méthode | Route | Description |
|---|---|---|
| GET | `/api/minerals` | Liste des minéraux, filtrable par `search`, `category`, `department` |
| GET | `/api/minerals/{id}` | Détail d'un minéral (propriétés, localités) |
| POST | `/api/minerals` | Créer un nouveau minéral |
| PUT | `/api/minerals/{id}` | Modifier un minéral existant |
| DELETE | `/api/minerals/{id}` | Supprimer un minéral |
| POST | `/api/minerals/{id}/localities` | Ajouter une localité à un minéral existant |
| GET | `/api/ranking` | Minéraux triés par valeur économique indicative |
| GET | `/api/departments` | Récapitulatif des minéraux par département |
| GET | `/api/localities/geojson` | Toutes les localités en GeoJSON (prêt pour Leaflet/Mapbox) |
| GET | `/api/identify` | Identification guidée par couleur / éclat / dureté / densité |

### Exemple — identification guidée
```
GET /api/identify?durete=9&couleur=Bleu
```
Renvoie les minéraux les plus compatibles avec un score de correspondance en %.

## Structure du projet

```
strata-backend/
├── app/
│   ├── database.py     # connexion SQLAlchemy (SQLite en dev)
│   ├── models.py       # tables : Mineral, Locality
│   ├── schemas.py       # schémas Pydantic (validation entrées/sorties API)
│   ├── seed_data.py     # jeu de données initial de l'Adamaoua
│   └── main.py           # routes FastAPI
├── requirements.txt
└── strata.db            # base SQLite générée après le seed (à ne pas committer)
```

## Fiabilité des coordonnées GPS

Chaque localité a un champ `precision_km` et `source_note`.
- Les gisements industriels documentés (ex. Minim-Martap) ont des coordonnées relativement fiables, avec une note indiquant la source.
- Les sites artisanaux (ex. Dobaté, Paro) n'ont pas de coordonnées publiques vérifiées : le seed utilise par défaut la position du chef-lieu de département avec un rayon d'incertitude large (40 km). **Ces valeurs sont des placeholders à remplacer par de vrais relevés de terrain (GPS portable, ou coordonnées du cadastre minier officiel MINMIDT si accessible).**

## Passage en production — ce qu'il faut changer

1. **Base de données** : remplacer SQLite par PostgreSQL + extension **PostGIS**.
   - Dans `database.py`, changer `SQLALCHEMY_DATABASE_URL` vers `postgresql://user:pass@host:5432/strata`.
   - Remplacer les colonnes `latitude`/`longitude` par un type `Geometry(Point, 4326)` (via `geoalchemy2`) pour profiter des requêtes spatiales natives (ex. "quels gisements dans un rayon de 20 km ?").

2. **Authentification** : les routes `POST`/`PUT`/`DELETE` n'ont aucune protection actuellement. Ajouter une dépendance FastAPI (`Depends`) vérifiant un token (JWT ou clé API) avant toute écriture.

3. **Cours de marché en temps réel** : ajouter une table `MarketPrice` alimentée par une tâche planifiée (cron / Celery) qui interroge une API de cours de matières premières (or, étain) et met à jour `valeur_label` automatiquement pour les substances cotées.

4. **Identification par image** : ajouter un endpoint `POST /api/identify-image` qui accepte un fichier image, l'envoie à un modèle de vision (API Claude/GPT-4V pour un MVP, ou un modèle CNN entraîné en interne), et fusionne le résultat avec la clé d'identification manuelle existante.

5. **Déploiement** : conteneuriser avec Docker (`Dockerfile` + `docker-compose.yml` avec un service Postgres), puis déployer sur un service comme Render, Railway ou un VPS.

## Connexion avec le prototype frontend (STRATA)

Le prototype HTML précédent peut être branché sur cette API en remplaçant le tableau `MINERALS` codé en dur par un `fetch('http://localhost:8000/api/minerals')` au chargement de la page. Dis-le-moi si tu veux que je fasse cette connexion.
