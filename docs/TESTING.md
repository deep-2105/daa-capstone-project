# Testing

Run:

```bash
python -m unittest -v
```

The ten unit tests cover sample graph size, Dijkstra's expected route and cost, Bellman-Ford parity, BFS and DFS reachability/tree size, Prim/Kruskal parity, disconnected destination behavior, Union-Find behavior, congestion rerouting, and CSV loading.

For a fresh performance dataset:

```bash
python run_experiments.py
python make_plots.py
```

Performance timings are environment-dependent and are not used as strict unit-test assertions.
