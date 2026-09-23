# Genuine second projection: x' = x + c*y (c generic), NOT y->y+cx (that keeps the
# SAME x-fibres, per review-opus defect (i)). Substitute x = x' - c*y into F(x,y),
# view the result as a polynomial in (x',y) and run the DEFAULT (vertical, i.e.
# x'-projection) sirocco engine on it -- this now sweeps lines x - c*y = const in
# the ORIGINAL plane, a transverse pencil.
import time
R.<t,s,m,x,y> = QQ[]
FD = load('FD.sobj')
FE = load('FE.sobj')

from sage.schemes.curves.zariski_vankampen import fundamental_group

Rxy.<X,Y> = QQ[]

def to_xy(Fpoly):
    # Fpoly lives in R=QQ[t,s,m,x,y] but only depends on x,y; move to Rxy
    d = Fpoly.dict()
    out = Rxy(0)
    for exps, c in d.items():
        # exponent tuple order matches R.gens() = (t,s,m,x,y)
        ex, ey = exps[3], exps[4]
        out += QQ(c) * X^ex * Y^ey
    return out

FDxy = to_xy(FD)
FExy = to_xy(FE)
print("FDxy deg X,Y:", FDxy.degree(X), FDxy.degree(Y))
print("FExy deg X,Y:", FExy.degree(X), FExy.degree(Y))

def try_shear(Fxy_poly, label, c_list, budget_each=25):
    for c in c_list:
        t0 = time.time()
        Fsh = Fxy_poly.subs(X = X - c*Y)   # genuine transverse pencil x - c*y = const
        Fsh = Rxy(Fsh)
        print(f"[{label}] c={c}: sheared deg_Y={Fsh.degree(Y)} deg_X={Fsh.degree(X)}")
        try:
            alarm(budget_each)
            G = fundamental_group(Fsh, projective=False)
            cancel_alarm()
            dt = time.time()-t0
            print(f"[{label}] c={c}: SUCCESS presentation={G}  ngens={len(G.gens())} nrels={len(G.relations())} time={dt:.1f}s")
            return c, G
        except Exception as e:
            cancel_alarm()
            print(f"[{label}] c={c}: FAILED ({type(e).__name__}: {e})  time={time.time()-t0:.1f}s")
    return None, None

print("=== Point D (new generic U12 point, (s,m)=(1,2), k=18) ===")
cD, GD = try_shear(FDxy, "D", [2, 3, QQ(1)/3, 5, QQ(5)/2])

print("=== Point E (residue curve c=0, (s,m)=(1,0), k=6) ===")
cE, GE = try_shear(FExy, "E", [2, 3, QQ(1)/3, 5, QQ(5)/2])
