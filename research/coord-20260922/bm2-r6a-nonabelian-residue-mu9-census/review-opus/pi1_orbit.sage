# Recompute pi_1(A^2 \ C) at another point of the c=8/81 grading orbit on id-12,
# (s,m,k) = (l, 8 l^2/81, 6 l (l^2 + 8 l^2/81)), with a projection given by a shear.
import sys, time
from sage.schemes.curves import zariski_vankampen as zvk
l = QQ(sys.argv[1]); a = QQ(sys.argv[2])
sN = l; mN = 8*l^2/81; kN = 6*sN*(sN^2 + mN)
assert mN/sN^2 == 8/81
Rt.<t> = QQ[]
p = (4*(t^2 - sN*t + mN)*(t + sN)).integral()
q = ((t^2 - sN*t + mN)*(6*t^3 + 6*sN*t^2 + (6*sN^2 - 6*mN)*t + kN)).integral()
R.<X,Y,T> = QQ[]
F = (p(T) - X).resultant(q(T) - Y, T)
S.<x,y> = QQ[]
F0 = S(F(X=x - a*y, Y=y, T=0))
print("s,m,k =", sN, mN, kN, " shear a =", a, " degrees", F0.degree(x), F0.degree(y), flush=True)
t0 = time.time()
G = zvk.fundamental_group(F0)
print("time %.1f" % (time.time() - t0), "ngens", G.ngens(), "abinv", list(G.gap().AbelianInvariants()))
print("RELS", [str(r) for r in G.relations()])
