#!/usr/bin/env python3
"""Independent re-derivation for R30_CONTACT_STAIRCASE_HERMITE (note 10).

Fully numeric-rational (fast; an earlier fully symbolic attempt blew up
combinatorially and never finished within the time cap). Built from scratch,
no import of the note's/checker's literal packet-13 [3,2,1] source.

(A) Newest-band pivot lemma: for GENERIC random-rational local Hensel data
    (not the literal q3 numbers), confirm (i) the shift depends only on
    R(alpha), not on R'(alpha), R''(alpha); (ii) the shift is exactly
    (M-n)*R(alpha), including the resonant n=M vanishing.
(B) Confluent-Hermite left-nullspace ("cokernel") of the value/derivative
    evaluation matrix at two points, exact symbolic linear algebra, for band
    degree d=0..4 -- shows exactly where relation (4) appears/disappears.
"""
import random
from fractions import Fraction as Fr


def hensel_solve(a2, a_higher, band_at, M, N):
    """a2: A''(alpha)/1 (nonzero). a_higher[i] = A^{(i+3)}(alpha) for
    i=0..len-1. band_at: dict order -> (r0,r1,r2) meaning an EXTRA band
    R(u)=r0+r1*x+r2*x^2 (x=u-alpha) inserted at that order, on top of no
    other native bands (isolating the effect cleanly). Returns (phi_n,g_n)
    up to order N as plain Fraction dicts.
    """
    import math

    def fact(k):
        return math.factorial(k)

    v = [Fr(0)] * (N + 1)
    for n in range(1, N + 1):
        # order-n coefficient of A'(alpha+x(s)) using known v_1..v_{n-1};
        # A'(alpha+x) = a2*x + sum_i a_higher[i]*x^(i+2)/(i+2)!
        acc = Fr(0)
        # contributions from a2*x term: only v_n (unknown) contributes at
        # order n via a2*v_n; nothing else from this term at order n.
        # contributions from higher powers x^k (k>=2), using only v_1..v_{n-1}
        for i, ah in enumerate(a_higher):
            k = i + 2
            if k > n:
                continue
            # coefficient of s^n in (sum_{j=1}^{n-1} v_j s^j)^k, using only
            # already-known v_1..v_{n-1} (v_n excluded: x^k for k>=2 with the
            # unknown v_n would need total degree n from k factors each >=1,
            # impossible unless k==1, already handled separately).
            coeff = _series_power_coeff(v, k, n, n - 1)
            acc += Fr(ah) * coeff / fact(k)
        # extra band contribution: r0 enters as +s^n*r0 -> coefficient r0 at
        # order n directly (band value at x=0); r1,r2 need x(s) power which
        # starts at s^1, so band's own s^n term contributes r0 only at order
        # n (r1*x, r2*x^2 contribute at order n+1, n+2 respectively).
        if n in band_at:
            r0, r1, r2 = band_at[n]
            acc += Fr(r0)
        vn = -acc / Fr(a2)
        v[n] = vn

    # Now build phi_n = A(alpha+x(s)) + sum_bands s^order*R(x(s)) at order n,
    # for n=1..N, using the SAME v (causal: v_n only used data <= n already).
    A_higher_over_fact = [Fr(ah) / fact(i + 3) for i, ah in enumerate(a_higher)]

    def A_of_x_coeff(order):
        # coefficient of s^order in A(alpha+x(s)) - A(alpha), x(s)=sum v_j s^j
        acc = Fr(a2) / 2 * _series_power_coeff(v, 2, order, N)
        for i, c in enumerate(A_higher_over_fact):
            k = i + 3
            if k > order:
                continue
            acc += c * _series_power_coeff(v, k, order, N)
        return acc

    phi_n = {0: Fr(0)}
    for n in range(1, N + 1):
        val = A_of_x_coeff(n)
        for order, (r0, r1, r2) in band_at.items():
            if order > n:
                continue
            # R(x(s)) = r0 + r1*x(s) + r2*x(s)^2 ; s^order*R(x(s)), coeff of
            # s^n is coeff of s^(n-order) in R(x(s)).
            m = n - order
            if m == 0:
                val += Fr(r0)
            else:
                val += Fr(r1) * _series_coeff(v, m, N)
                val += Fr(r2) * _series_power_coeff(v, 2, m, N)
        phi_n[n] = val

    g_n = {n: M * phi_n[n] - n * phi_n[n] for n in phi_n}
    return phi_n, g_n


def _series_coeff(v, order, N):
    if order < 1 or order > N:
        return Fr(0)
    return v[order]


def _series_power_coeff(v, power, order, maxidx):
    """Coefficient of s^order in (sum_{j=1}^{maxidx} v_j s^j)^power, via
    plain convolution (power small: 2..~6, order small: <=~8)."""
    from itertools import product

    if order < power:
        return Fr(0)
    total = Fr(0)
    # compositions of `order` into `power` positive parts each <= maxidx
    def compositions(total_, parts):
        if parts == 1:
            if 1 <= total_ <= maxidx:
                yield (total_,)
            return
        for first in range(1, min(maxidx, total_ - (parts - 1)) + 1):
            for rest in compositions(total_ - first, parts - 1):
                yield (first,) + rest

    for comp in compositions(order, power):
        prod = Fr(1)
        for j in comp:
            prod *= v[j]
        total += prod
    return total


random.seed(20260919)
print("=== (A) generic newest-band pivot lemma, numeric random instances ===")
ok_all = True
for M in (3, 4, 5):
    N = M + 1
    for trial in range(2):
        a2 = Fr(random.randint(1, 9), random.randint(1, 5))
        a_higher = [Fr(random.randint(-9, 9), random.randint(1, 4)) for _ in range(N - 1)]
        for n in sorted({M - 1, M, M + 1} & set(range(1, N + 1))):
            phi0, g0 = hensel_solve(a2, a_higher, {}, M, N)
            r0 = Fr(random.randint(-9, 9), random.randint(1, 4))
            for (r1, r2) in [(Fr(0), Fr(0)), (Fr(3, 2), Fr(-5, 4)), (Fr(-7, 3), Fr(9, 2))]:
                phi1, g1 = hensel_solve(a2, a_higher, {n: (r0, r1, r2)}, M, N)
                d_phi = phi1[n] - phi0[n]
                d_g = g1[n] - g0[n]
                ok = (d_phi == r0) and (d_g == (M - n) * r0)
                ok_all = ok_all and ok
                if not ok:
                    print("MISMATCH", M, n, trial, r1, r2, d_phi, d_g)
        print(f"M={M} n in {{{M-1},{M},{M+1}}}: trial {trial}: shift=R(alpha) indep. of R',R'' "
              f"and equals (M-n)*R(alpha) at g-level, ok={ok_all}")

print()
print("ALL PART A CHECKS PASSED" if ok_all else "PART A HAD MISMATCHES")

print()
print("=== (B) confluent-Hermite left-nullspace vs band degree d ===")
import sympy as sp

a, h = sp.symbols("a h")
c = a + h
for d in (0, 1, 2, 3, 4):
    rows = []
    for point in (a, c):
        rows.append([point**k for k in range(d + 1)])
        rows.append([0 if k == 0 else k * point ** (k - 1) for k in range(d + 1)])
    Hm = sp.Matrix(rows)
    rank = Hm.rank()
    left_null = Hm.T.nullspace()
    print(f"d={d}: matrix {Hm.shape}, rank={rank}, dim(left nullspace)={len(left_null)}")
    if left_null:
        vec = sp.simplify(left_null[0] / left_null[0][0])
        print(f"     normalized left-null vector: {list(vec)}")
