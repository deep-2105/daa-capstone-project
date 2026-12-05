"""Breadth-first and depth-first graph traversal."""
from collections import deque
from route_planner import sample_network

def bfs(network, start):
    if start not in network.adj: raise KeyError(start)
    order, seen, tree = [], {start}, []
    queue = deque([start])
    while queue:
        u = queue.popleft(); order.append(u)
        for v in sorted(network.adj[u]):
            if v not in seen:
                seen.add(v); tree.append((u, v)); queue.append(v)
    return order, seen, tree

def dfs(network, start):
    if start not in network.adj: raise KeyError(start)
    order, seen, tree = [], set(), []
    stack = [(start, None)]
    while stack:
        u, parent = stack.pop()
        if u in seen: continue
        seen.add(u); order.append(u)
        if parent is not None: tree.append((parent, u))
        for v in sorted(network.adj[u], reverse=True):
            if v not in seen: stack.append((v, u))
    return order, seen, tree

if __name__ == "__main__":
    graph = sample_network()
    for name, fn in (("BFS", bfs), ("DFS", dfs)):
        order, reachable, tree = fn(graph, "Library")
        print(f"{name}: {' -> '.join(order)}")
        print(f"Reachable: {len(reachable)}/{len(graph.nodes())}; tree edges: {len(tree)}")
