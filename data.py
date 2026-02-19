# data.py - Données du réseau routier sénégalais pour Yoon-Bi

# Coordonnées GPS des villes (latitude, longitude)
COORDONNEES = {
    "Dakar":          (14.6937, -17.4441),
    "Diamniadio":     (14.7167, -17.1833),
    "Thiès":          (14.7833, -16.9167),
    "Mbour":          (14.4167, -16.9667),
    "Touba":          (14.8500, -15.8833),
    "Diourbel":       (14.6556, -16.2314),
    "Kaolack":        (14.1522, -16.0726),
    "Fatick":         (14.3333, -16.4167),
    "Tambacounda":    (13.7706, -13.6678),
    "Saint-Louis":    (16.0333, -16.5000),
    "Richard-Toll":   (16.4639, -15.7003),
    "Matam":          (15.6553, -13.2553),
    "Ziguinchor":     (12.5586, -16.2719),
    "Kolda":          (12.8983, -14.9408),
    "Kédougou":       (12.5603, -12.1747),
    "Louga":          (15.6167, -16.2167),
    "Linguère":       (15.3833, -15.1167),
    "Kaffrine":       (14.1063, -15.5508),
    "Sédhiou":        (12.7078, -15.5569),
    "Vélingara":      (13.1500, -14.1167),
}

# Réseau routier : (ville1, ville2, distance_km, type_route, péage_FCFA)
ROUTES = [
    ("Dakar", "Diamniadio", 30, "autoroute", 1500),
    ("Diamniadio", "Thiès", 40, "nationale", 0),
    ("Dakar", "Thiès", 70, "nationale", 0),
    ("Thiès", "Diourbel", 70, "nationale", 0),
    ("Thiès", "Mbour", 70, "nationale", 0),
    ("Dakar", "Mbour", 80, "nationale", 0),
    ("Diourbel", "Touba", 50, "autoroute", 2000),
    ("Thiès", "Touba", 110, "autoroute", 2500),
    ("Diourbel", "Kaolack", 100, "nationale", 0),
    ("Kaolack", "Fatick", 60, "nationale", 0),
    ("Fatick", "Mbour", 80, "nationale", 0),
    ("Kaolack", "Kaffrine", 90, "nationale", 0),
    ("Kaffrine", "Tambacounda", 200, "nationale", 0),
    ("Tambacounda", "Kédougou", 230, "nationale", 0),
    ("Tambacounda", "Vélingara", 140, "nationale", 0),
    ("Vélingara", "Kolda", 70, "nationale", 0),
    ("Kolda", "Ziguinchor", 130, "nationale", 0),
    ("Kolda", "Sédhiou", 100, "nationale", 0),
    ("Sédhiou", "Ziguinchor", 110, "nationale", 0),
    ("Kaolack", "Ziguinchor", 340, "nationale", 0),
    ("Thiès", "Louga", 130, "nationale", 0),
    ("Dakar", "Saint-Louis", 270, "nationale", 0),
    ("Louga", "Saint-Louis", 140, "nationale", 0),
    ("Louga", "Linguère", 100, "nationale", 0),
    ("Linguère", "Touba", 90, "piste", 0),
    ("Saint-Louis", "Richard-Toll", 95, "nationale", 0),
    ("Richard-Toll", "Matam", 250, "nationale", 0),
    ("Touba", "Linguère", 90, "piste", 0),
    ("Kaffrine", "Touba", 120, "nationale", 0),
]

# Alertes sécurité
ALERTES = {
    "Mbour":        "⚠️ Zone d'accidents fréquents entre Mbour et Thiès. Soyez vigilant.",
    "Kaolack":      "⚠️ Traversée urbaine dense à Kaolack. Réduisez votre vitesse.",
    "Tambacounda":  "⚠️ Fatigue recommandée : prévoir une pause à Tambacounda.",
    "Kédougou":     "⚠️ Route sinueuse vers Kédougou. Prudence en saison des pluies.",
    "Ziguinchor":   "⚠️ Traversée du fleuve Casamance. Vérifiez les horaires de ferry.",
    "Richard-Toll": "⚠️ Zone de passage intense de camions (sucre). Dépassements risqués.",
}

# Vitesses moyennes par véhicule et type de route (km/h)
VITESSES = {
    "Voiture (SUV/Berline)": {
        "autoroute": 110,
        "nationale": 90,
        "piste":     60,
    },
    "Moto (Jakarta/Cylindrée)": {
        "autoroute": 80,
        "nationale": 70,
        "piste":     50,
    },
    "Transport / Fret": {
        "autoroute": 80,
        "nationale": 70,
        "piste":     40,
    },
}

# Prix carburant 2026 (FCFA/litre)
PRIX_CARBURANT = {
    "Essence (920 F)": 920,
    "Gazole (680 F)":  680,
}

# Consommation par défaut (L/100km)
CONSO_DEFAUT = {
    "Voiture (SUV/Berline)":    9.0,
    "Moto (Jakarta/Cylindrée)": 4.0,
    "Transport / Fret":         15.0,
}