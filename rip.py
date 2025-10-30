from common import build_sample_graph, print_routing_table, draw_graph
from copy import deepcopy

INFINITY = 16

def initialize_tables(G):
    dv = {}
    for r in G.nodes():
        dv[r] = {}
        dv[r][r] = (0, r)
        for nbr in G.neighbors(r):
            cost = int(G[r][nbr].get("weight", 1))
            dv[r][nbr] = (cost, nbr)
    return dv

def rip_converge(G, dv, max_iters=50):
    for it in range(1, max_iters+1):
        changed = False
        new_dv = deepcopy(dv)
        for r in G.nodes():
            for nbr in G.neighbors(r):
                nbr_tbl = dv[nbr]
                link_cost = int(G[r][nbr].get("weight", 1))
                for dest, (nbr_cost, _) in nbr_tbl.items():
                    candidate = min(INFINITY, link_cost + nbr_cost)
                    cur_cost, _ = new_dv[r].get(dest, (INFINITY, None))
                    if candidate < cur_cost:
                        new_dv[r][dest] = (candidate, nbr)
                        changed = True
        dv = new_dv
        if not changed:
            print(f"Converged in {it} iterations.")
            break
    return dv

def main():
    G = build_sample_graph()
    draw_graph(G, "Initial Network Topology (RIP)")
    dv = initialize_tables(G)
    dv = rip_converge(G, dv)
    for r in G.nodes():
        print_routing_table(f"RIP table at {r}", dv[r])

if __name__ == "__main__":
    main()
