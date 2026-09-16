#!/usr/bin/env python3
"""FINITE modular probe for R9-08 sparse v=0 polynomiality.

This checker proves only the explicitly listed finite characteristic-p cases.
It does NOT lift modular emptiness to characteristic zero and does NOT prove an
all-k cutoff.  It uses pseudo-division over F_p[delta], so no rational
Groebner basis is computed.

Expected local replay: k=2,3,5,7 at p=1009, each coefficient-gcd equals A^2.
"""

from math import factorial
import sympy as sp

P = 1009
delta = sp.symbols("delta")


def trim(a):
    while len(a) > 1 and a[-1] % P == 0:
        a.pop()
    return [x % P for x in a]


def padd(a, b):
    n = max(len(a), len(b))
    return trim([
        ((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P
        for i in range(n)
    ])


def psub(a, b):
    n = max(len(a), len(b))
    return trim([
        ((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % P
        for i in range(n)
    ])


def pscale(a, c):
    return trim([(x * c) % P for x in a])


def pmul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, z in enumerate(b):
            c[i + j] = (c[i + j] + x * z) % P
    return trim(c)


def pshift(a, n):
    return [0] * n + a


def inv(a):
    return pow(a % P, P - 2, P)


def binom_field(t, r):
    z = 1
    for i in range(r):
        z = z * ((t - i) % P) % P
    return z * inv(factorial(r) % P) % P


def lag_delta(n, total):
    """L_n^(total-n)(delta), coefficients ascending in delta."""
    return trim([
        ((-1 if j % 2 else 1) * binom_field(total, n - j) * inv(factorial(j) % P)) % P
        for j in range(n + 1)
    ])


def ytrim(a):
    while len(a) > 1 and a[-1] == [0]:
        a.pop()
    return a


def yadd(a, b):
    z = [0]
    n = max(len(a), len(b))
    return ytrim([padd(a[i] if i < len(a) else z, b[i] if i < len(b) else z) for i in range(n)])


def ysub(a, b):
    z = [0]
    n = max(len(a), len(b))
    return ytrim([psub(a[i] if i < len(a) else z, b[i] if i < len(b) else z) for i in range(n)])


def yscale(a, c):
    return ytrim([pmul(x, c) for x in a])


def yshift(a, n):
    return [[0] for _ in range(n)] + [x[:] for x in a]


def ymul(a, b):
    out = [[0] for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, z in enumerate(b):
            out[i + j] = padd(out[i + j], pmul(x, z))
    return ytrim(out)


def y_prem(f, g):
    """Pseudo-remainder in y over F_p[delta]."""
    r = [x[:] for x in f]
    n = len(g) - 1
    lcg = g[-1]
    steps = 0
    while len(r) - 1 >= n and not (len(r) == 1 and r[0] == [0]):
        shift = len(r) - 1 - n
        lcr = r[-1]
        r = ysub(yscale(r, lcg), yscale(yshift(g, shift), lcr))
        steps += 1
        assert steps < 100
    return ytrim(r)


def sqrt_mod(a):
    a %= P
    for r in range(P):
        if r * r % P == a:
            return r
    return None


def poly_delta(c):
    return sp.Poly(sum(int(a) * delta**i for i, a in enumerate(c)), delta, modulus=P)


def build(k):
    theta2 = (3 * k - 1) * inv(3) % P
    theta = sqrt_mod(theta2)
    assert theta is not None
    s = 2 * k - 2

    # A=L_s^(theta-s-1), B=L_s^(theta-s).  lag_delta expects n+alpha.
    A = lag_delta(s, (theta - 1) % P)
    B = lag_delta(s, theta)

    # S(y)=A(delta)^(-1) sum_{n=0}^s L_n^(theta-s-1)(delta) y^n.
    # Work with the numerator, so no inversion by A occurs.
    Snum = [lag_delta(n, (n + theta - s - 1) % P) for n in range(s + 1)]
    gamma_num = psub(pshift(B, 1), pscale(A, theta))

    # A(delta)*D=(y-1)^2*Snum - 2*y^(2k-1)*(gamma_num+theta*A*y).
    ym1sq = [[1], [(-2) % P], [1]]
    M = [gamma_num, pscale(A, theta)]
    Dnum = ysub(ymul(ym1sq, Snum), yscale(yshift(M, 2 * k - 1), [2]))

    # A(delta)^2 times the sparse numerator from (11):
    # y^(6k-3)*(gamma+theta*y)^2 + b*(y-1)^2,
    # b=-3*delta*B(delta)^2/(2*A(delta)^2).
    F1 = yshift(ymul(M, M), 6 * k - 3)
    dB2 = pshift(pmul(B, B), 1)
    F2 = yscale(ym1sq, pscale(dB2, 3 * inv(2)))
    Fnum = ysub(F1, F2)

    return A, Dnum, Fnum


def check(k):
    A, Dnum, Fnum = build(k)
    R = y_prem(Fnum, Dnum)
    coeffs = [poly_delta(c) for c in R if c != [0]]
    assert coeffs
    g = coeffs[0]
    for f in coeffs[1:]:
        g = sp.gcd(g, f)
    A2 = poly_delta(A) ** 2
    assert g.degree() == A2.degree() == 4 * k - 4
    assert sp.rem(g.monic(), A2.monic()).is_zero
    print(f"PASS k={k}: deg(D)={len(Dnum)-1}, gcd(remainder coefficients)=A(delta)^2")


if __name__ == "__main__":
    for K in (2, 3, 5, 7):
        check(K)
    print("FINITE PROBE ONLY: 4 PASS, no characteristic-zero lift claimed")
