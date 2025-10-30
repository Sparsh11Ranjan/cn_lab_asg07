import networkx as nx
from common import build_sample_graph, print_routing_table, draw_graph

def shortest_paths_from(G, src):
    distances, paths = nx.single_source_dijkstra(G, src, weight="weight")
    table = {}
    for dest, path in paths.items():
        nh = path[1] if len(path) > 1 else src
        table[dest] = (int(distances[dest]), nh)
    return table, paths

def main():
    G = build_sample_graph()
    draw_graph(G, "OSPF Network Topology")

    for r in G.nodes():
        table, paths = shortest_paths_from(G, r)
        print_routing_table(f"OSPF table at {r}", table)

        # Highlight router's SPF tree (edges from its shortest paths)
        edges = []
        for path in paths.values():
            edges += list(zip(path[:-1], path[1:]))
        draw_graph(G, f"OSPF SPF Tree for {r}", path_edges=edges)

if __name__ == "__main__":
    main()
