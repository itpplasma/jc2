# bl1: the d=5 A_4-cusp member W_{5/2}; dump its unsimplified ZvK relators for a GAP replay,
# and print the unique transitive 3-cycle rep class with the product of the fibre meridians.
import sys
barg = sys.argv[1] if len(sys.argv) > 1 else "5/2"
sys.argv = sys.argv[:1]
load("census.sage")
b = QQ(barg)
p = t^3-3*t; q = t^5+b*t^4-2*b*t^2-5*t
f = implicit(p,q)
G = fundamental_group(f, simplified=False, puiseux=False, projective=False)
rels = [list(r.Tietze()) for r in G.relations()]
open("survivor_rels_%s.g" % str(b).replace("/","_"), "w").write("rels := %s;;\n" % rels)
rs = reps(G)
print("b=", b, "#reps", len(rs))
if rs:
    T = rs[0]
    w = mul(mul(T[0],T[1]),T[2])
    print("one rep (0-based images):", T, " product g1g2g3 cycle type:",
          sorted(len(c) for c in Permutation([i+1 for i in w]).cycle_tuples(singletons=True)))
