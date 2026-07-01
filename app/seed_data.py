"""
Jeu de données initial pour l'Adamaoua, Cameroun.

IMPORTANT SUR LES COORDONNEES :
- Certaines localités (Minim-Martap, Martap) ont des coordonnées relativement
  fiables, issues de sources documentées (Wikipédia, fiches de projet minier).
- La plupart des petits sites artisanaux (Dobaté, Béthanie, Paro, Leggal Goro,
  Marma...) n'ont pas de coordonnées GPS publiques vérifiables à ce stade.
  Pour ceux-là, on utilise la position du chef-lieu de département comme
  approximation, avec un `precision_km` élevé et une `source_note` explicite.
  Un ingénieur de terrain doit remplacer ces valeurs par de vrais relevés GPS.
"""
from .database import SessionLocal, engine, Base
from .models import Mineral, Locality

Base.metadata.create_all(bind=engine)

# Chefs-lieux de département (approximation de repli quand aucune coordonnée
# précise du site n'est disponible)
DEPT_CAPITALS = {
    "Vina": (7.3167, 13.5833, "Ngaoundéré"),
    "Mbéré": (6.5167, 14.3000, "Meiganga"),
    "Faro-et-Déo": (7.3667, 12.6500, "Tignère"),
    "Mayo-Banyo": (6.7500, 11.8167, "Banyo"),
    "Djérem": (6.4667, 12.6333, "Tibati"),
}

