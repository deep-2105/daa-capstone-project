# Algorithm Reference

## Dijkstra
Uses a min-priority queue to repeatedly finalize the unsettled node with the lowest known distance. The implementation requires non-negative edge weights and reconstructs the route through predecessor links.

## Bellman-Ford
Relaxes every directed interpretation of each undirected road up to V−1 rounds. It stops early when a round makes no changes and performs a final pass to detect a reachable negative cycle.

## BFS and DFS
BFS uses a FIFO queue and explores neighbors level by level. DFS uses an explicit stack and explores deeper branches before backtracking. Both return a discovery tree.

## Prim
Starts from one node and expands the current tree using the least-weight frontier edge.

## Kruskal
Sorts roads by weight and uses Disjoint Set Union (path compression and union by rank) to add only edges that connect separate components.

## Complexity
For V vertices and E edges: BFS/DFS O(V+E), Bellman-Ford O(VE), Dijkstra with a binary heap and adjacency list O((V+E) log V), Prim O(E log V), and Kruskal O(E log E).
