# wall_invariance.py TAG [TAG...] -- for a straight-arm basis: (1) find the nearly-collinear pairs (m, j): critical
# value c_m within 0.05*spacing of the open segment [x0, c_j] (the wall this chamber is close to); (2) for every
# pair (factor m, cusp factor j) test whether the far-based cusp free factor X_j is invariant under the Artin action
# of the full loop braid beta_m (X_j . beta_m == X_j as subgroups of F_n; Stallings membership).  Prints the
# invariance matrix rows = cusp factors, cols = all factors (1 = invariant), and the verdict at the wall pairs.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "R1-clean-chain"))
import chain, freegrp as F
from sa_chain import load
def invariant(n, X, braid):
    adj = F.core_graph(n, X)
    img = [F.act(n, x, braid) for x in X]
    if not all(F.contains(adj, w) for w in img): return 0
    adj2 = F.core_graph(n, img)
    return 1 if all(F.contains(adj2, w) for w in X) else 0
for tag in sys.argv[1:]:
    d = load(tag); n = d["n"]; cv = [complex(a, b) for a, b in d["critical_values"]]
    x0 = complex(float(eval(d["x0re"])), float(eval(d["x0im"])))
    sp = d["spacing"]
    def sd(P, A, B):
        AB = B - A; t0 = ((P - A) * AB.conjugate()).real / abs(AB) ** 2; t0 = min(max(t0, 0), 1); return abs(P - (A + t0 * AB))
    walls = [(m, j) for m in range(len(cv)) for j in range(len(cv)) if m != j and sd(cv[m], x0, cv[j]) < 0.05 * sp]
    kinds = [pc["expsum"] for pc in d["pieces"]]
    cusps = [pc for pc in d["pieces"] if pc["expsum"] != 2]
    rows = []
    for pc in cusps:
        X = chain.factor_gens(n, pc)
        rows.append([invariant(n, X, d["words"][m]) for m in range(len(d["words"]))])
    print(f"{tag}: kinds={kinds} walls (m on [x0,c_j]) = {[(m, kinds[m], j, kinds[j]) for m, j in walls]}")
    for pc, r in zip(cusps, rows):
        S = F.cluster(F.core_graph(n, chain.factor_gens(n, pc)), n)
        print(f"   cusp factor {pc['braid']} cluster {S}: invariant under beta_m for m = {[m for m in range(len(r)) if r[m]]}")
    for m, j in walls:
        if kinds[j] != 2:
            jj = [k for k, pc in enumerate(cusps) if pc["braid"] == j][0]
            print(f"   WALL ({m}:{'node' if kinds[m]==2 else 'cusp'}, cusp {j}): X_j invariant under beta_m: {bool(rows[jj][m])}")
        else:
            print(f"   WALL ({m}:{'node' if kinds[m]==2 else 'cusp'}, node {j}): (node arm sweeps over c_m; cusp tree unaffected unless m is a cusp)")
