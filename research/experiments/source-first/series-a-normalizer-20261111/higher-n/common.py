# Common generator for the series-A reduced system (run with `sage -python`).
#
# Family with a scaling parameter lam (lam = 1 is the original system):
#   (I_lam)  U V = lam - beta^2 - r beta^4
#   (II)     2 r U' - U + 3 r V + 6 r beta^2 + 1 = 0,     U(0) = 1, beta(0) = 0.
# Eliminating V:  U (U - 1 - 2 r U' - 6 g) = 3 (lam r - g - g^2),  g = r beta^2.
# For any g in r C[r] there is a unique power series U = 1 + sum u_k r^k.
# With weights  wt(b_i) = 2i+1, wt(lam) = 2  (wt(g_j) = 2j)  u_k is weighted
# homogeneous of weight 2k.  The substitution r -> c r maps lam = 1 to lam = c.
from sage.all import QQ, GF, PolynomialRing, TermOrder

def series_u(g, lam, N, F, delta=None, c1=3, c2=6):
    """u_0..u_N for g = [g_0=0, g_1, ..., ] (ring elements), parameter lam.
    Controls only: delta adds delta(r) to the right side of (I); c1, c2 replace the constants 3, 6 of (II)."""
    R = lam.parent()
    g = list(g) + [R(0)] * (N + 1 - len(g))
    g2 = [R(0)] * (N + 1)
    for i in range(1, N + 1):
        if g[i] == 0: continue
        for j in range(1, N + 1 - i):
            if g[j] != 0: g2[i + j] += g[i] * g[j]
    u = [R(1)]
    for k in range(1, N + 1):
        Sk = sum((u[i] * u[k - i] for i in range(1, k)), R(0))
        Gk = sum((g[i] * u[k - i] for i in range(1, k + 1) if g[i] != 0), R(0))
        rhs = c2 * Gk - c1 * g[k] - c1 * g2[k] + (c1 * lam if k == 1 else 0) - (1 - k) * Sk
        if delta is not None and k - 1 < len(delta): rhs += c1 * delta[k - 1]
        u.append(rhs / F(1 - 2 * k))
    return u

def beta_ring(n, F, homog=True, order=None):
    """Ring F[b1..bn(,lam)] with the weighted order wt(b_i)=2i+1, wt(lam)=2."""
    names = ['b%d' % i for i in range(1, n + 1)] + (['lam'] if homog else [])
    w = [2 * i + 1 for i in range(1, n + 1)] + ([2] if homog else [])
    if order is None:
        order = TermOrder('wdegrevlex', tuple(w))
    R = PolynomialRing(F, len(names), names, order=order)
    return R, w

def conditions_beta(n, F, homog=True, order=None, lamval=None):
    """Conditions u_k = 0, 2n+2 <= k <= 4n+2, in F[b1..bn(,lam)]; also all u_k."""
    R, w = beta_ring(n, F, homog, order)
    gens = R.gens()
    b = [R(0)] + list(gens[:n])
    lam = gens[n] if homog else R(1 if lamval is None else lamval)
    N = 4 * n + 2
    g = [R(0)] * (N + 1)                       # g = r beta^2
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            g[i + j + 1] += b[i] * b[j]
    u = series_u(g, lam, N, F)
    return R, w, u, [u[k] for k in range(2 * n + 2, N + 1)]

def g_ring(d, F, homog=True, lo=1):
    """Ring F[g_lo..g_d(,lam)], weights wt(g_j)=j, wt(lam)=1 (halved)."""
    names = ['g%d' % j for j in range(lo, d + 1)] + (['lam'] if homog else [])
    w = list(range(lo, d + 1)) + ([1] if homog else [])
    R = PolynomialRing(F, len(names), names, order=TermOrder('wdegrevlex', tuple(w)))
    return R, w

def conditions_g(d, F, homog=True, lo=1):
    """Equation (III) alone: g = sum_{j=lo}^d g_j r^j free, conditions u_k = 0, d+1 <= k <= 2d."""
    R, w = g_ring(d, F, homog, lo)
    gens = R.gens()
    g = [R(0)] * lo + list(gens[:d - lo + 1])
    lam = gens[-1] if homog else R(1)
    u = series_u(g, lam, 2 * d, F)
    return R, w, u, [u[k] for k in range(d + 1, 2 * d + 1)]

def singular_ring_decl(R, w, p):
    return 'ring R = %d,(%s),wp(%s);' % (p, ','.join(map(str, R.gens())), ','.join(map(str, w)))
