"""Generate seeded sparse graphs and benchmark core algorithms."""
import csv,random,time,tracemalloc
from pathlib import Path
from route_planner import RoadNetwork,dijkstra
from traffic_analysis import bellman_ford
from connectivity_module import bfs,dfs
from mst_planner import prim,kruskal

SIZES=(10,25,50,100,150,200)
def generated_graph(n,seed=351):
    rng=random.Random(seed+n); graph=RoadNetwork(); nodes=[f"N{i:03d}" for i in range(n)]
    for node in nodes: graph.add_intersection(node)
    for i in range(1,n): graph.add_road(nodes[i],nodes[rng.randrange(i)],rng.randint(1,9))
    target=min(n*(n-1)//2,(n-1)+n//2)
    existing={tuple(sorted((u,v))) for u,v,_ in graph.roads()}
    while len(existing)<target:
        u,v=rng.sample(nodes,2); edge=tuple(sorted((u,v)))
        if edge not in existing: existing.add(edge); graph.add_road(u,v,rng.randint(1,9))
    return graph
def measure(fn,repeats=25):
    samples=[]
    for _ in range(repeats):
        start=time.perf_counter(); fn(); samples.append(time.perf_counter()-start)
    return min(samples)
def peak_kb(fn):
    tracemalloc.start(); fn(); _,peak=tracemalloc.get_traced_memory(); tracemalloc.stop()
    return round(peak/1024,2)
def main():
    times=[]; memory=[]
    for n in SIZES:
        g=generated_graph(n); src,dst=g.nodes()[0],g.nodes()[-1]
        jobs={"BFS":lambda:bfs(g,src),"DFS":lambda:dfs(g,src),
              "Dijkstra":lambda:dijkstra(g,src,dst),"Bellman-Ford":lambda:bellman_ford(g,src),
              "Prim":lambda:prim(g),"Kruskal":lambda:kruskal(g)}
        times.append({"intersections":n,"roads":len(g.roads()),**{k:measure(v) for k,v in jobs.items()}})
        memory.append({"intersections":n,**{k:peak_kb(v) for k,v in jobs.items()}})
        assert prim(g)[1]==kruskal(g)[1]
        assert dijkstra(g,src,dst)[1]==bellman_ford(g,src)[0][dst]
    out=Path(__file__).parent/"data"; out.mkdir(exist_ok=True)
    for name,rows in (("benchmark_times.csv",times),("benchmark_memory.csv",memory)):
        with (out/name).open("w",newline="",encoding="utf-8") as f:
            writer=csv.DictWriter(f,fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows)
    print("Benchmark CSV files written to data/. Cross-checks passed.")
if __name__=="__main__": main()
