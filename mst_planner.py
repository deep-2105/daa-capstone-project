"""Minimum spanning tree algorithms: Prim and Kruskal."""
import heapq
from route_planner import sample_network

class UnionFind:
    def __init__(self, items):
        self.parent = {x: x for x in items}; self.rank = {x: 0 for x in items}
    def find(self, x):
        if self.parent[x] != x: self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b: return False
        if self.rank[a] < self.rank[b]: a, b = b, a
        self.parent[b] = a
        if self.rank[a] == self.rank[b]: self.rank[a] += 1
        return True

def prim(network, start=None):
    nodes=network.nodes()
    if not nodes: return [],0
    start=start or nodes[0]
    if start not in network.adj: raise KeyError(start)
    visited={start}; edges=[]; total=0
    heap=[(w,start,v) for v,w in network.adj[start].items()]; heapq.heapify(heap)
    while heap and len(visited)<len(nodes):
        weight,u,v=heapq.heappop(heap)
        if v in visited: continue
        visited.add(v); edges.append((u,v,weight)); total+=weight
        for nxt,cost in network.adj[v].items():
            if nxt not in visited: heapq.heappush(heap,(cost,v,nxt))
    if len(visited)!=len(nodes): raise ValueError("Network is disconnected; no spanning tree exists")
    return edges,total

def kruskal(network):
    nodes=network.nodes(); uf=UnionFind(nodes); edges=[]; total=0
    for u,v,w in sorted(network.roads(),key=lambda e:(e[2],e[0],e[1])):
        if uf.union(u,v):
            edges.append((u,v,w)); total+=w
            if len(edges)==max(0,len(nodes)-1): break
    if len(edges)!=max(0,len(nodes)-1): raise ValueError("Network is disconnected; no spanning tree exists")
    return edges,total

if __name__=="__main__":
    graph=sample_network()
    print("Prim:",prim(graph)); print("Kruskal:",kruskal(graph))
