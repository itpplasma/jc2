# bb7: pi_1(C^2\W) for A^1-parametrised W with a finite collision (r=2 and r=3 samples).
from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y> = QQ[]
S.<t,X,Y> = QQ[]
def implicit(p,q):
    r = (X-p).resultant(Y-q, t)
    g = R(r.subs(X=x,Y=y)).factor()
    return g[0][0]
cases = [("nodal cubic r=2", t^2-1, t^3-t),
         ("(3,4) r=3", t^3-3*t, t^4-2*t^2+t)]
for name,p,q in cases:
    f = implicit(p,q)
    print(name, "f =", f, " deg_y", f.degree(y), " lc_y", f.coefficient({y:f.degree(y)}))
    G = fundamental_group(f, puiseux=False, projective=False).simplified()
    print("  ngens", G.ngens(), "rels", G.relations())
    print("  abelian inv", G.abelian_invariants())
