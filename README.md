# Catalonia Route Planner

**What does avoiding a €6.20 toll cost in travel time?** In this dataset, the zero-toll route from Barcelona to Girona takes an extra **130.4 minutes**. This Python project compares route choices across a directed network of 22 cities and 143 road connections.

[Documentació original en català](README.ca.md)

## Barcelona → Girona

| A* objective | Distance | Estimated time | Tolls | Cumulative risk score |
|---|---:|---:|---:|---:|
| Minimise travel time | 102.0 km | 80.0 min | €6.20 | 1 |
| Minimise tolls | 215.2 km | 210.4 min | €0.00 | 6 |

The trip takes 2.63 times as long when prioritising tolls. Fuel costs are excluded. Risk scores add the road ratings along each route and are not probabilities. These are results from the bundled coursework dataset, not live travel estimates.

![Barcelona to Girona route prioritising zero tolls](examples/toll-free.png)

## Run locally

From the project directory, with Python 3 installed, run

```bash
python -m pip install -r requirements.txt
python main.py
```

The menu is in Catalan. Choose **4** to reproduce the five A* and four constraint examples and save PNG maps in the working directory. Choose **5** to exit.

| Option | Method |
|---|---|
| 1 | A* search by distance, travel time, tolls, risk or a weighted combination |
| 2 | Backtracking search for a feasible route with required stops, excluded cities or limits on time and risk |
| 3 | Draw the full network with NetworkX and Matplotlib |

The constraint solver returns a feasible route when one is found. It does not rank all feasible alternatives. Roads are directed, so a return trip can follow a different path.

## Project background

University coursework for GIA04, Knowledge-Based Systems, AC5. The original source code, dataset and Catalan documentation are included.

Projecte en Python per a la planificació de rutes en un graf de carreteres de Catalunya mitjançant A*, CSP i una funció de cost multicriteri.
