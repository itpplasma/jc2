# Reviewer's own ZvK run: pi_1(C^2 \ C) for C = image of t -> (p(t),q(t)), special (4,6) family.
import sys, time
from sage.schemes.curves import zariski_vankampen as zvk
sN, mN, kN = QQ(sys.argv[1]), QQ(sys.argv[2]), QQ(sys.argv[3]); sh = QQ(sys.argv[4])
assert kN == 6*sN*(sN^2+mN), "not id-12"; print("c =", mN/sN^2)
Rt.<t> = QQ[]
# explicit closed forms from bb6 s.1 (not via integration)
p = t^4+(2*mN-2*sN^2)*t^2+4*sN*mN*t
q = t^6+(4*sN*mN-2*sN^3+kN/3)*t^3+(3*sN^2*mN-3*mN^2-sN*kN/2)*t^2+mN*kN*t
assert p.derivative() == 4*(t^2-sN*t+mN)*(t+sN)
assert q.derivative() == (t^2-sN*t+mN)*(6*t^3+6*sN*t^2+(6*sN^2-6*mN)*t+kN)
R.<X,Y> = QQ[]
S.<T> = R[]
F = (S(p(T)) - X).resultant(S(q(T)) - Y)
F = R(F)
print("deg", F.degree(X), F.degree(Y), "LC_Y", F.coefficient({Y:4}))
# birationality proxy: F irreducible and of total degree 6 = deg q (degree of image curve = max deg)
print("irreducible", len(F.factor())==1 and F.factor()[0][1]==1, "totdeg", F.degree())
Fs = R(F(X=X+sh*Y, Y=Y)) if sh != 0 else F
print("shear", sh, "LC in Y of sheared:", Fs.polynomial(Y).leading_coefficient())
t0=time.time()
G = zvk.fundamental_group(Fs)
print("time", round(time.time()-t0,1), "ngens", G.ngens(), "abinv", list(G.gap().AbelianInvariants()))
print("RELS", [str(r) for r in G.relations()])
