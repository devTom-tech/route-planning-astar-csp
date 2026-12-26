import heapq
from datos import haversine, normalitzar_valors

def heuristica_distancia(ciutats, node_actual, node_desti):
    # Distància en línia recta entre el node actual i el destí
    lat1 = ciutats[node_actual]["lat"]
    lon1 = ciutats[node_actual]["lon"]
    lat2 = ciutats[node_desti]["lat"]
    lon2 = ciutats[node_desti]["lon"]

    return haversine(lat1, lon1, lat2, lon2)


def heuristica_zero(ciutats, node_actual, node_desti):
    # Heurística nul·la: A* funciona com Dijkstra
    return 0


def heuristica_personalitzada(ciutats, node_actual, node_desti, maxims):
    # Només estimem la part de distància del cost personalitzat
    dist_lineal = heuristica_distancia(ciutats, node_actual, node_desti)

    if maxims["max_dist"] > 0:
        dist_norm = dist_lineal / maxims["max_dist"]
    else:
        dist_norm = 0

    return 0.4 * dist_norm


def cost_aresta(aresta, mode, maxims=None):
    # Retorna el cost d'una connexió segons el criteri escollit
    if mode == "distancia":
        return aresta["distance"]

    elif mode == "duracio":
        return aresta["duration"]

    elif mode == "peatge":
        return aresta["toll"]

    elif mode == "risc":
        return aresta["risk"]

    elif mode == "personalitzat":
        # Normalitzem per poder combinar magnituds diferents
        dist_norm = aresta["distance"] / maxims["max_dist"]
        dur_norm = aresta["duration"] / maxims["max_dur"]
        risc_norm = aresta["risk"] / maxims["max_risc"]
        toll_norm = aresta["toll"] / maxims["max_toll"]

        # Funció de cost pròpia
        cost = (
            0.4 * dist_norm
            + 0.3 * dur_norm
            + 0.2 * risc_norm
            + 0.1 * toll_norm
        )

        return cost

    else:
        print(f"[AVÍS] Mode '{mode}' desconegut. Usant distància per defecte.")
        return aresta["distance"]


def a_estrella(ciutats, grafo, origen, desti, mode="distancia"):
    # Comprovem que origen i destí existeixin
    if origen not in ciutats:
        print(f"[ERROR] La ciutat '{origen}' no existeix al graf.")
        return None, None

    if desti not in ciutats:
        print(f"[ERROR] La ciutat '{desti}' no existeix al graf.")
        return None, None

    if origen == desti:
        print("[AVÍS] L'origen i el destí són la mateixa ciutat.")
        return [origen], {
            "distancia": 0,
            "duracio": 0,
            "peatge": 0,
            "risc": 0,
            "nodes_explorats": 0
        }

    # Valors màxims necessaris per al mode personalitzat
    maxims = normalitzar_valors(grafo)

    # Cua de prioritat amb elements: (f, g, node)
    cua = []

    h_inicial = _triar_heuristica(mode, ciutats, origen, desti, maxims)
    heapq.heappush(cua, (h_inicial, 0, origen))

    # Millor cost conegut per arribar a cada node
    cost_g = {origen: 0}

    # Guardem el node anterior per reconstruir el camí al final
    pare = {origen: (None, None)}

    # Nodes ja processats
    visitats = set()

    nodes_explorats = 0

    while cua:
        # Agafem el node amb f(n) més petit
        f_actual, g_actual, node_actual = heapq.heappop(cua)

        if node_actual in visitats:
            continue

        visitats.add(node_actual)
        nodes_explorats += 1

        # Si arribem al destí, reconstruïm el camí
        if node_actual == desti:
            cami = _reconstruir_cami(pare, origen, desti)
            estadistiques = _calcular_estadistiques(cami, grafo, nodes_explorats)
            return cami, estadistiques

        # Recorrem totes les connexions sortints del node actual
        for aresta in grafo[node_actual]:
            vei = aresta["to"]

            if vei in visitats:
                continue

            # Nou cost acumulat fins al veí
            nou_g = g_actual + cost_aresta(aresta, mode, maxims)

            # Actualitzem si hem trobat un camí millor
            if vei not in cost_g or nou_g < cost_g[vei]:
                cost_g[vei] = nou_g
                pare[vei] = (node_actual, aresta)

                h_vei = _triar_heuristica(mode, ciutats, vei, desti, maxims)
                f_vei = nou_g + h_vei

                heapq.heappush(cua, (f_vei, nou_g, vei))

    print(f"[INFO] No s'ha trobat cap camí de '{origen}' a '{desti}'.")
    return None, None


def _triar_heuristica(mode, ciutats, node, desti, maxims):
    # Seleccionem l'heurística segons el mode
    if mode == "distancia":
        return heuristica_distancia(ciutats, node, desti)

    elif mode == "personalitzat":
        return heuristica_personalitzada(ciutats, node, desti, maxims)

    else:
        return heuristica_zero(ciutats, node, desti)


def _reconstruir_cami(pare, origen, desti):
    # Reconstruïm el camí anant del destí cap enrere
    cami = []
    node = desti

    while node is not None:
        cami.append(node)
        node_anterior, _ = pare[node]
        node = node_anterior

    cami.reverse()
    return cami


def _calcular_estadistiques(cami, grafo, nodes_explorats):
    # Creem un índex per trobar ràpidament cada connexió
    index_connexions = {}

    for origen, veins in grafo.items():
        for aresta in veins:
            index_connexions[(origen, aresta["to"])] = aresta

    distancia_total = 0
    duracio_total = 0
    peatge_total = 0
    risc_total = 0

    # Sumem les dades de cada tram del camí
    for i in range(len(cami) - 1):
        origen_seg = cami[i]
        desti_seg = cami[i + 1]
        clau = (origen_seg, desti_seg)

        if clau in index_connexions:
            aresta = index_connexions[clau]

            distancia_total += aresta["distance"]
            duracio_total += aresta["duration"]
            peatge_total += aresta["toll"]
            risc_total += aresta["risk"]

    return {
        "distancia": distancia_total,
        "duracio": duracio_total,
        "peatge": peatge_total,
        "risc": risc_total,
        "nodes_explorats": nodes_explorats
    }