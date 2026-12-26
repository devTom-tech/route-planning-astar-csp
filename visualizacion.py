import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


def crear_graf_networkx(ciutats, grafo):
    # Creem un graf dirigit perquè les connexions del JSON també són dirigides
    G = nx.DiGraph()

    # Afegim les ciutats com a nodes
    for nom, coord in ciutats.items():
        G.add_node(nom, lat=coord["lat"], lon=coord["lon"])

    # Afegim les connexions com a arestes
    for origen, veins in grafo.items():
        for aresta in veins:
            G.add_edge(
                origen,
                aresta["to"],
                distance=aresta["distance"],
                duration=aresta["duration"],
                toll=aresta["toll"],
                risk=aresta["risk"]
            )

    # Fem servir longitud i latitud per col·locar les ciutats al dibuix
    pos = {}

    for nom, coord in ciutats.items():
        pos[nom] = (coord["lon"], coord["lat"])

    return G, pos


def dibujar_camino(ciutats, grafo, cami, titol="Camí trobat", nom_fitxer=None):
    # Convertim el nostre graf a un graf de NetworkX per poder dibuixar-lo
    G, pos = crear_graf_networkx(ciutats, grafo)

    # Assignem un color a cada node segons si forma part del camí
    color_nodes = []

    for node in G.nodes():
        if cami and node == cami[0]:
            color_nodes.append("#2ecc71")    # Origen
        elif cami and node == cami[-1]:
            color_nodes.append("#e74c3c")    # Destí
        elif cami and node in cami:
            color_nodes.append("#f39c12")    # Ciutats del camí
        else:
            color_nodes.append("#85c1e9")    # Altres ciutats

    # Guardem les arestes que formen part del camí solució
    arestes_cami = set()

    if cami:
        for i in range(len(cami) - 1):
            arestes_cami.add((cami[i], cami[i + 1]))

    # Separem les arestes normals de les arestes del camí
    arestes_normals = []
    arestes_solucio = []

    for u, v in G.edges():
        if (u, v) in arestes_cami:
            arestes_solucio.append((u, v))
        else:
            arestes_normals.append((u, v))

    # Creem la figura
    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_title(titol, fontsize=14, fontweight="bold", pad=15)

    # Dibuixem les arestes normals
    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=arestes_normals,
        edge_color="#bdc3c7",
        arrows=True,
        arrowsize=10,
        width=0.8,
        alpha=0.6,
        ax=ax,
        connectionstyle="arc3,rad=0.1"
    )

    # Dibuixem les arestes del camí ressaltades
    if arestes_solucio:
        nx.draw_networkx_edges(
            G,
            pos,
            edgelist=arestes_solucio,
            edge_color="#c0392b",
            arrows=True,
            arrowsize=20,
            width=3.0,
            ax=ax,
            connectionstyle="arc3,rad=0.1"
        )

    # Dibuixem els nodes
    nx.draw_networkx_nodes(
        G,
        pos,
        node_color=color_nodes,
        node_size=400,
        ax=ax
    )

    # Dibuixem els noms de les ciutats
    nx.draw_networkx_labels(
        G,
        pos,
        font_size=7,
        font_weight="bold",
        ax=ax
    )

    # Llegenda del gràfic
    llegenda = [
        mpatches.Patch(color="#2ecc71", label="Origen"),
        mpatches.Patch(color="#e74c3c", label="Destí"),
        mpatches.Patch(color="#f39c12", label="Ciutats del camí"),
        mpatches.Patch(color="#85c1e9", label="Altres ciutats"),
        mpatches.Patch(color="#c0392b", label="Camí solució")
    ]

    ax.legend(handles=llegenda, loc="lower left", fontsize=8)

    # Mostrem els eixos com a coordenades geogràfiques
    ax.set_xlabel("Longitud", fontsize=9)
    ax.set_ylabel("Latitud", fontsize=9)
    ax.tick_params(left=True, bottom=True, labelleft=True, labelbottom=True)

    plt.tight_layout()

    # Si no s'indica nom de fitxer, en generem un automàticament
    if nom_fitxer is None:
        if cami:
            nom_fitxer = f"cami_{cami[0].replace(' ', '_')}_{cami[-1].replace(' ', '_')}"
        else:
            nom_fitxer = "graf_buit"

    # Guardem la imatge en format PNG
    ruta_png = f"{nom_fitxer}.png"
    plt.savefig(ruta_png, dpi=150, bbox_inches="tight")
    print(f"[OK] Imatge guardada: {ruta_png}")

    plt.close()

    return ruta_png


def dibujar_grafo_complet(ciutats, grafo, nom_fitxer="graf_complet"):
    # Dibuixem el graf sense cap camí ressaltat
    return dibujar_camino(
        ciutats,
        grafo,
        cami=[],
        titol="Graf complet de Catalunya",
        nom_fitxer=nom_fitxer
    )


def imprimir_cami_text(cami, estadistiques):
    # Si no hi ha camí, mostrem un missatge i sortim
    if cami is None:
        print("  No s'ha trobat cap camí.")
        return

    print("\n" + "=" * 55)
    print(f"  CAMÍ TROBAT ({len(cami)} ciutats):")
    print("  " + " → ".join(cami))
    print("=" * 55)

    if estadistiques:
        # Convertim les unitats per mostrar-les de forma més clara
        dist_km = estadistiques["distancia"] / 1000
        dur_min = estadistiques["duracio"] / 60
        peatge = estadistiques["peatge"]
        risc = estadistiques["risc"]

        print(f"  Distància total:  {dist_km:.1f} km")
        print(f"  Durada estimada:  {dur_min:.1f} min")
        print(f"  Peatge total:     {peatge:.2f} €")
        print(f"  Risc acumulat:    {risc} (1=low, 2=med, 3=high per tram)")

        if "nodes_explorats" in estadistiques:
            print(f"  Nodes explorats:  {estadistiques['nodes_explorats']}")

    print("=" * 55 + "\n")