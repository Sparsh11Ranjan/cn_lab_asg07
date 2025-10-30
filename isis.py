import networkx as nx
from common import build_sample_graph, print_routing_table, draw_graph

def flood_link_state(G):
    """Every router learns the full topology."""
    return {r: G for r in G.nodes()}

def spf_table(lsdb, src):
    distances, paths = nx.single_source_dijkstra(lsdb, src, weight="weight")
    table = {}
    for dest, path in paths.items():
        nh = path[1] if len(path) > 1 else src
        table[dest] = (int(distances[dest]), nh)
    return table, paths

def main():
    G = build_sample_graph()
    draw_graph(G, "IS-IS Topology")

    lsdbs = flood_link_state(G)
    for r, lsdb in lsdbs.items():
        table, paths = spf_table(lsdb, r)
        print_routing_table(f"IS-IS table at {r}", table)

        # highlight shortest path tree
        edges = []
        for path in paths.values():
            edges += list(zip(path[:-1], path[1:]))
        draw_graph(G, f"IS-IS SPF Tree for {r}", path_edges=edges)

if __name__ == "__main__":
    main()
