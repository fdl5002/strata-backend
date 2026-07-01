"""
STRATA API — backend du cadastre minier / outil d'identification pour l'Adamaoua.

Lancer en local :
    pip install -r requirements.txt
    python -m app.seed_data      # une seule fois, pour peupler la base
    uvicorn app.main:app --reload

Documentation interactive générée automatiquement : http://localhost:8000/docs
"""
from typing import Optional, List
from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import or_

from . import models, schemas
from .database import engine, get_db, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="STRATA API",
    description="Identification, localisation et valorisation de roches et minéraux — région de l'Adamaoua, Cameroun.",
    version="0.1.0",
)


@app.on_event("startup")
def auto_seed_if_empty():
    """
    Peuple automatiquement la base au premier démarrage si elle est vide.
    Pratique sur Render : pas besoin d'ouvrir un shell distant pour lancer
    le seed manuellement après le tout premier déploiement.
    """
    from .seed_data import seed
    seed()


# En développement on autorise tout ; en production, restreindre aux domaines
# réels de l'app web / mobile.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"service": "STRATA API", "status": "ok", "docs": "/docs"}


# ---------------------------------------------------------------------------
# MINERAUX
# ---------------------------------------------------------------------------

@app.get("/api/minerals", response_model=List[schemas.MineralOut])
def list_minerals(
    search: Optional[str] = Query(None, description="Recherche par nom"),
    category: Optional[str] = Query(None, description="gemme | metal | minerai | roche | indice"),
    department: Optional[str] = Query(None, description="Filtrer par département"),
    db: Session = Depends(get_db),
):
    query = db.query(models.Mineral)

    if search:
        query = query.filter(models.Mineral.name.ilike(f"%{search}%"))
    if category and category != "all":
        query = query.filter(models.Mineral.category == category)
    if department:
        query = query.join(models.Locality).filter(models.Locality.department == department)

    return query.all()


@app.get("/api/minerals/{mineral_id}", response_model=schemas.MineralOut)
def get_mineral(mineral_id: int, db: Session = Depends(get_db)):
    mineral = db.query(models.Mineral).filter(models.Mineral.id == mineral_id).first()
    if not mineral:
        raise HTTPException(status_code=404, detail="Minéral introuvable")
    return mineral


@app.post("/api/minerals", response_model=schemas.MineralOut, status_code=201)
def create_mineral(payload: schemas.MineralCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Mineral).filter(models.Mineral.code == payload.code).first()
    if existing:
        raise HTTPException(status_code=409, detail=f"Le code {payload.code} existe déjà")

    data = payload.model_dump()
    localities_data = data.pop("localities")
    mineral = models.Mineral(**data)
    db.add(mineral)
    db.flush()

    for loc in localities_data:
        db.add(models.Locality(mineral_id=mineral.id, **loc))

    db.commit()
    db.refresh(mineral)
    return mineral


@app.put("/api/minerals/{mineral_id}", response_model=schemas.MineralOut)
def update_mineral(mineral_id: int, payload: schemas.MineralUpdate, db: Session = Depends(get_db)):
    mineral = db.query(models.Mineral).filter(models.Mineral.id == mineral_id).first()
    if not mineral:
        raise HTTPException(status_code=404, detail="Minéral introuvable")

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(mineral, field, value)

    db.commit()
    db.refresh(mineral)
    return mineral


@app.delete("/api/minerals/{mineral_id}", status_code=204)
def delete_mineral(mineral_id: int, db: Session = Depends(get_db)):
    mineral = db.query(models.Mineral).filter(models.Mineral.id == mineral_id).first()
    if not mineral:
        raise HTTPException(status_code=404, detail="Minéral introuvable")
    db.delete(mineral)
    db.commit()
    return None


@app.post("/api/minerals/{mineral_id}/localities", response_model=schemas.LocalityOut, status_code=201)
def add_locality(mineral_id: int, payload: schemas.LocalityCreate, db: Session = Depends(get_db)):
    mineral = db.query(models.Mineral).filter(models.Mineral.id == mineral_id).first()
    if not mineral:
        raise HTTPException(status_code=404, detail="Minéral introuvable")
    locality = models.Locality(mineral_id=mineral_id, **payload.model_dump())
    db.add(locality)
    db.commit()
    db.refresh(locality)
    return locality


