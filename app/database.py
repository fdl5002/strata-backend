"""
Configuration de la base de données.

- En local sans configuration : SQLite (fichier strata.db), zéro dépendance externe.
- En production (Render) : lit la variable d'environnement DATABASE_URL, que Render
  injecte automatiquement quand tu relies une base PostgreSQL à ton service web.

Render fournit parfois l'URL au format "postgres://..." (ancien schéma) alors que
SQLAlchemy 2.x + psycopg2 attend "postgresql://..." — on corrige ça automatiquement
ci-dessous pour éviter une erreur de connexion silencieuse.

Prochaine étape possible : ajouter l'extension PostGIS et le type Geometry(Point)
pour des requêtes spatiales natives (ex. "gisements dans un rayon de 20km").
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///./strata.db")

if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
