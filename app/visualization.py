import networkx as nx
import matplotlib.pyplot as plt
import streamlit as st

def plot_flows(result):
    flows = result["flows"]

    G = nx.DiGraph()

    edges = []
    weights = []

    for (i, j), v in flows.items():
        if v > 0:
            edges.append((i, j))
            weights.append(v)

    G.add_edges_from(edges)

    pos = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(8, 5))

    # nodes
    nx.draw_networkx_nodes(G, pos, node_size=2000)

    # labels
    nx.draw_networkx_labels(G, pos)

    # edges
    nx.draw_networkx_edges(G, pos, arrowstyle='->', arrowsize=20)

    # edge labels (flow values)
    edge_labels = {(i, j): f"{int(v)}" for (i, j), v in flows.items() if v > 0}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    plt.title("Optimized Supply Chain Flow")
    plt.axis("off")
    st.pyplot(plt.gcf())