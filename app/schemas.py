from pydantic import BaseModel, ConfigDict
from typing import Optional, List


class LocalityBase(BaseModel):
    department: str
    site_name: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    precision_km: Optional[float] = None
    source_note: Optional[str] = None


class LocalityCreate(LocalityBase):
    pass


class LocalityOut(LocalityBase):
    model_config = ConfigDict(from_attributes=True)
    id: int


class MineralBase(BaseModel):
    code: str
    name: str
    category: str
    category_label: str
    couleur: Optional[str] = None
    eclat: Optional[str] = None
    durete: Optional[str] = None
    densite: Optional[str] = None
    abondance: Optional[str] = None
    statut: Optional[str] = None
    statut_label: Optional[str] = None
    description: Optional[str] = None
    valeur_label: Optional[str] = None
    valeur_rank: int = 1
    valeur_note: Optional[str] = None
    swatch_color: Optional[str] = None


class MineralCreate(MineralBase):
    localities: List[LocalityCreate] = []


class MineralUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    category_label: Optional[str] = None
    couleur: Optional[str] = None
    eclat: Optional[str] = None
    durete: Optional[str] = None
    densite: Optional[str] = None
    abondance: Optional[str] = None
    statut: Optional[str] = None
    statut_label: Optional[str] = None
    description: Optional[str] = None
    valeur_label: Optional[str] = None
    valeur_rank: Optional[int] = None
    valeur_note: Optional[str] = None
    swatch_color: Optional[str] = None


class MineralOut(MineralBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    localities: List[LocalityOut] = []


class IdentifyMatch(BaseModel):
    mineral: MineralOut
    score_pct: int


class DepartmentSummary(BaseModel):
    department: str
    minerals: List[str]
