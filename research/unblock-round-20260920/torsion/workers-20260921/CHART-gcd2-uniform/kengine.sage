# kengine.sage -- general-(d,N) Lemma E engine (CHART-gcd2 §2): for A = Z^d + sum_{i<d} a_i(u) Z^i
# (coefficients in a polynomial ring Pu = P[u]) and constants c_k (k = 0..N, c_N = 1), computes
#   K_j := [Z^{-j}] Theta,  Theta = sum_k c_k A^{k/d},  j = 1..d-1,
# via A^{k/d} = Z^k (1+x)^{k/d}, x = sum_i a_i T^{d-i}, T = Z^{-1}, so [Z^{-j}] A^{k/d} = [T^{k+j}] (1+x)^{k/d}.
# Also: B = sum_k c_k [A^{k/d}]_+ (polynomial part), J(A,B), and Res/Disc degrees for numerical members.
from sage.all import *

def binom_series(x, e, prec):
    """(1+x)^e as a truncated power series (x a power series with zero constant term)."""
    PT = x.parent()
    res = PT(1); term = PT(1)
    for n in range(1, prec):
        term = (term * x * (e - n + 1) / n).add_bigoh(prec)
        res += term
    return res

def K_all(d, N, a, c, prec=None):
    """a: dict i -> a_i in Pu (i < d); c: dict k -> c_k in P (k <= N). Returns dict j -> K_j (j=1..d-1)
    and the dict of series pw[k] = (1+x)^{k/d}."""
    Pu = a[0].parent()
    if prec is None:
        prec = N + d + 1
    PT = PowerSeriesRing(Pu, 'T', default_prec=prec); T = PT.gen()
    x = sum(Pu(a[i]) * T**(d - i) for i in a)
    S = binom_series(x, QQ(1) / d, prec)          # (1+x)^{1/d}
    pw = {0: PT(1)}
    for k in range(1, N + 1):
        pw[k] = (pw[k - 1] * S).add_bigoh(prec)
    K = {}
    for j in range(1, d):
        K[j] = sum(c[k] * pw[k][k + j] for k in c if k + j < prec)
    return K, pw

def B_poly(d, N, a, c, pw, Z):
    """B = sum_k c_k [A^{k/d}]_+ as a polynomial in Z over Pu (Z a generator of Pu[Z])."""
    B = 0
    for k in c:
        s = pw[k]
        B += c[k] * sum(s[n] * Z**(k - n) for n in range(0, k + 1))
    return B

def jac(A, B, Z, u):
    return A.derivative(Z) * B.derivative(u) - A.derivative(u) * B.derivative(Z)

def nonconst_coeffs(F):
    """all u-coefficients of F in Pu except the constant term (conditions 'F in C')."""
    return [F[n] for n in range(1, F.degree() + 1) if F[n] != 0]
