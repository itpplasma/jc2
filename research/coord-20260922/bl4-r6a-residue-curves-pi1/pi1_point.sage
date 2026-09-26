# usage: sage pi1_point.sage NAME s m k [c_shear]
# Builds F = Res_t(p-x,q-y) for the special (4,6) two-cusp family (bb6-r6a-i2-46-instance s.1)
# at numeric rational (s,m,k), then computes pi_1(A^2\C) via sirocco ZvK at the default
# (vertical, projection to x) fibration and, if c_shear given, at the genuine second
# projection X -> X - c*Y (mixes x into the fibre, per bl3's flagged-defect-free method).
import sys, time
from sage.schemes.curves import zariski_vankampen as zvk

name = sys.argv[1]
sN, mN, kN = QQ(sys.argv[2]), QQ(sys.argv[3]), QQ(sys.argv[4])
c_shear = QQ(sys.argv[5]) if len(sys.argv) > 5 else None

Rt.<t> = QQ[]
pp = 4*(t^2 - sN*t + mN)*(t + sN)
qp = (t^2 - sN*t + mN)*(6*t^3 + 6*sN*t^2 + (6*sN^2 - 6*mN)*t + kN)
p = pp.integral(); q = qp.integral()
assert p[3] == 0 and q[5] == 0 and q[4] == 0 and p[4] == 1 and q[6] == 1

R.<x,y,T> = QQ[]
P = sum(QQ(p[i])*T^i for i in range(5))
Q = sum(QQ(q[i])*T^i for i in range(7))
t0 = time.time()
F = (P - x).resultant(Q - y, T)
Rxy.<X,Y> = QQ[]
F0 = Rxy(F(x=X, y=Y))
print(f"[{name}] F built in {time.time()-t0:.1f}s, deg_y={F0.degree(Y)}, deg_x={F0.degree(X)}", flush=True)

def report(tag, Fpoly, varx, vary):
    t0 = time.time()
    try:
        G = zvk.fundamental_group(Fpoly)
    except Exception as e:
        print(f"[{name}] {tag}: EXCEPTION {e}", flush=True)
        return None
    dt = time.time() - t0
    Gg = G.gap()
    ab = list(Gg.AbelianInvariants())
    rels = [str(r) for r in G.relations()]
    print(f"[{name}] {tag}: {dt:.1f}s, ngens={G.ngens()}, nrels={len(rels)}, abinv={ab}", flush=True)
    print(f"[{name}] {tag}: rels={rels}", flush=True)
    return (G.ngens(), rels, ab)

res_default = report("default(y-proj)", F0, X, Y)

if c_shear is not None:
    Fsh = Rxy(F0(X=X - c_shear*Y, Y=Y))
    res_shear = report(f"shear X->X-{c_shear}*Y", Fsh, X, Y)