DATA = [
    {
        "code": "ECH-01", "name": "Or natif", "category": "metal",
        "category_label": "Métal précieux",
        "couleur": "Jaune doré", "eclat": "Métallique", "durete": "2.5-3", "densite": "19.3",
        "abondance": "Faible", "statut": "artisanal",
        "statut_label": "Exploitation artisanale active",
        "swatch_color": "#C9A227",
        "description": "Métal natif extrait par lavage de gravier alluvionnaire dans le Mbéré et le Faro-et-Déo.",
        "valeur_label": "Cours mondial élevé (métal coté)", "valeur_rank": 5,
        "valeur_note": "Suit le cours international de l'or (métal coté en continu). Production artisanale, volumes modestes.",
        "localities": [
            {"department": "Mbéré", "site_name": "Dobaté — orpaillage alluvionnaire", "approx": True},
            {"department": "Mbéré", "site_name": "Béthanie — orpaillage alluvionnaire", "approx": True},
            {"department": "Faro-et-Déo", "site_name": "Paro — orpaillage alluvionnaire", "approx": True},
            {"department": "Faro-et-Déo", "site_name": "Leggal Goro — orpaillage alluvionnaire", "approx": True},
        ],
    },
    {
        "code": "ECH-02", "name": "Bauxite", "category": "minerai",
        "category_label": "Minerai industriel (aluminium)",
        "couleur": "Rouge-brun à ocre", "eclat": "Terreux, mat", "durete": "1-3", "densite": "2.0-2.5",
        "abondance": "Très élevée", "statut": "actif",
        "statut_label": "Développement industriel en cours",
        "swatch_color": "#B4502A",
        "description": "Gisement de référence de la région, l'un des plus grands d'Afrique, en phase de mise en exploitation.",
        "valeur_label": "Faible valeur unitaire, très haut volume", "valeur_rank": 2,
        "valeur_note": "Se valorise par le volume. Premières exportations commerciales prévues en 2026 via corridor ferroviaire vers Douala.",
        "localities": [
            {"department": "Djérem", "site_name": "Minim-Martap — réserves estimées ~1,1 milliard de tonnes",
             "lat": 6.60, "lon": 12.95, "precision_km": 15,
             "source_note": "Position approximative — village de Minim dans la commune de Tibati (Wikipédia). À affiner avec le tracé exact de la concession Camalco."},
            {"department": "Djérem", "site_name": "Ngaoundal — second gisement majeur", "approx": True},
        ],
    },
    {
        "code": "ECH-03", "name": "Saphir (corindon)", "category": "gemme",
        "category_label": "Pierre gemme",
        "couleur": "Bleu, parfois multicolore", "eclat": "Vitreux à adamantin", "durete": "9", "densite": "~4.0",
        "abondance": "Moyenne", "statut": "artisanal",
        "statut_label": "Exploitation artisanale active",
        "swatch_color": "#3E5C8A",
        "description": "Gemme la plus répandue de l'Adamaoua, extraite de graviers alluvionnaires dans trois départements.",
        "valeur_label": "Très variable selon qualité/couleur", "valeur_rank": 4,
        "valeur_note": "Prix au carat dépendant fortement de la pureté, couleur et taille.",
        "localities": [
            {"department": "Faro-et-Déo", "site_name": "Paro", "approx": True},
            {"department": "Faro-et-Déo", "site_name": "Leggal Goro", "approx": True},
            {"department": "Mayo-Banyo", "site_name": "Mayo-Darlé", "approx": True},
            {"department": "Mayo-Banyo", "site_name": "Madam", "approx": True},
            {"department": "Djérem", "site_name": "Marma", "approx": True},
        ],
    },
    {
        "code": "ECH-04", "name": "Cassitérite (étain)", "category": "minerai",
        "category_label": "Minerai industriel (étain)",
        "couleur": "Brun foncé à noir", "eclat": "Adamantin à métallique", "durete": "6-7", "densite": "~7.0",
        "abondance": "Moyenne", "statut": "artisanal",
        "statut_label": "Exploitation historique / artisanale",
        "swatch_color": "#4A3B32",
        "description": "Principal minerai d'étain de la région, exploité à Mayo-Darlé depuis l'époque coloniale.",
        "valeur_label": "Moyenne, indexée sur le cours LME de l'étain", "valeur_rank": 3,
        "valeur_note": "Gisement historique connu ; exploitation aujourd'hui largement artisanale.",
        "localities": [
            {"department": "Mayo-Banyo", "site_name": "Mayo-Darlé — gisement historique d'étain", "approx": True},
        ],
    },
    {
        "code": "ECH-05", "name": "Sable de construction", "category": "roche",
        "category_label": "Matériau de construction",
        "couleur": "Beige à gris", "eclat": "Terreux", "durete": "-", "densite": "~1.5 (en vrac)",
        "abondance": "Très élevée", "statut": "actif",
        "statut_label": "Exploitation active (carrières)",
        "swatch_color": "#B9A986",
        "description": "Matériau de carrière courant pour le bâtiment et les travaux publics locaux.",
        "valeur_label": "Faible valeur unitaire, marché local", "valeur_rank": 1,
        "valeur_note": "Prix fixé au marché régional, pas au cours international.",
        "localities": [
            {"department": "Vina", "site_name": "Ngan-Ha — carrières de sable", "approx": True},
            {"department": "Vina", "site_name": "Martap — carrières de sable",
             "lat": 6.90, "lon": 13.05, "precision_km": 3,
             "source_note": "Coordonnées du village de Martap (source cartographique publique)."},
        ],
    },
    {
        "code": "ECH-06", "name": "Quartz", "category": "roche",
        "category_label": "Minéral commun (socle)",
        "couleur": "Incolore à blanc laiteux", "eclat": "Vitreux", "durete": "7", "densite": "2.65",
        "abondance": "Très élevée", "statut": "actif",
        "statut_label": "Omniprésent dans le socle granitique",
        "swatch_color": "#D8D2C4",
        "description": "Constituant essentiel des roches du socle qui forment le plateau de l'Adamaoua.",
        "valeur_label": "Faible (sauf variétés gemmes)", "valeur_rank": 1,
        "valeur_note": "Sans valeur marchande à l'état commun ; seules les variétés colorées (améthyste, citrine) trouvent un marché.",
        "localities": [
            {"department": "Vina", "site_name": "Socle granito-gneissique régional", "approx": True},
        ],
    },
    {
        "code": "ECH-07", "name": "Feldspath", "category": "roche",
        "category_label": "Minéral commun (socle)",
        "couleur": "Blanc, rose ou gris", "eclat": "Vitreux à nacré", "durete": "6", "densite": "~2.6",
        "abondance": "Très élevée", "statut": "actif",
        "statut_label": "Omniprésent dans le socle granitique",
        "swatch_color": "#C9B8A8",
        "description": "Second constituant majeur du socle cristallin, aux côtés du quartz.",
        "valeur_label": "Faible, usage industriel (céramique, verre)", "valeur_rank": 1,
        "valeur_note": "Valorisable industriellement mais sans marché structuré identifié localement.",
        "localities": [
            {"department": "Vina", "site_name": "Granites et gneiss régionaux", "approx": True},
        ],
    },
    {
        "code": "ECH-08", "name": "Mica (muscovite/biotite)", "category": "roche",
        "category_label": "Minéral commun (socle)",
        "couleur": "Argenté à noir", "eclat": "Nacré", "durete": "2-3", "densite": "2.8-3.2",
        "abondance": "Élevée", "statut": "actif",
        "statut_label": "Présent dans le socle, non exploité industriellement",
        "swatch_color": "#8A8378",
        "description": "Minéral en feuillets brillants, reconnaissable au clivage et à l'éclat nacré.",
        "valeur_label": "Faible à moyenne selon pureté", "valeur_rank": 2,
        "valeur_note": "Utilisé industriellement ailleurs (isolant, charge minérale) ; pas de filière locale connue.",
        "localities": [
            {"department": "Faro-et-Déo", "site_name": "Affleurements du socle cristallin", "approx": True},
        ],
    },
    {
        "code": "ECH-09", "name": "Terres rares (groupe)", "category": "indice",
        "category_label": "Indice géologique stratégique",
        "couleur": "Variable", "eclat": "Variable", "durete": "Variable", "densite": "Variable",
        "abondance": "Inconnue (indice récent)", "statut": "indice",
        "statut_label": "Indice PRECASEM — localisation précise non publique",
        "swatch_color": "#7C8A56",
        "description": "Découverte annoncée par le ministère des Mines suite aux campagnes PRECASEM, sans données de localisation fine disponibles publiquement.",
        "valeur_label": "Potentiellement très élevée", "valeur_rank": 5,
        "valeur_note": "Anomalie géochimique détectée — aucun gisement délimité n'est encore publiquement documenté.",
        "localities": [
            {"department": "Vina", "site_name": "Indice régional (PRECASEM, non localisé finement)", "approx": True,
             "precision_km": 80},
        ],
    },
    {
        "code": "ECH-10", "name": "Nickel", "category": "indice",
        "category_label": "Indice géologique",
        "couleur": "-", "eclat": "-", "durete": "-", "densite": "-",
        "abondance": "Inconnue (indice récent)", "statut": "indice",
        "statut_label": "Indice PRECASEM — localisation précise non publique",
        "swatch_color": "#7C8A56",
        "description": "Indice minéral rapporté dans la campagne nationale de reconnaissance géologique, sans exploitation actuelle.",
        "valeur_label": "Moyenne à élevée (cours mondial)", "valeur_rank": 4,
        "valeur_note": "Anomalie géochimique détectée, pas encore un gisement caractérisé.",
        "localities": [
            {"department": "Vina", "site_name": "Indice régional (PRECASEM, non localisé finement)", "approx": True,
             "precision_km": 80},
        ],
    },
    {
        "code": "ECH-11", "name": "Manganèse", "category": "indice",
        "category_label": "Indice géologique",
        "couleur": "Noir à gris acier", "eclat": "Métallique à submétallique", "durete": "-", "densite": "-",
        "abondance": "Inconnue (indice récent)", "statut": "indice",
        "statut_label": "Indice PRECASEM — localisation précise non publique",
        "swatch_color": "#7C8A56",
        "description": "Substance identifiée parmi les indices récents, à confirmer par des travaux complémentaires.",
        "valeur_label": "Moyenne (cours mondial)", "valeur_rank": 3,
        "valeur_note": "Indice rapporté sans données de tonnage ni de teneur disponibles publiquement.",
        "localities": [
            {"department": "Vina", "site_name": "Indice régional (PRECASEM, non localisé finement)", "approx": True,
             "precision_km": 80},
        ],
    },
    {
        "code": "ECH-12", "name": "Diamant", "category": "gemme",
        "category_label": "Pierre gemme",
        "couleur": "Incolore à variable", "eclat": "Adamantin", "durete": "10", "densite": "3.5",
        "abondance": "Inconnue", "statut": "non-confirme",
        "statut_label": "Présence rapportée, non confirmée localement",
        "swatch_color": "#DCE3E0",
        "description": "Inclus à titre de vigilance : signalé dans des synthèses générales, mais le gisement national de référence (Mobilong) est situé dans la région de l'Est, pas l'Adamaoua.",
        "valeur_label": "Potentiellement très élevée si confirmé", "valeur_rank": 5,
        "valeur_note": "À traiter avec prudence : nécessite vérification de terrain avant toute conclusion.",
        "localities": [
            {"department": "Djérem", "site_name": "Mention non confirmée — à vérifier sur le terrain", "approx": True,
             "precision_km": 100},
        ],
    },
]


