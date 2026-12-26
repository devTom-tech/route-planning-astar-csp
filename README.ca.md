# Planificació de Rutes a Catalunya
## AC5 – Algorismes de cerca | GIA04 – Sistemes basats en el coneixement

---

## Descripció del projecte

Aquest projecte implementa dos algorismes de cerca per trobar camins òptims en un mapa de carreteres de Catalunya:

- **A\*** (A-estrella): troba el camí òptim minimitzant distància, durada, peatge, risc, o una combinació.
- **CSP** (Constraint Satisfaction Problem): troba un camí vàlid que satisfà restriccions com passar per certes ciutats, evitar-ne d'altres, limitar la durada, etc.

El dataset conté **22 ciutats** i **143 connexions dirigides** de Catalunya.

---

## Requisits

- **Python 3.8 o superior**

### Biblioteques necessàries

```
networkx
matplotlib
```

---

## Instal·lació

```bash
pip install networkx matplotlib
```

---

## Estructura del projecte

```
projecte_rutes/
│
├── main.py               # Menú principal i punt d'entrada
├── datos.py              # Càrrega del JSON i construcció del graf
├── a_star.py             # Implementació de l'algorisme A*
├── csp.py                # Implementació del CSP per backtracking
├── visualizacion.py      # Visualització del graf amb NetworkX + Matplotlib
├── 2526_GIA04_CA5_Search_data_routes.json   # Dataset de ciutats i carreteres
└── README.md             # Aquest fitxer
```

---

## Com executar

```bash
python main.py
```

S'obrirà un menú interactiu per consola. Les imatges PNG es guarden automàticament a la mateixa carpeta.

---

## Exemples d'ús

### A* – Camí més curt (distància)
```
Escull una opció: 1
Mode: 1 (Camí més curt)
Origen: Barcelona
Destí: Girona
→ Resultat: Barcelona → Granollers → Vic → Girona (aprox. 103 km)
```

### A* – Camí personalitzat
```
Escull una opció: 1
Mode: 5 (Personalitzat)
Origen: Reus
Destí: Figueres
→ Combina distància (40%), durada (30%), risc (20%), peatge (10%)
```

### CSP – Passar per Girona
```
Escull una opció: 2
Tipus: 1 (Passar per una ciutat obligatòria)
Origen: Barcelona
Destí: Figueres
Ciutat obligatòria: Girona
→ Resultat: camí que inclou Girona
```

### Casos de prova automàtics
```
Escull una opció: 4
→ Executa 10 casos de prova i guarda les imatges
```

---

## Modes de cerca A*

| Mode | Optimitza | Heurística |
|------|-----------|------------|
| distancia | Metres | Haversine (admissible) |
| duracio | Segons | h=0 (Dijkstra) |
| peatge | Euros | h=0 (Dijkstra) |
| risc | Nivell de risc | h=0 (Dijkstra) |
| personalitzat | Funció combinada | Haversine normalitzada × 0.4 |

---

## Restriccions CSP disponibles

| Restricció | Descripció |
|------------|-----------|
| `must_visit` | Llista de ciutats per les quals cal passar |
| `avoid_cities` | Llista de ciutats que cal evitar |
| `max_risc_aresta` | Risc màxim per carretera (1=low, 2=medium, 3=high) |
| `max_duracio` | Durada total màxima en segons |
| `max_risc_total` | Risc acumulat màxim |

---

## Notes

- El dataset és dirigit: A→B no implica B→A.
- Distàncies en metres, durades en segons.
- Les imatges PNG es generen automàticament en executar cerca.
