# wall_compare.py TAG_A TAG_B -- compare the far-based cusp free factors X_t of two straight-arm bases (as subgroups of
# F_n, via Stallings core graphs) and print, for each cusp factor of A, whether the SAME subgroup occurs among the
# cusp factors of B; also which factors changed. Used for the nearly-collinear pairs colA/colB (one wall crossing).
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "R1-clean-chain"))
import chain, freegrp as F
from sa_chain import load
def canon(n, gens):
    adj = F.core_graph(n, gens)
    # canonical form: BFS relabel from root 0 with sorted labels
    order = {0: 0}; queue = [0]
    while queue:
        v = queue.pop(0)
        for a in sorted(adj[v]):
            u = adj[v][a]
            if u not in order:
                order[u] = len(order); queue.append(u)
    return tuple(sorted((order[v], a, order[u]) for v, d in enumerate(adj) for a, u in d.items()))
A, B = load(sys.argv[1]), load(sys.argv[2]); n = A["n"]
def cusp_factors(d):
    return [(pc["braid"], sorted(F.cluster(F.core_graph(n, chain.factor_gens(n, pc)), n)), canon(n, chain.factor_gens(n, pc)))
            for pc in d["pieces"] if pc["expsum"] != 2]
def node_factors(d):
    return [(pc["braid"], sorted(F.cluster(F.core_graph(n, chain.factor_gens(n, pc)), n)), canon(n, chain.factor_gens(n, pc)))
            for pc in d["pieces"] if pc["expsum"] == 2]
ca, cb = cusp_factors(A), cusp_factors(B); na, nb = node_factors(A), node_factors(B)
print(f"{sys.argv[1]} vs {sys.argv[2]}: n={n}; factor order A={[pc['expsum'] for pc in A['pieces']]} B={[pc['expsum'] for pc in B['pieces']]}")
same_c = sum(1 for (_, S, k) in ca if any(k == k2 for (_, _, k2) in cb))
same_n = sum(1 for (_, S, k) in na if any(k == k2 for (_, _, k2) in nb))
print(f"   cusp factors equal as subgroups: {same_c}/{len(ca)}   node factors equal: {same_n}/{len(na)}")
for (i, S, k) in ca:
    if not any(k == k2 for (_, _, k2) in cb):
        print(f"   cusp factor {i} (cluster {S}) of A has NO equal subgroup in B; B cusp clusters {[S2 for (_, S2, _) in cb]}")
for (i, S, k) in na:
    if not any(k == k2 for (_, _, k2) in nb):
        print(f"   node factor {i} (cluster {S}) of A has NO equal subgroup in B")
