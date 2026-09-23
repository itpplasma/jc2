# member.sage -- explicit member check: given (d, N, a_i(u), c_k) build B = sum c_k [A^{k/d}]_+, verify J in C[u],
# compute deg_u and lc_u of Res_Z(A - X, B - Y) (symbolic X, Y if 'full', else at random (X0,Y0) with sanity checks)
# and of Disc_Z(A - X); compare with Lemma D' formula deg Res = d(deg rho + 1) - deg Disc; report (LB) margin.
# Usage: sage member.sage MEMBER [full]   (MEMBERS defined below)
import sys
from sage.all import *
load("kengine.sage")
Q = PolynomialRing(QQ, 'u'); u = Q.gen()
MEMBERS = {
 # name: (d, N, {i: a_i(u)}, {k: c_k})
 'm46': (4, 6, {3: Q(0), 2: 2*(u**4 - 2*u), 1: -u**3, 0: (u**4 - 2*u)**2 + u**5 - 2*u**2}, {6: 1, 3: 2}),
}
exec(open('members_found.py').read()) if __import__('os').path.exists('members_found.py') else None
name = sys.argv[1]; full = len(sys.argv) > 2 and sys.argv[2] == 'full'
d, N, a, c = MEMBERS[name]
a = {i: Q(a[i]) for i in a}
for i in range(d):
    a.setdefault(i, Q(0))
c = {k: QQ(c[k]) for k in c}
K, pw = K_all(d, N, a, c)
QZ = PolynomialRing(Q, 'Z'); Z = QZ.gen()
A = Z**d + sum(a[i] * Z**i for i in a)
B = B_poly(d, N, a, c, pw, Z)
J = jac(A, B, Z, QZ(u))
assert J.degree() == 0, "J not Z-free"
rho = J[0]
print("%s: (d,N)=(%d,%d)  K_1..K_{d-2} = %s" % (name, d, N, [K[j] for j in range(1, d - 1)]))
print("  deg rho = %d,  rho = %s" % (rho.degree(), factor(rho)))
w = max(QQ(a[i].degree()) / (d - i) for i in a if a[i] != 0)
print("  w = %s ; (LB) (d-1)w - 1 = %s ; margin deg rho - ((d-1)w-1) = %s" % (w, (d - 1) * w - 1, rho.degree() - ((d - 1) * w - 1)))
RX = PolynomialRing(QQ, ['X', 'Y']); X, Y = RX.gens()
RXu = PolynomialRing(RX, 'u'); RXuZ = PolynomialRing(RXu, 'Z')
def lift(F):   # QZ -> RXuZ
    return sum(RXu(sum(RX(F[i][n]) * RXu.gen()**n for n in range(F[i].degree() + 1))) * RXuZ.gen()**i for i in range(F.degree() + 1))
AA = lift(A); BB = lift(B)
t0 = cputime()
Disc = (AA - X).discriminant()
print("  Disc_Z(A - X): deg_u = %d, lc_u = %s   (cpu %.1fs)" % (Disc.degree(), Disc.leading_coefficient(), cputime() - t0))
if full:
    t0 = cputime()
    Res = (AA - X).resultant(BB - Y)
    print("  Res_Z(A-X,B-Y): deg_u = %d, lc_u = %s   (cpu %.1fs)" % (Res.degree(), Res.leading_coefficient(), cputime() - t0))
    print("  Lemma D' formula d(deg rho+1) - deg Disc = %d" % (d * (rho.degree() + 1) - Disc.degree()))
else:
    import random
    random.seed(1)
    for trial in range(3):
        X0, Y0 = QQ(random.randint(-9, 9)), QQ(random.randint(-9, 9))
        t0 = cputime()
        R0 = (A - X0).resultant(B - Y0)
        print("  Res at (X0,Y0)=(%s,%s): deg_u = %d, lc = %s  (cpu %.1fs)" % (X0, Y0, R0.degree(), R0.leading_coefficient(), cputime() - t0))
    print("  Lemma D' formula d(deg rho+1) - deg Disc = %d" % (d * (rho.degree() + 1) - Disc.degree()))
