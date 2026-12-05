"""Ten unit tests for routing, connectivity, congestion, and MST contracts."""
import io,math,unittest
from route_planner import RoadNetwork,dijkstra,load_network,sample_network
from traffic_analysis import bellman_ford,compare_routes
from connectivity_module import bfs,dfs
from mst_planner import UnionFind,prim,kruskal
class TestTrafficSystem(unittest.TestCase):
 def setUp(self): self.graph=sample_network()
 def test_sample_graph_size(self):
  self.assertEqual(len(self.graph.nodes()),10); self.assertEqual(len(self.graph.roads()),14)
 def test_dijkstra_route_and_cost(self):
  path,cost,_=dijkstra(self.graph,"Library","Airport")
  self.assertEqual(path,["Library","Park","Market","Mall","Airport"]); self.assertEqual(cost,13)
 def test_dijkstra_matches_bellman_ford(self):
  _,cost,_=dijkstra(self.graph,"Library","Airport"); distances,_,_,ok=bellman_ford(self.graph,"Library")
  self.assertTrue(ok); self.assertEqual(cost,distances["Airport"])
 def test_bfs_reaches_all_nodes_and_tree_edges(self):
  order,reachable,tree=bfs(self.graph,"Library")
  self.assertEqual(len(order),10); self.assertEqual(len(reachable),10); self.assertEqual(len(tree),9)
 def test_dfs_reaches_all_nodes_and_tree_edges(self):
  order,reachable,tree=dfs(self.graph,"Library")
  self.assertEqual(len(order),10); self.assertEqual(len(reachable),10); self.assertEqual(len(tree),9)
 def test_prim_and_kruskal_agree(self):
  pe,pt=prim(self.graph); ke,kt=kruskal(self.graph)
  self.assertEqual(len(pe),9); self.assertEqual(len(ke),9); self.assertEqual(pt,33); self.assertEqual(kt,33)
 def test_disconnected_destination(self):
  g=RoadNetwork(); g.add_road("A","B",2); g.add_intersection("C")
  path,cost,_=dijkstra(g,"A","C")
  self.assertEqual(path,[]); self.assertTrue(math.isinf(cost)); self.assertEqual(len(bfs(g,"A")[1]),2)
 def test_union_find_rejects_duplicate_union(self):
  uf=UnionFind(["A","B","C"]); self.assertTrue(uf.union("A","B"))
  self.assertFalse(uf.union("B","A")); self.assertTrue(uf.union("B","C"))
 def test_congestion_reroutes_13_to_17(self):
  r=compare_routes(self.graph,"Library","Airport",[("Market","Mall"),("Mall","Airport")],3)
  self.assertEqual(r["original"][1],13); self.assertEqual(r["congested"][1],17); self.assertTrue(r["rerouted"])
 def test_csv_loader(self):
  g=load_network(io.StringIO("from,to,weight\nA,B,4\nB,C,2\n"))
  path,cost,_=dijkstra(g,"A","C"); self.assertEqual(path,["A","B","C"]); self.assertEqual(cost,6)
if __name__=="__main__": unittest.main(verbosity=2)
