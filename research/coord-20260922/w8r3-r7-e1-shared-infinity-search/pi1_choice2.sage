from sage.schemes.curves.zariski_vankampen import fundamental_group
import time
R.<x,y> = QQ[]
T.<t,X,Y> = QQ[]
def implicit(px, py):
    f = (px - X).resultant(py - Y, t)
    return R(f.subs({X:x, Y:y}))
f0 = implicit(t^2, t^3)
f1 = implicit(t^2+2, t^5-13*t^3+36*t-1)
W = f0*f1
t0=time.time()
G = fundamental_group(W, projective=False).simplified()
print("time", time.time()-t0, "ngens", G.ngens(), "nrels", len(G.relations()))
print("abelian invariants", G.abelian_invariants())
print("rels", [str(r) for r in G.relations()])
