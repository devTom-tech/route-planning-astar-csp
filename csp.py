def csp_backtracking(grafo, origen, desti, restriccions):
    # Comprovem que origen i destí existeixin al graf
    if origen not in grafo:
        print(f"[ERROR] La ciutat '{origen}' no existeix al graf.")
        return None, None

    if desti not in grafo:
        print(f"[ERROR] La ciutat '{desti}' no existeix al graf.")
        return None, None

    # Estat inicial del camí
    cami_actual = [origen]
    duracio_actual = 0
    risc_actual = 0
    visitats = {origen}

    # Iniciem la cerca amb backtracking
    resultat = _backtrack(
        grafo,
        origen,
        desti,
        cami_actual,
        visitats,
        duracio_actual,
        risc_actual,
        restriccions
    )

    if resultat is None:
        print("[INFO] El CSP no ha trobat cap camí que satisfaci totes les restriccions.")
        return None, None

    estadistiques = _calcular_estadistiques_csp(resultat, grafo)
    return resultat, estadistiques


def _backtrack(grafo, node_actual, desti, cami_actual, visitats,
               duracio_acum, risc_acum, restriccions):

    # Cas base: si arribem al destí, comprovem les restriccions finals
    if node_actual == desti:
        must_visit = restriccions.get("must_visit", [])

        for ciutat in must_visit:
            if ciutat not in cami_actual:
                return None

        return list(cami_actual)

    # Recorrem totes les connexions del node actual
    for aresta in grafo[node_actual]:
        vei = aresta["to"]

        # Evitem tornar a ciutats ja visitades
        if vei in visitats:
            continue

        # Evitem ciutats prohibides
        avoid_cities = restriccions.get("avoid_cities", [])

        if vei in avoid_cities:
            continue

        # Evitem carreteres amb risc superior al permès
        max_risc_aresta = restriccions.get("max_risc_aresta", None)

        if max_risc_aresta is not None and aresta["risk"] > max_risc_aresta:
            continue

        # Calculem els nous valors acumulats
        nova_duracio = duracio_acum + aresta["duration"]
        nou_risc = risc_acum + aresta["risk"]

        # Comprovem la durada màxima
        max_duracio = restriccions.get("max_duracio", None)

        if max_duracio is not None and nova_duracio > max_duracio:
            continue

        # Comprovem el risc total màxim
        max_risc_total = restriccions.get("max_risc_total", None)

        if max_risc_total is not None and nou_risc > max_risc_total:
            continue

        # Afegim el veí al camí
        cami_actual.append(vei)
        visitats.add(vei)

        # Continuem la cerca des del veí
        resultat = _backtrack(
            grafo,
            vei,
            desti,
            cami_actual,
            visitats,
            nova_duracio,
            nou_risc,
            restriccions
        )

        # Si trobem solució, la retornem
        if resultat is not None:
            return resultat

        # Si no funciona, desfem el pas anterior
        cami_actual.pop()
        visitats.remove(vei)

    # Cap veí ha portat a una solució
    return None


def definir_restriccions(must_visit=None, avoid_cities=None,
                         max_risc_aresta=None, max_duracio=None,
                         max_risc_total=None):

    # Creem només les restriccions que l'usuari hagi indicat
    restriccions = {}

    if must_visit is not None:
        restriccions["must_visit"] = must_visit

    if avoid_cities is not None:
        restriccions["avoid_cities"] = avoid_cities

    if max_risc_aresta is not None:
        restriccions["max_risc_aresta"] = max_risc_aresta

    if max_duracio is not None:
        restriccions["max_duracio"] = max_duracio

    if max_risc_total is not None:
        restriccions["max_risc_total"] = max_risc_total

    return restriccions


def _calcular_estadistiques_csp(cami, grafo):
    # Inicialitzem els totals del camí
    distancia_total = 0
    duracio_total = 0
    peatge_total = 0
    risc_total = 0

    # Recorrem cada tram del camí
    for i in range(len(cami) - 1):
        origen = cami[i]
        desti = cami[i + 1]

        # Busquem l'aresta que connecta origen amb destí
        for aresta in grafo[origen]:
            if aresta["to"] == desti:
                distancia_total += aresta["distance"]
                duracio_total += aresta["duration"]
                peatge_total += aresta["toll"]
                risc_total += aresta["risk"]
                break

    return {
        "distancia": distancia_total,
        "duracio": duracio_total,
        "peatge": peatge_total,
        "risc": risc_total
    }