def seed():
    db = SessionLocal()
    if db.query(Mineral).count() > 0:
        print("La base contient déjà des données — seed ignoré (supprime strata.db pour réinitialiser).")
        db.close()
        return

    for item in DATA:
        localities_data = item.pop("localities")
        mineral = Mineral(**item)
        db.add(mineral)
        db.flush()  # récupère mineral.id

        for loc in localities_data:
            if loc.get("approx"):
                lat, lon, capital_name = DEPT_CAPITALS.get(loc["department"], (None, None, None))
                locality = Locality(
                    mineral_id=mineral.id,
                    department=loc["department"],
                    site_name=loc["site_name"],
                    latitude=lat,
                    longitude=lon,
                    precision_km=loc.get("precision_km", 40),
                    source_note=f"Coordonnée de repli : chef-lieu de département ({capital_name}). "
                                 f"Pas de GPS précis du site disponible publiquement — à remplacer par un relevé de terrain.",
                )
            else:
                locality = Locality(
                    mineral_id=mineral.id,
                    department=loc["department"],
                    site_name=loc["site_name"],
                    latitude=loc.get("lat"),
                    longitude=loc.get("lon"),
                    precision_km=loc.get("precision_km", 5),
                    source_note=loc.get("source_note", ""),
                )
            db.add(locality)

    db.commit()
    db.close()
    print(f"Seed terminé : {len(DATA)} minéraux insérés.")


if __name__ == "__main__":
    seed()
