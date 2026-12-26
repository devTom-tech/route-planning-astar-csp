import json
import math

def cargar_datos_json(ruta_fitxer="2526_GIA04_CA5_Search_data_routes.json"):
    try:
        with open(ruta_fitxer, "r", encoding="utf-8") as f:
            dades = json.load(f)

        print(f"[OK] Fitxer carregat: {ruta_fitxer}")
        return dades

    except FileNotFoundError:
        print(f"[ERROR] No s'ha trobat el fitxer: {ruta_fitxer}")
        return None

    except json.JSONDecodeError:
        print("[ERROR] El fitxer no té un format JSON vàlid.")
        return None


def crear_grafo(dades):
    ciutats = {}

    for c in dades["cities"]:
        ciutats[c["name"]] = {
            "lat": c["latitude"],
            "lon": c["longitude"]
        }

    grafo = {}

    for nom in ciutats:
        grafo[nom] = []

    # Convertim el risc de text a número per poder comparar-lo i sumar-lo
    risc_a_numero = {
        "low": 1,
        "medium": 2,
        "high": 3
    }

    # Afegim cada connexió del JSON com una aresta del graf
    for connexio in dades["connections"]:
        origen = connexio["from"]
        desti = connexio["to"]

        # Ignorem connexions amb ciutats que no existeixen
        if origen not in grafo or desti not in grafo:
            print(f"[AVÍS] Connexió ignorada: {origen} -> {desti} (ciutat desconeguda)")
            continue

        aresta = {
            "to": desti,
            "distance": connexio["distance"],
            "duration": connexio["duration"],
            "toll": connexio["toll_fee_eur"],
            "risk": risc_a_numero.get(connexio["risk"], 1),
            "risk_text": connexio["risk"],
            "road_type": connexio["road_type"]
        }

        grafo[origen].append(aresta)

    # Comptem el nombre total de connexions del graf
    total_connexions = 0

    for veins in grafo.values():
        total_connexions += len(veins)

    print(f"[OK] Graf creat: {len(ciutats)} ciutats, {total_connexions} connexions")
    return ciutats, grafo


def haversine(lat1, lon1, lat2, lon2):
    # Radi de la Terra en metres
    R = 6371000

    # Convertim les coordenades de graus a radians
    lat1_r = math.radians(lat1)
    lat2_r = math.radians(lat2)

    delta_lat = math.radians(lat2 - lat1)
    delta_lon = math.radians(lon2 - lon1)

    # Fórmula de Haversine per calcular distància en línia recta
    a = (
        math.sin(delta_lat / 2) ** 2
        + math.cos(lat1_r) * math.cos(lat2_r) * math.sin(delta_lon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    distancia = R * c
    return distancia


def obtenir_llista_ciutats(ciutats):
    return sorted(ciutats.keys())

def normalitzar_valors(grafo):
    # Valors màxims que serviran per normalitzar el cost personalitzat
    max_dist = 0
    max_dur = 0
    max_toll = 0
    max_risc = 3

    for veins in grafo.values():
        for aresta in veins:
            if aresta["distance"] > max_dist:
                max_dist = aresta["distance"]

            if aresta["duration"] > max_dur:
                max_dur = aresta["duration"]

            if aresta["toll"] > max_toll:
                max_toll = aresta["toll"]

    # Evitem divisió per zero si no hi ha cap peatge
    if max_toll == 0:
        max_toll = 1

    return {
        "max_dist": max_dist,
        "max_dur": max_dur,
        "max_toll": max_toll,
        "max_risc": max_risc
    }