# ---------------------------------------------------------------------------
# CLASSEMENT
# ---------------------------------------------------------------------------

@app.get("/api/ranking", response_model=List[schemas.MineralOut])
def ranking(db: Session = Depends(get_db)):
    return db.query(models.Mineral).order_by(models.Mineral.valeur_rank.desc()).all()


# ---------------------------------------------------------------------------
# DEPARTEMENTS / CARTE
# ---------------------------------------------------------------------------

@app.get("/api/departments", response_model=List[schemas.DepartmentSummary])
def departments(db: Session = Depends(get_db)):
    localities = db.query(models.Locality).all()
    grouped = {}
    for loc in localities:
        grouped.setdefault(loc.department, set()).add(loc.mineral.name)
    return [{"department": d, "minerals": sorted(list(m))} for d, m in grouped.items()]


@app.get("/api/localities/geojson")
def localities_geojson(db: Session = Depends(get_db)):
    """
    Renvoie toutes les localités au format GeoJSON, directement exploitable
    par une carte Leaflet/Mapbox côté frontend.
    """
    localities = db.query(models.Locality).filter(
        models.Locality.latitude.isnot(None), models.Locality.longitude.isnot(None)
    ).all()

    features = []
    for loc in localities:
        features.append({
            "type": "Feature",
            "geometry": {"type": "Point", "coordinates": [loc.longitude, loc.latitude]},
            "properties": {
                "mineral": loc.mineral.name,
                "mineral_id": loc.mineral_id,
                "category": loc.mineral.category,
                "department": loc.department,
                "site_name": loc.site_name,
                "precision_km": loc.precision_km,
                "source_note": loc.source_note,
                "swatch_color": loc.mineral.swatch_color,
            },
        })

    return {"type": "FeatureCollection", "features": features}


# ---------------------------------------------------------------------------
# IDENTIFICATION GUIDEE
# ---------------------------------------------------------------------------

def _durete_mid(durete_str: Optional[str]) -> Optional[float]:
    if not durete_str or durete_str in ("-", "Variable"):
        return None
    import re
    nums = [float(n) for n in re.findall(r"[\d.]+", durete_str)]
    return sum(nums) / len(nums) if nums else None


def _densite_cat(densite_str: Optional[str]) -> Optional[int]:
    if not densite_str or densite_str in ("-", "Variable"):
        return None
    import re
    nums = re.findall(r"[\d.]+", densite_str)
    if not nums:
        return None
    val = float(nums[0])
    if val < 3:
        return 1
    if val < 6:
        return 2
    return 3


@app.get("/api/identify", response_model=List[schemas.IdentifyMatch])
def identify(
    couleur: Optional[str] = Query(None),
    eclat: Optional[str] = Query(None),
    durete: Optional[float] = Query(None, ge=1, le=10, description="Dureté observée sur l'échelle de Mohs"),
    densite_cat: Optional[int] = Query(None, ge=1, le=3, description="1=légère 2=moyenne 3=lourde"),
    limit: int = Query(8, le=20),
    db: Session = Depends(get_db),
):
    """
    Clé d'identification guidée : compare les caractéristiques observées sur le
    terrain (couleur, éclat, dureté, densité relative) aux minéraux de la base
    et renvoie les meilleures correspondances avec un score de compatibilité.
    """
    minerals = db.query(models.Mineral).all()
    results = []

    for m in minerals:
        score, max_score = 0, 0

        if couleur:
            max_score += 1
            if m.couleur and couleur.lower() in m.couleur.lower():
                score += 1

        if eclat:
            max_score += 1
            if m.eclat and eclat.lower() in m.eclat.lower():
                score += 1

        if durete is not None:
            dm = _durete_mid(m.durete)
            if dm is not None:
                max_score += 1
                if abs(dm - durete) <= 1.5:
                    score += 1

        if densite_cat is not None:
            dc = _densite_cat(m.densite)
            if dc is not None:
                max_score += 1
                if dc == densite_cat:
                    score += 1

        pct = round((score / max_score) * 100) if max_score > 0 else 0
        results.append({"mineral": m, "score_pct": pct})

    results.sort(key=lambda r: r["score_pct"], reverse=True)
    return results[:limit]
