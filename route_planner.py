"""Weighted road-network model and Dijkstra shortest paths."""
from __future__ import annotations
import csv
import heapq
from pathlib import Path

class RoadNetwork:
    def __init__(self):
        self.adj = {}
    def add_intersection(self, name):
        self.adj.setdefault(str(name), {})
    def add_road(self, u, v, weight):
        weight = float(weight)
        if weight < 0:
            raise ValueError("Dijkstra road weights must be non-negative")
        self.add_intersection(u); self.add_intersection(v)
        self.adj[str(u)][str(v)] = weight
        self.adj[str(v)][str(u)] = weight
    def nodes(self):
        return sorted(self.adj)
    def roads(self):
        return [(u, v, w) for u in sorted(self.adj) for v, w in sorted(self.adj[u].items()) if u < v]
    def adjacency_matrix(self):
        nodes = self.nodes()
        matrix = [[0 if u == v else self.adj[u].get(v, 0) for v in nodes] for u in nodes]
        return nodes, matrix

def load_network(source):
    graph = RoadNetwork()
    if hasattr(source, "read"):
        rows = csv.DictReader(source)
        for row in rows:
            graph.add_road(row["from"], row["to"], float(row["weight"]))
    else:
        with open(source, newline="", encoding="utf-8") as handle:
            rows = csv.DictReader(handle)
            for row in rows:
                graph.add_road(row["from"], row["to"], float(row["weight"]))
    return graph

def dijkstra(network, source, dest):
    if source not in network.adj or dest not in network.adj:
        raise KeyError("Source and destination must exist in the network")
    dist = {n: float("inf") for n in network.nodes()}
    previous, settled, trace = {}, set(), []
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        cost, u = heapq.heappop(heap)
        if u in settled: continue
        settled.add(u); trace.append(u)
        if u == dest: break
        for v, weight in network.adj[u].items():
            candidate = cost + weight
            if candidate < dist[v]:
                dist[v] = candidate; previous[v] = u
                heapq.heappush(heap, (candidate, v))
    if dist[dest] == float("inf"): return [], float("inf"), trace
    path, node = [], dest
    while node != source:
        path.append(node); node = previous[node]
    path.append(source)
    return path[::-1], dist[dest], trace

def sample_network():
    return load_network(Path(__file__).parent / "data" / "sample_roads.csv")

if __name__ == "__main__":
    graph = sample_network()
    path, cost, trace = dijkstra(graph, "Library", "Airport")
    print(f"Intersections: {len(graph.nodes())}; roads: {len(graph.roads())}")
    print("Shortest route:", " -> ".join(path), "| cost:", cost)
    print("Settled:", trace)
