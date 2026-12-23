# Hensel certificate for the 2-adic orbits found by kappa_padic.py at one kappa.
# For each orbit (irreducible factor phi of w over Q_2) the coordinates u_j, k_j in Q_2[x]/(phi) come from the
# recovered parametrization. Printed: v_2 of the residuals E_1..E_2d, v_2 of the Jacobian determinant det J
# and of its value with kappa replaced by kappa (1 + 2^20) (control: the residual must drop to about 20).
# A residual that is zero at the working precision is reported by a lower bound from the precision of its
# coefficients in the basis theta^i. Rescaling r = 2 s makes every coordinate integral on the orbits checked
# here (v(u_j), v(k_j) >= -j); it multiplies E_m by 2^m and det J by 2^(d^2). If then
# v(E) + 0 > 2 (v(det J) + d^2), the multivariate Hensel lemma gives an exact solution over Q_2(theta) within
# valuation > v(det J) + d^2 of the computed point, with the same coordinate valuations and Newton polygon of U.
# usage: sage -python check_hensel.py d kappa param.json.gz padic_prec
import sys, os, gzip, json, time
from sage.all import QQ, ZZ, PolynomialRing, pari, lcm, gcd, infinity
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'all-n-structure'))
from kappa_padic import equations, val
from padic_clusters import newton_radii

d, kap, path, N2 = int(sys.argv[1]), QQ(sys.argv[2]), sys.argv[3], int(sys.argv[4])
a, b = kap.numerator(), kap.denominator()
S = json.load(gzip.open(path, 'rt'))
P = PolynomialRing(QQ, 'x')
w = P([QQ(c) for c in S['w']])
W = (w * lcm([c.denominator() for c in w.list()])).change_ring(ZZ); W = W // gcd(W.list())
t0 = time.time()
fac = pari.factorpadic(pari(W), 2, N2)
print('d = %d, kappa = %s: %d factors, factorpadic %.0f s' % (d, kap, len(fac[0]), time.time() - t0), flush=True)
wp = w.derivative()
for i in range(len(fac[0])):
    phi = fac[0][i]; m = int(pari.poldegree(phi))
    X = pari.Mod(pari('x'), phi)
    ev = lambda poly: pari.subst(pari(poly), 'x', X)
    wpX = ev(wp)
    u = [X * 0 + 1, X] + [ev(P([QQ(c) for c in S['u%d' % j]])) / wpX for j in range(2, d + 1)]
    k = [X * 0 + 1, 1 + 2 * pari(kap) * X] + [ev(P([QQ(c) for c in S['k%d' % j]])) / wpX for j in range(2, d + 1)]
    vth = val(X, m)

    def lower(h):
        # lower bound for v(h): exact valuation if h != 0 at the working precision, otherwise the smallest
        # known precision of the coefficients c_i of h = sum c_i theta^i, shifted by i v(theta)
        v0 = val(h, m)
        if v0 != infinity:
            return v0
        cs = pari.Vec(pari.lift(h))
        n = len(cs)
        if n == 0:       # exact zero (E_1 vanishes identically since k_1 = 1 + 2 kappa u_1)
            return infinity
        return min(QQ(pari.valuation(c, 2)) + (n - 1 - i) * vth for i, c in enumerate(cs))
    vE = min(lower(e) for e in equations(u, k, d, pari(a), pari(b)))
    a2 = pari(a) * (1 + pari(2) ** 20)
    vC = min(val(e, m) for e in equations(u, k, d, a2, pari(b)))
    J = []
    for mm in range(1, 2 * d + 1):
        row = []
        for l in range(1, d + 1):
            ii = mm - l
            row.append(-pari(a) * (((ii + 1) * u[ii] if ii >= 1 else 0) + (l + 1) * u[ii]) if 0 <= ii <= d else X * 0)
        for l in range(1, d + 1):
            ii = mm - l
            row.append(pari(b) * (2 * k[ii] - (1 if ii == 0 else 0)) if 0 <= ii <= d else X * 0)
        J.append(row)
    vJ = val(pari.matdet(pari.matrix(2 * d, 2 * d, [e for row in J for e in row])), m)
    vu = [val(y, m) for y in u]
    integral = all(vu[j] + j >= 0 for j in range(1, d + 1)) and all(val(y, m) + j >= 0 for j, y in enumerate(k) if j)
    ok = integral and vE > 2 * (vJ + d * d)
    print('  orbit of size %d: zeros of U %s; v(E) >= %s, v(det J) = %s, Hensel after r = 2s: %s; control kappa (1 + 2^20): v(E) = %s'
          % (m, [(str(y), c) for y, c in newton_radii(vu)], vE, vJ, 'applies' if ok else 'NOT established', vC),
          flush=True)
