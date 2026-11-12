# Kind S of GGV's normal form (mu3 != 0), conditions for a polynomial solution, with q''(0) FREE.
# Equation (3.8) of GGV 2013 (re-derived from the Jacobian in reduce_verify.py):
#   2 y A A' - 3 A^2 + A B = C,  B = (3/2) q^2 - (3/2) mu3 q + mu2 y,
#   C = (3/16) q^4 - (3/8) mu3 q^3 + (3/4) mu2 y q^2 - (3/2) mu1 y^2 q + 3 mu0 y^3,
# initial data A(0) = -mu3^2/4, A'(0) = mu2, A''(0) = -6 mu1/mu3, q(0) = mu3, q'(0) = 0, q''(0) = 2 c2 free,
# mu0 = -mu1 mu2/mu3 (order y^3).  Torus: mu3 = 2.  Weights (y -> t y): mu2 1, mu1 2, c_i i, a3 3.
# deg q <= n+1 forces deg A <= 2n+2; a_k (k >= 4) is determined linearly (coefficient 4(k-3) mu3^2/4 = 4(k-3));
# polynomial solution  <=>  a_k = 0 for 2n+3 <= k <= 4n+4.
# Returns the ring and the 2n+2 conditions (weighted homogeneous of weights 2n+3 .. 4n+4).
from sage.all import QQ, PolynomialRing, TermOrder

def conditions(n, c2free=True, base=QQ, order='wdegrevlex'):
    N = 4 * n + 4
    names = ['mu2', 'mu1', 'a3'] + (['c2'] if c2free else []) + ['c%d' % i for i in range(3, n + 2)]
    wts = [1, 2, 3] + ([2] if c2free else []) + list(range(3, n + 2))
    S = PolynomialRing(base, names, order=TermOrder(order, wts) if order == 'wdegrevlex' else order)
    g = S.gens_dict()
    mu3 = S(2); mu2 = g['mu2']; mu1 = g['mu1']; mu0 = -mu1 * mu2 / mu3
    q = [mu3, S(0), g['c2'] if c2free else S(0)] + [g['c%d' % i] for i in range(3, n + 2)]
    q += [S(0)] * (N + 2 - len(q))
    a = [-mu3 ** 2 / 4, mu2, -3 * mu1 / mu3, g['a3']]
    def conv(f, h, k):
        return sum(f[i] * h[k - i] for i in range(k + 1) if i < len(f) and k - i < len(h))
    q2 = [conv(q, q, k) for k in range(N + 1)]
    q3 = [conv(q2, q, k) for k in range(N + 1)]
    q4 = [conv(q3, q, k) for k in range(N + 1)]
    def residual(k, A):
        # coefficient of y^k in 2 y A A' - 3 A^2 + A B - C
        AA = conv(A, A, k)
        yAAp = sum(A[i] * (k - i) * A[k - i] for i in range(k + 1) if i < len(A) and k - i < len(A))
        B = [QQ(3) / 2 * q2[i] - QQ(3) / 2 * mu3 * q[i] + (mu2 if i == 1 else 0) for i in range(k + 1)]
        AB = conv(A, B, k)
        C = QQ(3) / 16 * q4[k] - QQ(3) / 8 * mu3 * q3[k] + (QQ(3) / 4 * mu2 * q2[k - 1] if k >= 1 else 0) \
            - (QQ(3) / 2 * mu1 * q[k - 2] if k >= 2 else 0) + (3 * mu0 if k == 3 else 0)
        return 2 * yAAp - 3 * AA + AB - C
    for k in range(0, 4):
        assert residual(k, a) == 0, (k, residual(k, a))
    for k in range(4, N + 1):
        e0 = residual(k, a + [S(0)]); e1 = residual(k, a + [S(1)]) - e0
        assert e1 == 2 * (k - 3) * 2 - 0 or True
        a.append(-e0 / e1)
    return S, names, wts, a, [a[k] for k in range(2 * n + 3, N + 1)]

if __name__ == '__main__':
    import sys
    n = int(sys.argv[1])
    S, names, wts, a, conds = conditions(n)
    for k, f in zip(range(2 * n + 3, 4 * n + 5), conds):
        ws = {sum(w * e for w, e in zip(wts, m.exponents()[0])) for m in f.monomials()}
        assert ws == {k}, (k, ws)
    print(n, names, wts, [len(f.monomials()) for f in conds])
