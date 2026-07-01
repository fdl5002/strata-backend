from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from .database import Base


class Mineral(Base):
    __tablename__ = "minerals"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, index=True)          # ex: "ECH-01"
    name = Column(String, index=True, nullable=False)
    category = Column(String, index=True)                    # gemme | metal | minerai | roche | indice
    category_label = Column(String)
    couleur = Column(String, nullable=True)
    eclat = Column(String, nullable=True)
    durete = Column(String, nullable=True)                   # texte libre, ex "2.5-3"
    densite = Column(String, nullable=True)
    abondance = Column(String, nullable=True)                # Faible | Moyenne | Élevée | Très élevée | Inconnue
    statut = Column(String, nullable=True)                   # actif | artisanal | indice | non-confirme
    statut_label = Column(String, nullable=True)
    description = Column(Text, nullable=True)
    valeur_label = Column(String, nullable=True)
    valeur_rank = Column(Integer, default=1)                 # 1 (faible) à 5 (très élevé) — pour le classement
    valeur_note = Column(Text, nullable=True)
    swatch_color = Column(String, nullable=True)              # couleur hex pour l'UI

    localities = relationship("Locality", back_populates="mineral", cascade="all, delete-orphan")


class Locality(Base):
    __tablename__ = "localities"

    id = Column(Integer, primary_key=True, index=True)
    mineral_id = Column(Integer, ForeignKey("minerals.id"))
    department = Column(String, index=True)
    site_name = Column(String)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    precision_km = Column(Float, nullable=True)   # rayon d'incertitude de la coordonnée
    source_note = Column(Text, nullable=True)      # d'où vient cette coordonnée / ce niveau de confiance

    mineral = relationship("Mineral", back_populates="localities")
