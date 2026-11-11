# 2-adic data of every solution of (III) of exact degree d, grouped by the irreducible factors over Q_2 of the
# eliminant w of g_1 (one factor = one orbit of solutions under Gal(Qbar_2/Q_2); all members share the data).
# Printed per factor: its degree (number of solutions), the sign eps of its solutions when the sign field is Q
# (otherwise the sign field is ramified at 2 and each orbit contains both signs equally often), v(u_1..u_d), v(k_1..k_d) (v(2) = 1), and the zero radii
# of U, K and S = 2K-1 as (v(r), multiplicity) read off the Newton polygons.
# Method: pari factorpadic of w to 2-adic precision N; in Q_2[x]/(phi) the coordinates g_j = -v_j/(c_j w') of the
# msolve parametrization, then U by the series recursion; v(h(theta)) = v(norm of h in Q_2[x]/(phi))/deg(phi).
# "series tail" = smallest valuation of u_(d+1..2d), which must vanish (+Infinity: zero to the working precision).
# usage: python3 padic_clusters.py dmax msolve_dir [dmin] [N]
import sys, os, ast
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'higher-n'))
from sage.all import QQ, ZZ, PolynomialRing, pari, infinity

def series_u(g, one, N):
    """same recursion as series_u of ../higher-n/common.py (lam = 1, constants 3 and 6), for any ring elements"""
    zero = one * 0
    g = list(g) + [zero] * (N + 1 - len(g))
    u = [one]
    for k in range(1, N + 1):
        Sk = sum((u[i] * u[k - i] for i in range(1, k)), zero)
        Gk = sum((g[i] * u[k - i] for i in range(1, k + 1)), zero)
        G2 = sum((g[i] * g[k - i] for i in range(1, k)), zero)
        rhs = 6 * Gk - 3 * g[k] - 3 * G2 + (3 * one if k == 1 else zero) - (1 - k) * Sk
        u.append(rhs / (1 - 2 * k))
    return u

def newton_radii(vals):
    """vals[j] = valuation of coefficient j (infinity if zero); returns [(v(root), count)]"""
    pts = [(j, v) for j, v in enumerate(vals) if v != infinity]
    hull = []
    for pt in pts:
        while len(hull) >= 2 and (hull[-1][1] - hull[-2][1]) * (pt[0] - hull[-2][0]) >= (pt[1] - hull[-2][1]) * (hull[-1][0] - hull[-2][0]):
            hull.pop()
        hull.append(pt)
    return [(-QQ(b[1] - a[1]) / (b[0] - a[0]), b[0] - a[0]) for a, b in zip(hull, hull[1:])]

def load(d, wd):
    P = PolynomialRing(QQ, 'x'); x = P.gen()
    data = ast.literal_eval(open(os.path.join(wd, 'g_exact_d%d.out' % d)).read().strip().rstrip(':'))
    par = data[1]; names = par[3]; w = P(par[5][1][0][1]); wp = P(par[5][1][1][1]); prm = par[5][1][2]
    return P, w, wp, names, prm

def padic_solutions(d, wd, N):
    P, w, wp, names, prm = load(d, wd)
    fac = pari.factorpadic(pari(w), 2, N)
    out = []
    for i in range(len(fac[0])):
        phi = fac[0][i]; m = int(pari.poldegree(phi))
        X = pari.Mod(pari('x'), phi)
        def ev(poly):  # rational polynomial -> element of Q_2[x]/(phi)
            return pari.subst(pari(poly), 'x', X)
        wpX = ev(wp)
        g = {'g1': X}
        for nm, (v, c) in zip(names[:-1], prm):
            g[nm] = -ev(P(v[1])) / (pari(c) * wpX)
        gl = [X * 0] + [g['g%d' % j] for j in range(1, d + 1)]
        F = lambda a: X * 0 + pari(a)
        u = series_u(gl, F(1), 2 * d)
        U = u[:d + 1]; K = [U[j] - gl[j] for j in range(d + 1)]
        out.append((phi, m, U, K, u[d + 1:]))
    return out

def val(h, phi, m):
    """2-adic valuation of h(theta) for a root theta of phi (phi irreducible over Q_2): v(norm)/deg phi"""
    if pari.lift(h) == 0: return infinity
    n = pari.norm(h)
    if n == 0: return infinity
    return QQ(pari.valuation(n, 2)) / m

if __name__ == '__main__':
    dmax = int(sys.argv[1]); wd = sys.argv[2]; dmin = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    N = int(sys.argv[4]) if len(sys.argv) > 4 else 600
    for d in range(dmin, dmax + 1):
        print('d = %d (2-adic precision %d)' % (d, N))
        for phi, m, U, K, tail in padic_solutions(d, wd, N):
            vt = min(val(t, phi, m) for t in tail)
            vu = [val(a, phi, m) for a in U]; vk = [val(a, phi, m) for a in K]
            S = [2 * K[0] - 1] + [2 * a for a in K[1:]]
            vs = [val(a, phi, m) for a in S]
            q = QQ(2 * (d + 1)) / 3
            if q.is_square():      # sign field Q: rho = k_d/u_d is +-sqrt(q) on the whole orbit
                rho = K[d] / U[d]; sq = q.sqrt()
                sgn = '+' if pari.lift(rho - pari(sq)) == 0 or val(rho - pari(sq), phi, m) > N / 2 else '-'
            else:
                sgn = 'both signs, half each'
            print('  factor of degree %d (sign %s): v(u_j) %s | v(k_j) %s   [series tail valuation >= %s]' % (
                m, sgn, [str(a) for a in vu[1:]], [str(a) for a in vk[1:]], vt))
            print('      zeros (v(r), mult): U %s  K %s  S %s' % (
                [(str(a), b) for a, b in newton_radii(vu)], [(str(a), b) for a, b in newton_radii(vk)],
                [(str(a), b) for a, b in newton_radii(vs)]))
            sys.stdout.flush()
