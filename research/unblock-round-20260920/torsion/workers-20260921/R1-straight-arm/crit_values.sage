# crit_values.sage TAG "p" "q" -> data/TAG_crit.json : critical values of the x-projection (numerical, from
# Sage's discrim of the resultant curve) with the label cusp (a value p(r), p'(r)=0) or node.
import sys, json, os
from sage.schemes.curves.zariski_vankampen import discrim
tag = sys.argv[1]
K = QuadraticField(-1, "I"); IK = K.gen()
S = PolynomialRing(K, "t"); t = S.gen()
p = S(sage_eval(sys.argv[2], locals={"t": t, "I": IK})); q = S(sage_eval(sys.argv[3], locals={"t": t, "I": IK}))
T = PolynomialRing(K, ["tt", "x", "y"]); tt, x, y = T.gens()
Fxy = (p(tt) - x).resultant(q(tt) - y, tt)
R = PolynomialRing(K, ["X", "Y"]); X, Y = R.gens()
F = R(Fxy(0, X, Y))
pts = [CC(c) for c in discrim((F,))]
cusps = [CC(p(r)) for r, m in p.derivative().roots(CC)]
lab = ["cusp" if min(abs(c - cv) for cv in cusps) < 1e-6 else "node" for c in pts]
os.makedirs("data", exist_ok=True)
json.dump(dict(tag=tag, p=str(p), q=str(q), n=int(p.degree()), s=int(q.degree()),
               crit=[[float(c.real()), float(c.imag()), l] for c, l in zip(pts, lab)]), open(f"data/{tag}_crit.json", "w"))
print(tag, "n,s =", p.degree(), q.degree(), "critical values:", len(pts), "cusps:", lab.count("cusp"), "nodes:", lab.count("node"))
