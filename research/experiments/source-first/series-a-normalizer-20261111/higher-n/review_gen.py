# Reviewer's own generator of the series conditions (does not import common.py).
# usage: python3 review_gen.py            (runs the self-checks, output -> review_gen.log)
#
# Weighted family: (I) U V = lam - beta^2 - r beta^4 + D(r), (II) 2 r U' - U + c1 r V + c2 r beta^2 + 1 = 0;
# eliminating V (multiply (I) by c1 r and insert (II)):
#   E(U) := U (U - 1 - 2 r U' - c2 g) - c1 (lam r - g - g^2 + r D(r)) = 0,   g = r beta^2,
# beta = b_1 r + ... + b_n r^n, D(r) = sum_j delta_j lam^(j+1) r^j (planted control only; default 0).
# The unique series U = 1 + sum u_k r^k is computed coefficientwise: with u_k still 0 the coefficient
# of r^k of E is the residual res_k, and d[r^k]E/du_k = 2 - 1 - 2k = 1 - 2k, so u_k = res_k/(2k-1).
# The result is then checked by multiplying out E(U) with full polynomial arithmetic in r.
import sys, time
from sage.all import PolynomialRing, QQ, GF

def series(n, F, c1=3, c2=6, delta=None, N=None):
    names = ['b%d' % i for i in range(1, n + 1)] + ['lam']
    R = PolynomialRing(F, names)                       # default order (degrevlex); order is irrelevant here
    b = list(R.gens()[:n]); lam = R.gens()[n]
    N = 4 * n + 2 if N is None else N
    c1 = F(c1); c2 = F(c2)
    be = [R(0)] + b + [R(0)] * (N + 2)                 # be[i] = coefficient of r^i in beta
    g = [R(0)] + [sum((be[i] * be[j - 1 - i] for i in range(j)), R(0)) for j in range(1, N + 1)]
    gg = [sum((g[i] * g[k - i] for i in range(k + 1)), R(0)) for k in range(N + 1)]
    rhs = []
    for k in range(N + 1):
        t = -g[k] - gg[k] + (lam if k == 1 else 0)
        if delta is not None and 1 <= k <= len(delta):
            t += F(delta[k - 1]) * lam**k
        rhs.append(c1 * t)
    u = [R(1)] + [R(0)] * N
    for k in range(1, N + 1):
        sq = sum((u[i] * u[k - i] for i in range(k + 1)), R(0))
        rup = sum((u[i] * (k - i) * u[k - i] for i in range(k + 1)), R(0))
        gu = sum((g[i] * u[k - i] for i in range(k + 1)), R(0))
        res = sq - u[k] - 2 * rup - c2 * gu - rhs[k]
        u[k] = res / F(2 * k - 1)
    return R, u

def conditions(n, F, **kw):
    R, u = series(n, F, **kw)
    return R, [u[k] for k in range(2 * n + 2, 4 * n + 3)]

def check_identity(n, F, R, u, c1=3, c2=6, delta=None):
    """E(U_trunc) must vanish through r^N, computed by plain polynomial multiplication in r."""
    N = len(u) - 1
    T = PolynomialRing(R, 'r'); r = T.gen()
    b = R.gens()[:n]; lam = R.gens()[n]
    beta = sum(b[i - 1] * r**i for i in range(1, n + 1))
    U = sum(u[k] * r**k for k in range(N + 1))
    D = sum(F(delta[j]) * lam**(j + 1) * r**j for j in range(len(delta))) if delta else T(0)
    g = r * beta**2
    E = U * (U - 1 - 2 * r * U.derivative() - F(c2) * g) - F(c1) * (lam * r - g - g**2 + r * D)
    return all(E[j] == 0 for j in range(N + 1))

def weights_ok(n, R, u):
    w = [2 * i + 1 for i in range(1, n + 1)] + [2]
    return all(all(sum(e[i] * w[i] for i in range(n + 1)) == 2 * k for e in u[k].exponents())
               for k in range(1, len(u)) if u[k] != 0)

if __name__ == '__main__':
    for n in range(1, 6):
        t0 = time.time()
        R, u = series(n, QQ)
        ok_id = check_identity(n, QQ, R, u)
        ok_w = weights_ok(n, R, u)
        dens = sorted(set(q for k in range(1, len(u)) for c in u[k].coefficients() for q, _ in c.denominator().factor()))
        print('n=%d over QQ: E(U) = O(r^%d): %s; u_k weighted homogeneous of weight 2k: %s; primes in denominators: %s (8n+3 = %d) [%.1fs]'
              % (n, 4 * n + 3, ok_id, ok_w, dens, 8 * n + 3, time.time() - t0))
        sys.stdout.flush()
    # n = 1 closed forms quoted in notes.md, section 4 ("Over Q"), at lam = 1
    R, u = series(1, QQ); b1, lam = R.gens()
    q = [u[k].subs(lam=1) for k in (4, 5, 6)]
    ref = [QQ(9) / 35 * (4 * b1**2 - 87), QQ(2) / 7 * (11 * b1**2 - 276), QQ(6) / 385 * (28 * b1**4 + 730 * b1**2 - 19227)]
    print('n=1: u_4, u_5, u_6 at lam=1 agree with the closed forms in notes.md section 4:', [q[i] == ref[i] for i in range(3)])
    # case b = 0: u_k(0, lam) = c_k lam^k
    for n in range(1, 8):
        R, u = series(n, QQ)
        z = {x: 0 for x in R.gens()[:n]}
        ck = [u[k].subs(z) for k in range(2 * n + 2, 4 * n + 3)]
        print('n=%d b=0: c_(2n+2) lam^(2n+2) = %s; numerator factors %s' % (n, ck[0], ck[0].coefficients()[0].numerator().factor()))
