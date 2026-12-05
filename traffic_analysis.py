"""Bellman-Ford verification and simulated congestion analysis."""
from route_planner import RoadNetwork, dijkstra, sample_network

def bellman_ford(network: RoadNetwork, source: str):
    if source not in network.adj: raise KeyError(source)
    nodes = network.nodes()
    dist = {n: float("inf") for n in nodes}
    previous, trace = {}, []
    dist[source] = 0
    edges = network.roads()
    for round_no in range(1, len(nodes)):
        changed = 0
        for u, v, weight in edges:
            for a, b in ((u, v), (v, u)):
                if dist[a] != float("inf") and dist[a] + weight < dist[b]:
                    dist[b] = dist[a] + weight; previous[b] = a; changed += 1
        trace.append((round_no, changed))
        if changed == 0: break
    no_negative_cycle = True
    for u, v, weight in edges:
        for a, b in ((u, v), (v, u)):
            if dist[a] != float("inf") and dist[a] + weight < dist[b]:
                no_negative_cycle = False
    return dist, previous, trace, no_negative_cycle

def apply_congestion(network, congested_edges, factor):
    if factor < 1: raise ValueError("Congestion factor must be at least 1")
    busy = RoadNetwork()
    jammed = {tuple(sorted(edge)) for edge in congested_edges}
    for u, v, weight in network.roads():
        busy.add_road(u, v, weight * factor if tuple(sorted((u, v))) in jammed else weight)
    return busy

def compare_routes(network, source, dest, congested_edges, factor=3):
    original_path, original_cost, _ = dijkstra(network, source, dest)
    busy = apply_congestion(network, congested_edges, factor)
    busy_path, busy_cost, _ = dijkstra(busy, source, dest)
    return {"original": (original_path, original_cost), "congested": (busy_path, busy_cost),
            "delta": busy_cost - original_cost, "rerouted": original_path != busy_path}

if __name__ == "__main__":
    graph = sample_network()
    distances, _, rounds, ok = bellman_ford(graph, "Library")
    print("Bellman-Ford distances:", distances)
    print("Rounds:", rounds, "| no negative cycle:", ok)
    print("Congestion comparison:", compare_routes(graph, "Library", "Airport",
          [("Market", "Mall"), ("Mall", "Airport")], 3))
