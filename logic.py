# logic.py - Moteur de calcul Dijkstra pour Yoon-Bi

import heapq
from data import ROUTES, VITESSES, PRIX_CARBURANT, CONSO_DEFAUT


def construire_graphe(vehicule: str, eviter_peages: bool = False) -> dict:
    graphe = {}
    vitesses = VITESSES.get(vehicule, VITESSES["Voiture (SUV/Berline)"])

    for (v1, v2, dist, type_route, peage) in ROUTES:
        # Si on évite les péages, on saute les routes à péage
        if eviter_peages and peage > 0:
            continue

        vit = vitesses.get(type_route, 70)
        temps = dist / vit

        for a, b in [(v1, v2), (v2, v1)]:
            if a not in graphe:
                graphe[a] = []
            graphe[a].append((temps, b, dist, type_route, peage))

    return graphe


def dijkstra(graphe: dict, depart: str, arrivee: str):
    file = [(0, depart, [depart], 0, 0)]
    visites = set()

    while file:
        (cout, ville, chemin, km_total, peage_total) = heapq.heappop(file)

        if ville in visites:
            continue
        visites.add(ville)

        if ville == arrivee:
            return chemin, km_total, cout, peage_total

        for (poids, voisin, dist, type_route, peage) in graphe.get(ville, []):
            if voisin not in visites:
                heapq.heappush(file, (
                    cout + poids,
                    voisin,
                    chemin + [voisin],
                    km_total + dist,
                    peage_total + peage,
                ))

    return None, float('inf'), float('inf'), 0


def calculer_carburant(distance_km: float, consommation: float, type_carburant: str) -> float:
    litres = (distance_km * consommation) / 100
    prix = PRIX_CARBURANT.get(type_carburant, 920)
    return round(litres * prix)


def calculer_trajet(depart: str, arrivee: str, vehicule: str,
                    type_carburant: str, consommation: float = None,
                    eviter_peages: bool = False):
    if consommation is None:
        consommation = CONSO_DEFAUT.get(vehicule, 9.0)

    graphe = construire_graphe(vehicule, eviter_peages)
    chemin, distance, temps_h, peage = dijkstra(graphe, depart, arrivee)

    if chemin is None:
        return None

    cout_carb = calculer_carburant(distance, consommation, type_carburant)

    pauses = 0
    if vehicule == "Transport / Fret" and temps_h > 0:
        pauses = int(temps_h / 2.5) * 15
    temps_total_min = round(temps_h * 60) + pauses

    return {
        "chemin":         chemin,
        "distance_km":    distance,
        "temps_min":      temps_total_min,
        "peage_fcfa":     peage,
        "carburant_fcfa": cout_carb,
        "total_fcfa":     peage + cout_carb,
        "litres":         round((distance * consommation) / 100, 1),
    }


def comparer_trajets(depart: str, arrivee: str, vehicule: str,
                     type_carburant: str, consommation: float = None):
    """Retourne les deux itinéraires : avec et sans péages"""
    avec = calculer_trajet(depart, arrivee, vehicule, type_carburant, consommation, eviter_peages=False)
    sans = calculer_trajet(depart, arrivee, vehicule, type_carburant, consommation, eviter_peages=True)
    return avec, sans