from datos import cargar_datos_json, crear_grafo, obtenir_llista_ciutats
from a_star import a_estrella
from csp import csp_backtracking, definir_restriccions
from visualizacion import dibujar_camino, dibujar_grafo_complet, imprimir_cami_text


def mostrar_menu_principal():
    print("\n" + "=" * 55)
    print("   PLANIFICACIÓ DE RUTES A CATALUNYA")
    print("   GIA04 – Sistemes basats en el coneixement")
    print("=" * 55)
    print("  1. Cerca A* (camí òptim)")
    print("  2. CSP (camí amb restriccions)")
    print("  3. Veure graf complet")
    print("  4. Executar casos de prova")
    print("  5. Sortir")
    print("=" * 55)


def mostrar_menu_astar():
    print("\n--- MODE A* ---")
    print("  1. Camí més curt       (minimitza distància)")
    print("  2. Camí més ràpid      (minimitza durada)")
    print("  3. Camí més econòmic   (minimitza peatge)")
    print("  4. Camí de menor risc  (minimitza risc)")
    print("  5. Camí personalitzat  (combina distància, durada, risc, peatge)")
    print("  6. Tornar")


def mostrar_menu_csp():
    print("\n--- MODE CSP ---")
    print("  1. Passar per una ciutat obligatòria")
    print("  2. Evitar una ciutat")
    print("  3. Evitar carreteres d'alt risc")
    print("  4. Limitar durada màxima")
    print("  5. Restriccions combinades")
    print("  6. Tornar")


def demanar_origen_desti(ciutats):
    # Mostrem totes les ciutats disponibles
    llista = obtenir_llista_ciutats(ciutats)

    print("\nCiutats disponibles:")
    for i, ciutat in enumerate(llista, 1):
        print(f"  {i:2}. {ciutat}")

    origen_input = input("\nOrigen: ").strip()
    desti_input = input("Destí:  ").strip()

    # Permetem introduir el número o el nom de la ciutat
    origen = convertir_input_a_ciutat(origen_input, llista)
    desti = convertir_input_a_ciutat(desti_input, llista)

    if origen is None:
        print(f"[ERROR] L'origen '{origen_input}' no és vàlid.")
        return None, None

    if desti is None:
        print(f"[ERROR] El destí '{desti_input}' no és vàlid.")
        return None, None

    return origen, desti


def convertir_input_a_ciutat(text, llista_ciutats):
    # Si l'usuari escriu un número, el convertim a ciutat
    if text.isdigit():
        posicio = int(text) - 1

        if 0 <= posicio < len(llista_ciutats):
            return llista_ciutats[posicio]

        return None

    # Si no és número, comprovem si és el nom exacte
    if text in llista_ciutats:
        return text

    return None


def executar_astar(ciutats, grafo):
    mostrar_menu_astar()
    opcio = input("Tria el mode (1-6): ").strip()

    if opcio == "6":
        return

    # Relacionem cada opció del menú amb el mode corresponent
    modes = {
        "1": "distancia",
        "2": "duracio",
        "3": "peatge",
        "4": "risc",
        "5": "personalitzat"
    }

    if opcio not in modes:
        print("[ERROR] Opció no vàlida.")
        return

    mode = modes[opcio]

    origen, desti = demanar_origen_desti(ciutats)

    if origen is None:
        return

    print(f"\n[A*] Cercant camí '{mode}' de '{origen}' a '{desti}'...")

    # Executem A*
    cami, estadistiques = a_estrella(ciutats, grafo, origen, desti, mode)

    imprimir_cami_text(cami, estadistiques)

    # Si hi ha camí, generem la imatge
    if cami:
        titol = f"A* ({mode}): {origen} → {desti}"
        nom_fitxer = f"astar_{mode}_{origen.replace(' ', '_')}_{desti.replace(' ', '_')}"
        dibujar_camino(ciutats, grafo, cami, titol=titol, nom_fitxer=nom_fitxer)


