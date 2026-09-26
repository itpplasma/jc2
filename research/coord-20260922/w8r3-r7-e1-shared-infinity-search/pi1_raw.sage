from sage.schemes.curves.zariski_vankampen import fundamental_group
import time
R.<x,y> = QQ[]
T.<t,X,Y> = QQ[]
def implicit(px, py):
    f = (px - X).resultant(py - Y, t)
    return R(f.subs({X:x, Y:y}))
f0 = implicit(t^2, t^3)
f1 = implicit(t^2+1, t^5-5*t^3+4*t+1)
W = f0*f1
t0=time.time()
G = fundamental_group(W, simplified=False, projective=False)
print("time", time.time()-t0, "ngens", G.ngens(), "nrels", len(G.relations()))
for r in G.relations():
    print(" rel:", r)
Gs = G.simplified()
print("simplified ngens", Gs.ngens())
print("abelian invariants", G.abelian_invariants())
