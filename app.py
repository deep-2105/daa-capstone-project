"""Interactive Streamlit dashboard for the smart-city road network."""
import pandas as pd
import streamlit as st
from route_planner import dijkstra, load_network, sample_network
from traffic_analysis import bellman_ford, compare_routes
from connectivity_module import bfs, dfs
from mst_planner import prim, kruskal

st.set_page_config(page_title="Smart City Traffic Management", page_icon="🚦", layout="wide")
st.title("🚦 Smart City Traffic Management and Route Optimization")
st.caption("DAA capstone | Weighted graph algorithms | Simulated traffic only")

@st.cache_data
def get_sample():
    return sample_network()

def network_table(graph):
    return pd.DataFrame(graph.roads(), columns=["From", "To", "Cost"])

with st.sidebar:
    st.header("Road network")
    uploaded = st.file_uploader("Upload roads CSV", type=["csv"])
    if uploaded:
        try:
            graph = load_network(uploaded)
            st.success(f"Loaded {len(graph.nodes())} intersections and {len(graph.roads())} roads.")
        except Exception as exc:
            st.error(f"Could not load CSV: {exc}")
            graph = get_sample()
    else:
        graph = get_sample()
    st.caption("CSV columns: from, to, weight")
    st.metric("Intersections", len(graph.nodes()))
    st.metric("Roads", len(graph.roads()))

nodes = graph.nodes()
if not nodes:
    st.warning("Upload a network containing at least one intersection.")
    st.stop()

tab_route, tab_traffic, tab_connectivity, tab_mst, tab_data = st.tabs(
    ["Route Planning", "Traffic Analysis", "Connectivity", "Infrastructure", "Road Data"]
)

with tab_route:
    st.subheader("Dijkstra shortest route")
    c1, c2 = st.columns(2)
    source = c1.selectbox("Source", nodes, index=nodes.index("Library") if "Library" in nodes else 0)
    dest = c2.selectbox("Destination", nodes, index=nodes.index("Airport") if "Airport" in nodes else len(nodes)-1)
    if st.button("Find route", type="primary"):
        path, cost, trace = dijkstra(graph, source, dest)
        if path:
            st.success(f"{' → '.join(path)} | Total cost: {cost}")
            st.write("Settled nodes:", trace)
        else:
            st.warning("No route exists between these intersections.")
    with st.expander("Adjacency matrix"):
        matrix_nodes, matrix = graph.adjacency_matrix()
        st.dataframe(pd.DataFrame(matrix, index=matrix_nodes, columns=matrix_nodes))

with tab_traffic:
    st.subheader("Bellman-Ford verification and congestion simulation")
    source_bf = st.selectbox("Bellman-Ford source", nodes, key="bf_source")
    distances, _, rounds, ok = bellman_ford(graph, source_bf)
    st.write("No negative cycle:", ok)
    st.write("Relaxation rounds:", rounds)
    st.dataframe(pd.DataFrame([{"Intersection": k, "Cost": v} for k, v in distances.items()]))
    roads = graph.roads()
    labels = [f"{u} — {v} (cost {w})" for u, v, w in roads]
    selected = st.multiselect("Roads to jam", labels)
    factor = st.slider("Congestion multiplier", 1, 5, 3)
    jammed = [(roads[labels.index(label)][0], roads[labels.index(label)][1]) for label in selected]
    c1, c2 = st.columns(2)
    jam_source = c1.selectbox("Trip source", nodes, key="jam_source")
    jam_dest = c2.selectbox("Trip destination", nodes, key="jam_dest")
    if st.button("Compare original and congested routes"):
        st.json(compare_routes(graph, jam_source, jam_dest, jammed, factor))

with tab_connectivity:
    st.subheader("BFS and DFS traversal")
    start = st.selectbox("Start intersection", nodes, key="traversal_start")
    left, right = st.columns(2)
    for container, title, function in ((left, "BFS", bfs), (right, "DFS", dfs)):
        order, reachable, tree = function(graph, start)
        container.markdown(f"**{title} visit order**")
        container.write(" → ".join(order))
        container.metric("Reachable", f"{len(reachable)}/{len(nodes)}")
        container.metric("Discovery-tree edges", len(tree))

with tab_mst:
    st.subheader("Minimum spanning tree")
    start = st.selectbox("Prim starting node", nodes, key="prim_start")
    left, right = st.columns(2)
    try:
        p_edges, p_total = prim(graph, start)
        k_edges, k_total = kruskal(graph)
        left.metric("Prim total", p_total)
        right.metric("Kruskal total", k_total)
        st.success("Both algorithms agree." if p_total == k_total else "Totals differ — inspect the network.")
        st.dataframe(pd.DataFrame(p_edges, columns=["From", "To", "Cost"]))
    except ValueError as exc:
        st.error(str(exc))

with tab_data:
    st.subheader("Road list")
    st.dataframe(network_table(graph), use_container_width=True)
    st.download_button("Download current roads CSV", network_table(graph).to_csv(index=False),
                       file_name="road_network.csv", mime="text/csv")