def executar_csp(ciutats, grafo):
    mostrar_menu_csp()
    opcio = input("Tria el tipus de restricció (1-6): ").strip()

    if opcio == "6":
        return

    origen, desti = demanar_origen_desti(ciutats)

    if origen is None:
        return

    restriccions = {}

    if opcio == "1":
        ciutat = input("Quina ciutat has de visitar? ").strip()
        ciutat = convertir_input_a_ciutat(ciutat, obtenir_llista_ciutats(ciutats))

        if ciutat is None:
            print("[ERROR] Ciutat no vàlida.")
            return

        restriccions = definir_restriccions(must_visit=[ciutat])
        print(f"[CSP] Cercant camí que passi per '{ciutat}'...")

    elif opcio == "2":
        ciutat = input("Quina ciutat vols evitar? ").strip()
        ciutat = convertir_input_a_ciutat(ciutat, obtenir_llista_ciutats(ciutats))

        if ciutat is None:
            print("[ERROR] Ciutat no vàlida.")
            return

        restriccions = definir_restriccions(avoid_cities=[ciutat])
        print(f"[CSP] Cercant camí que eviti '{ciutat}'...")

    elif opcio == "3":
        # Risc màxim 2: permet low i medium, però evita high
        restriccions = definir_restriccions(max_risc_aresta=2)
        print("[CSP] Cercant camí evitant carreteres d'alt risc...")

    elif opcio == "4":
        try:
            minuts = float(input("Durada màxima en minuts: "))
            segons = minuts * 60
        except ValueError:
            print("[ERROR] Has d'introduir un número.")
            return

        restriccions = definir_restriccions(max_duracio=segons)
        print(f"[CSP] Cercant camí amb durada màxima de {minuts} minuts...")

    elif opcio == "5":
        # Exemple de combinació de restriccions
        restriccions = definir_restriccions(
            avoid_cities=["Tarragona"],
            max_risc_aresta=2,
            max_duracio=14400
        )

        print("[CSP] Cercant camí amb restriccions combinades...")

    else:
        print("[ERROR] Opció no vàlida.")
        return

    # Executem CSP
    cami, estadistiques = csp_backtracking(grafo, origen, desti, restriccions)

    imprimir_cami_text(cami, estadistiques)

    # Si hi ha camí, generem la imatge
    if cami:
        titol = f"CSP: {origen} → {desti}"
        nom_fitxer = f"csp_{origen.replace(' ', '_')}_{desti.replace(' ', '_')}"
        dibujar_camino(ciutats, grafo, cami, titol=titol, nom_fitxer=nom_fitxer)


def executar_casos_prova(ciutats, grafo):
    print("\n" + "=" * 55)
    print("   EXECUCIÓ DE CASOS DE PROVA")
    print("=" * 55)

    # Casos de prova per A*
    proves_astar = [
        ("Barcelona", "Girona", "distancia"),
        ("Barcelona", "Girona", "duracio"),
        ("Barcelona", "Girona", "peatge"),
        ("Barcelona", "Girona", "risc"),
        ("Barcelona", "Girona", "personalitzat")
    ]

    for origen, desti, mode in proves_astar:
        print(f"\n[A*] {mode}: {origen} → {desti}")

        cami, estadistiques = a_estrella(ciutats, grafo, origen, desti, mode)
        imprimir_cami_text(cami, estadistiques)

        if cami:
            nom_fitxer = f"prova_astar_{mode}"
            titol = f"Prova A* ({mode})"
            dibujar_camino(ciutats, grafo, cami, titol=titol, nom_fitxer=nom_fitxer)

    # Casos de prova per CSP
    proves_csp = [
        (
            "Barcelona",
            "Figueres",
            definir_restriccions(must_visit=["Girona"]),
            "passar_per_Girona"
        ),
        (
            "Barcelona",
            "Girona",
            definir_restriccions(avoid_cities=["Blanes"]),
            "evitar_Blanes"
        ),
        (
            "Barcelona",
            "Girona",
            definir_restriccions(max_risc_aresta=2),
            "evitar_alt_risc"
        ),
        (
            "Barcelona",
            "Girona",
            definir_restriccions(max_duracio=7200),
            "durada_maxima"
        )
    ]

    for origen, desti, restriccions, nom in proves_csp:
        print(f"\n[CSP] {nom}: {origen} → {desti}")

        cami, estadistiques = csp_backtracking(grafo, origen, desti, restriccions)
        imprimir_cami_text(cami, estadistiques)

        if cami:
            nom_fitxer = f"prova_csp_{nom}"
            titol = f"Prova CSP ({nom})"
            dibujar_camino(ciutats, grafo, cami, titol=titol, nom_fitxer=nom_fitxer)


def main():
    # Carreguem les dades del JSON
    dades = cargar_datos_json("2526_GIA04_CA5_Search_data_routes.json")

    if dades is None:
        return

    # Construïm el graf a partir de les dades
    ciutats, grafo = crear_grafo(dades)

    # Menú principal del programa
    while True:
        mostrar_menu_principal()
        opcio = input("Escull una opció (1-5): ").strip()

        if opcio == "1":
            executar_astar(ciutats, grafo)

        elif opcio == "2":
            executar_csp(ciutats, grafo)

        elif opcio == "3":
            print("\nGenerant visualització del graf complet...")
            dibujar_grafo_complet(ciutats, grafo)

        elif opcio == "4":
            executar_casos_prova(ciutats, grafo)

        elif opcio == "5":
            print("Sortint del programa...")
            break

        else:
            print("[ERROR] Opció no vàlida.")


if __name__ == "__main__":
    main()