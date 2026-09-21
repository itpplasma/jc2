# N = 11 control over K = Q(sqrt(1755)): the weighted face 2F^6 - 90F^3G^2 + 135G^4 = 0 has F^3/G^2 = x := (45+r)/2,
# r^2 = 1755; the member F = x s^2, G = x s^3 (alpha = beta = x) with B = [A^(11/3)]_+ (constants 0).
# Checks: J in K[u]\{0}; J(A0,B0) monomial; Res_Z(A-X,B-Y) has u-degree N W/2 with a nonzero constant leading
# coefficient, for s = u and s = u^2 + u (two-weight reparametrization).
from sage.all import *
R0 = PolynomialRing(QQ, 't'); t = R0.gen()
K = NumberField(t**2 - 1755, 'r'); r = K.gen()
x = (45 + r) / 2
assert 2*x**2 - 90*x + 135 == 0
N = 11
P = PolynomialRing(K, ['Z', 'u', 'X', 'Y']); Z, u, X, Y = P.gens()

def mult(q, i, j):
    return prod([q - m for m in range(i + j)]) / (factorial(i) * factorial(j))

def coeff_Zk(Fv, Gv, k):
    q = QQ(N) / 3; w = N - k; tot = P(0)
    for j in range(0, w // 3 + 1):
        if (w - 3*j) % 2: continue
        i = (w - 3*j) // 2
        tot += mult(q, i, j) * Fv**i * Gv**j
    return tot

ok = True
for sv in [u, u**2 + u]:
    Fv, Gv = x * sv**2, x * sv**3
    A = Z**3 + Fv * Z + Gv
    B = sum(coeff_Zk(Fv, Gv, k) * Z**k for k in range(0, N + 1))
    J = A.derivative(Z) * B.derivative(u) - A.derivative(u) * B.derivative(Z)
    Jin = (J.degree(Z) == 0) and J != 0
    degf = Fv.degree(u); degg = Gv.degree(u); W = max(3*degf, 2*degg)
    Res = (A - X).resultant(B - Y, Z)
    Ru = PolynomialRing(PolynomialRing(K, ['X', 'Y']), 'u')
    Rp = Ru(Res)
    lc = Rp.leading_coefficient()
    good = Jin and Rp.degree() == N*W//2 and lc.is_constant() and lc != 0
    ok = ok and good
    print("N=11 member s=%s: J=%s | Res deg_u=%d (NW/2=%d) lc=%s | OK=%s" % (sv, J.factor(), Rp.degree(), N*W//2, lc, good))
print("N=11 CONTROLS OK" if ok else "FAILURE")
