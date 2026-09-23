# kengine2.sage -- faster Lemma E engine: K_j = [Z^{-j}] Theta computed once as polynomials in the generic
# coefficient symbols a_0..a_{d-2} (a_{d-1} = 0) and the constants c_k, then substituted (Sage hom) by the
# actual polynomials in u with unknown coefficients. Same conventions as kengine.sage.
from sage.all import *

def K_formulas(d, N):
    """Returns (R, avars, cvars, K) with K[j] in R = QQ[a_0..a_{d-2}, c_k (k<N, d∤k)] and c_N = 1."""
    cks = [k for k in range(1, N) if k % d != 0]
    names = ['a%d' % i for i in range(d - 1)] + ['c%d' % k for k in cks]
    R = PolynomialRing(QQ, names); g = dict(zip(names, R.gens()))
    prec = N + d + 1
    PT = PowerSeriesRing(R, 'T', default_prec=prec); T = PT.gen()
    x = sum(g['a%d' % i] * T**(d - i) for i in range(d - 1))
    S = PT(1); term = PT(1); e = QQ(1) / d
    for n in range(1, prec):
        term = (term * x * (e - n + 1) / n).add_bigoh(prec)
        S += term
    pw = {0: PT(1)}
    for k in range(1, N + 1):
        pw[k] = (pw[k - 1] * S).add_bigoh(prec)
    c = {k: g['c%d' % k] for k in cks}; c[N] = R(1)
    K = {j: sum(c[k] * pw[k][k + j] for k in c) for j in range(1, d)}
    return R, g, c, K, pw

def substitute(R, g, d, N, K, a, cval):
    """a: dict i -> polynomial in Pu (i <= d-2); cval: dict k -> element of P. Returns dict j -> K_j in Pu."""
    Pu = a[0].parent()
    images = [Pu(a[i]) for i in range(d - 1)] + [Pu(cval.get(k, 0)) for k in range(1, N) if k % d != 0]
    phi = R.hom(images, Pu)
    return {j: phi(K[j]) for j in K}

def B_from(R, g, d, N, pw, a, cval, Z):
    """B = sum_k c_k [A^{k/d}]_+ over Pu[Z] by substitution of the generic series coefficients."""
    Pu = a[0].parent()
    images = [Pu(a[i]) for i in range(d - 1)] + [Pu(cval.get(k, 0)) for k in range(1, N) if k % d != 0]
    phi = R.hom(images, Pu)
    cks = {k: cval.get(k, 0) for k in range(1, N) if k % d != 0}; cks[N] = 1
    B = 0
    for k in cks:
        s = pw[k]
        B += Pu(cks[k]) * sum(phi(s[n]) * Z**(k - n) for n in range(0, k + 1))
    return B
