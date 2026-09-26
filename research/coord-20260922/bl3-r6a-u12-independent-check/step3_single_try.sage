# Single (point,c) attempt, meant to be run under an OS-level `timeout` so a
# sirocco internal retry-loop that ignores Python alarms is killed forcibly.
import os, time
R.<t,s,m,x,y> = QQ[]
label = os.environ['PT']   # 'D' or 'E'
cval = QQ(os.environ['CVAL'])  # e.g. '2' or '1/3'

F = load('F' + label + '.sobj')
Rxy.<X,Y> = QQ[]

def to_xy(Fpoly):
    d = Fpoly.dict()
    out = Rxy(0)
    for exps, c in d.items():
        ex, ey = exps[3], exps[4]
        out += QQ(c) * X^ex * Y^ey
    return out

Fxy = to_xy(F)
Fsh = Rxy(Fxy.subs(X = X - cval*Y))
print(f"[{label}] c={cval}: sheared deg_Y={Fsh.degree(Y)} deg_X={Fsh.degree(X)}")

from sage.schemes.curves.zariski_vankampen import fundamental_group
t0 = time.time()
G = fundamental_group(Fsh, projective=False)
print(f"[{label}] c={cval}: SUCCESS presentation={G} ngens={len(G.gens())} nrels={len(G.relations())} time={time.time()-t0:.1f}s")
print(f"[{label}] c={cval}: abelian invariants:", G.abelianization_matrix().elementary_divisors() if hasattr(G,'abelianization_matrix') else 'n/a')
