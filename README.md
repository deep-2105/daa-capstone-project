# Smart City Traffic Management and Route Optimization System

**DAA Capstone Project | ENCA351 | K.R. Mangalam University**

A graph-algorithm based traffic and infrastructure planning prototype. It models a sample city as a weighted, undirected graph and demonstrates shortest-path routing, congestion simulation, connectivity traversal, and minimum spanning tree planning.

## Student details

| Field | Details |
|---|---|
| Student | Deep Sharma |
| Roll number | 2401201211 |
| Programme | BCA (AI & DS) |
| Section | C |
| Submitted to | Anvi Aggarwal |
| Course code | ENCA351 (2026–27) |

## Features
- Road-network model with weighted intersections and roads.
- Dijkstra shortest-route calculation.
- Bellman-Ford shortest-path verification and negative-cycle detection.
- Congestion simulation with traffic multipliers and route comparison.
- BFS and DFS traversal.
- Prim and Kruskal minimum spanning tree algorithms.
- Reproducible performance experiments.
- Streamlit dashboard for route planning, traffic analysis, connectivity, infrastructure and road data.
- Unit tests for core algorithm contracts.

> Academic simulation only: traffic conditions are synthetic; no live traffic feed, GPS or real-time city infrastructure is connected.

## Setup

Python 3.10+ recommended.

```bash
git clone https://github.com/deep-2105/daa-capstone-project.git
cd daa-capstone-project
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python route_planner.py
python traffic_analysis.py
python connectivity_module.py
python mst_planner.py
python run_scenarios.py
python -m unittest -v
streamlit run app.py
```

## Experiments

```bash
python run_experiments.py
python make_plots.py
```

The experiment runner generates benchmark CSVs for seeded connected graphs and cross-checks Prim/Kruskal and Dijkstra/Bellman-Ford results. Timings vary by machine.

## Expected sample checks
- Library → Airport shortest route: Library → Park → Market → Mall → Airport, cost 13.
- Simulating congestion on Market–Mall and Mall–Airport changes the route and cost to 17.
- BFS and DFS from Library reach all 10 sample intersections.
- Prim and Kruskal each produce a 9-edge MST with total weight 33.
- Ten unit tests are included.

## Complexity

| Algorithm | Time |
|---|---|
| BFS / DFS | O(V + E) |
| Dijkstra (binary heap, adjacency list) | O((V + E) log V) |
| Bellman-Ford | O(VE) |
| Prim (heap) | O(E log V) |
| Kruskal | O(E log E) |

See `docs/ALGORITHMS.md` and `docs/TESTING.md` for details. Review the implementation and run the tests before presenting or submitting.
