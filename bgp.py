from copy import deepcopy
from common import draw_graph
import networkx as nx

def build_as_topology():
    return {
        "AS1": ["AS2"],
        "AS2": ["AS1", "AS3", "AS4"],
        "AS3": ["AS2", "AS4"],
        "AS4": ["AS2", "AS3"]
    }

def bgp_converge(neighbors, origin_as="AS1", prefix="10.0.0.0/24", max_iters=20):
    tables = {asn: {} for asn in neighbors}
    tables[origin_as][prefix] = ([origin_as], None)
    for it in range(1, max_iters+1):
        changed = False
        new_tables = deepcopy(tables)
        for asn in neighbors:
            adv = tables[asn].get(prefix)
            if not adv: continue
            path, _ = adv
            for nbr in neighbors[asn]:
                if nbr in path:  # loop prevention
                    continue
                cand = path + [nbr]
                cur = new_tables[nbr].get(prefix)
                if (cur is None) or (len(cand) < len(cur[0])):
                    new_tables[nbr][prefix] = (cand, asn)
                    changed = True
        tables = new_tables
        if not changed:
            print(f"BGP converged in {it} iterations.")
            break
    return tables

def main():
    topo = build_as_topology()
    # Draw the AS graph
    G = nx.Graph()
    for a, nbrs in topo.items():
        for n in nbrs:
            G.add_edge(a, n)
    draw_graph(G, "AS-Level Topology (BGP)")

    tables = bgp_converge(topo)
    for asn, routes in tables.items():
        for prefix, (path, nh) in routes.items():
            print(f"{asn}: {prefix} via {path} next-hop={nh}")

if __name__ == "__main__":
    main()
