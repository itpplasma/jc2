from sage.schemes.curves.zariski_vankampen import fundamental_group
import sys, time
R.<x,y> = QQ[]
T.<t,X,Y> = QQ[]
def implicit(px, py):
    f = (px - X).resultant(py - Y, t)
    return R(f.subs({X:x, Y:y}))
a0,b0 = 0,0
a1,p,q,b1 = 1,-5,4,1
f0 = implicit(t^2+a0, t^3+b0)
f1 = implicit(t^2+a1, t^5+p*t^3+q*t+b1)
W = f0*f1
chg = int(sys.argv[1]) if len(sys.argv)>1 else 0
if chg:
    W = W.subs({x: x+2*y, y: y-3*x})
t0=time.time()
G = fundamental_group(W, projective=False)
G = G.simplified()
print("time", time.time()-t0)
print("chg", chg, "ngens", G.ngens(), "nrels", len(G.relations()))
print("abelian invariants", G.abelian_invariants())
print("rels", [str(r) for r in G.relations()])
