# wall_move.py TAG [TAG...] -- combinatorial wall crossing: for each nearly-collinear pair (m on [x0, c_j]) of a
# straight-arm basis, the adjacent chamber's basis is the Hurwitz move of the factors of j and m (adjacent in the
# argument order): the factor of j is conjugated by the factor of m (W2's chain.Basis.move, factor transport
# X_j -> X_j . beta_m^{+-1}).  Prints the node/cusp clusters at the wall, whether X_j changes as a subgroup, and
# the chain index of the moved basis for every base sheet (both move directions).  No sirocco call.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "R1-clean-chain"))
import chain, freegrp as F
from sa_chain import load
def clusters_of(n, pieces):
    return {pc["braid"]: F.cluster(F.core_graph(n, chain.factor_gens(n, pc)), n) for pc in pieces}
for tag in sys.argv[1:]:
    d = load(tag); n = d["n"]; cv = [complex(a, b) for a, b in d["critical_values"]]
    x0 = complex(float(eval(d["x0re"])), float(eval(d["x0im"]))); sp = d["spacing"]
    def sd(P, A, B):
        AB = B - A; t0 = ((P - A) * AB.conjugate()).real / abs(AB) ** 2; t0 = min(max(t0, 0), 1); return abs(P - (A + t0 * AB))
    walls = [(m, j) for m in range(len(cv)) for j in range(len(cv)) if m != j and sd(cv[m], x0, cv[j]) < 0.05 * sp]
    kinds = [pc["expsum"] for pc in d["pieces"]]; cl = clusters_of(n, d["pieces"])
    bad = chain.bad_pieces(d)
    base = chain.Basis(n, d["words"], bad)
    idx0 = [chain.chain_config(n, base.bad, j0)["index"] for j0 in range(1, n + 1)]
    print(f"{tag}: kinds={kinds} clusters={[cl[i] for i in range(len(kinds))]} index={idx0}")
    for m, j in walls:
        if abs(m - j) != 1:
            print(f"   wall ({m},{j}) factors not adjacent in argument order (|m-j|={abs(m-j)}): skipped"); continue
        pos = min(m, j)
        for sign in (+1, -1):
            B2 = base.move(pos, sign)
            idx = [chain.chain_config(n, B2.bad, j0)["index"] for j0 in range(1, n + 1)]
            print(f"   wall: c_{m} ({'node' if kinds[m]==2 else 'cusp'} {cl[m]}) on [x0, c_{j}] ({'node' if kinds[j]==2 else 'cusp'} {cl[j]}); "
                  f"Hurwitz move at {pos} sign {sign:+d}: chain index per j0 = {idx}")
