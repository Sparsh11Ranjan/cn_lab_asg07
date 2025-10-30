import networkx as nx
import matplotlib.pyplot as plt

def build_sample_graph():
    """Create a weighted undirected graph representing routers."""
    G = nx.Graph()
    G.add_weighted_edges_from([
        ("R1", "R2", 1),
        ("R2", "R3", 2),
        ("R3", "R4", 1),
        ("R4", "R5", 3),
        ("R1", "R5", 5),
        ("R2", "R5", 2),
    ])
    return G

def print_routing_table(title, table):
    """Nicely print routing table info."""
    print(f"\n== {title} ==")
    print(f"{'Dest':<6} {'Cost':<6} {'Next/Path'}")
    for d, info in sorted(table.items()):
        if isinstance(info, tuple):
            cost, nh = info
            print(f"{d:<6} {cost:<6} {nh}")
        else:
            path = info
            cost = len(path) - 1 if path else 0
            print(f"{d:<6} {cost:<6} {path}")

def draw_graph(G, title="Network Topology", path_edges=None):
    """
    Draws the network graph with optional highlighted path edges.
    path_edges: list of tuples (u, v) to highlight in red.
    """
    pos = nx.spring_layout(G, seed=42)  # consistent layout
    plt.figure(figsize=(6,5))
    nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=1000, font_weight="bold")
    labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    if path_edges:
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=3, edge_color="r")

    plt.title(title)
    plt.tight_layout()
    plt.show()
