import time
R.<t,s,m,x,y> = QQ[]
FE = load('FE.sobj')
Rxy.<X,Y> = QQ[]
def to_xy(Fpoly):
    d = Fpoly.dict()
    out = Rxy(0)
    for exps, c in d.items():
        ex, ey = exps[3], exps[4]
        out += QQ(c) * X^ex * Y^ey
    return out
FExy = to_xy(FE)
print("default (unsheared) FExy: deg_Y", FExy.degree(Y), "deg_X", FExy.degree(X), "lc_Y", FExy.polynomial(Y).leading_coefficient())

from sage.schemes.curves.zariski_vankampen import fundamental_group
t0=time.time()
G0 = fundamental_group(FExy, projective=False)
print("default y-projection (c=0, i.e. UNSHEARED vertical x=const lines):", G0, "time", time.time()-t0)

# second cross-check shear at a different c
c2 = QQ(2)/QQ(5)
Fsh2 = Rxy(FExy.subs(X = X - c2*Y))
print("shear c=2/5: deg_Y", Fsh2.degree(Y), "deg_X", Fsh2.degree(X), "lc_Y", Fsh2.polynomial(Y).leading_coefficient())
t0=time.time()
G2 = fundamental_group(Fsh2, projective=False)
print("shear c=2/5 presentation:", G2, "time", time.time()-t0)
