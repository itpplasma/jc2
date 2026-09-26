"""Chirality calibration of Lemma W (*) against the Luna-reviewed SI-bridge-B orientation world.
For K = C_{2,a}(T(2,3)) (positive 4-braid, SI-bridge-B wirtinger_cable), enumerate transitive
rho: pi1 -> S_mu with rho(x1) = e-cycle + fixed points, classes up to conjugation, and report
for each class the exponent k with rho(L)|M = rho(x1)^k for BOTH longitude formulas
Lw = prod o^{-s} * x1^{w} (SI-bridge-B lam_word) and Lb = prod o^{s} * x1^{-w}, plus whether
each commutes with x1.  SI-bridge-B's reviewed (Lambda1) filter is k(Lw) == 2g mod e."""
import sys, itertools
sys.path.insert(0, "../../unblock-round-20260920/torsion/workers-20260921/SI-bridge-B")
from wirtinger_cable import wirtinger, cable_word
from enum_reps import mul, inv, ecycles, conj, transitive, evaluate
def run(s, a, mu, e):
    g = s - 1 + (a - 1) // 2
    n, word = 4, cable_word(s, a)
    ngen, rels, closure, lam_bb, w = wirtinger(n, word)
    cross = [(r[1][0], r[2][0], r[0][0], r[1][1]) for r in rels]
    Lw = [(o, -sg) for (o, sg) in lam_bb] + ([(1, 1)] * w if w >= 0 else [(1, -1)] * (-w))
    Lb = [(o, sg) for (o, sg) in lam_bb] + ([(1, -1)] * w if w >= 0 else [(1, 1)] * (-w))
    cyc = ecycles(mu, e); x1 = cyc[0]; M = [i for i in range(mu) if x1[i] != i]
    allp = [tuple(p) for p in itertools.permutations(range(mu))]
    cent = [p for p in allp if mul(p, x1) == mul(x1, p)]
    seen = set(); reps2 = []
    for c in cyc:
        if c in seen: continue
        seen |= {conj(c, p) for p in cent}; reps2.append(c)
    pw = [tuple(range(mu))]
    for _ in range(e): pw.append(mul(pw[-1], x1))
    def expo(L):
        ks = [k for k in range(e) if all(L[i] == pw[k][i] for i in M)]
        return ks[0] if ks else None
    classes = {}
    for x2 in reps2:
        for rest in itertools.product(cyc, cyc):
            img = {1: x1, 2: x2, 3: rest[0], 4: rest[1]}
            for (o, u, v, sg) in cross:
                img[v] = conj(img[u], inv(img[o])) if sg == 1 else conj(img[u], img[o])
            if any(img[f] != img[i0] for (f, i0) in closure): continue
            if not transitive([img[i] for i in range(1, 5)], mu): continue
            key = min(tuple(conj(img[i], p) for i in range(1, 5)) for p in cent)
            if key in classes: continue
            lw, lb = evaluate(Lw, img), evaluate(Lb, img)
            classes[key] = (expo(lw), mul(lw, x1) == mul(x1, lw), expo(lb), mul(lb, x1) == mul(x1, lb))
    return g, classes
if __name__ == "__main__":
    mu, e = int(sys.argv[1]), int(sys.argv[2])
    s = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    for a in [int(x) for x in sys.argv[3].split(',')]:
        g, cl = run(s, a, mu, e)
        vals = sorted(cl.values(), key=str)
        print(f"C2{s}_{a} g={g} mu={mu} e={e} classes={len(cl)} 2g mod e={2*g % e} "
              f"(k_Lw,comm,k_Lb,comm)={vals}")
