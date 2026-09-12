#!/usr/bin/env python3
"""Exact certificate for the fixed p=3 weighted endpoint replay.

This is a finite coefficient-chart certificate, not a Keller-pair proof.  It
retains arbitrary polynomial hatted jets through each requested x-order, so
unscaled coefficients with source-chart poles are included.  The first
triangular rows are handled by polynomial identities, and the remaining
three equations have an explicit degree-seven Bezout certificate over Q.
The latter remains valid over C.  No saturation or coefficient-zero stratum
is discarded.
"""

from functools import lru_cache
import sys

import sympy as sp


x = sp.Symbol("x")
MODES = {-2: 2, -1: 3, 1: 5, 2: 7, 4: 11, 5: 13}


def row(n, j, zeros=()):
    """Extract [x^n u^j] from the complete hatted Magnus expression."""
    jets = {
        v: sum(sp.Symbol(v + str(i)) * x**i for i in range(1, n + 1)
               if v + str(i) not in zeros)
        for v in ("d", "a", "b", "c", "e")
    }
    d, a, b, c, e = (jets[v] for v in ("d", "a", "b", "c", "e"))
    # Ahat/w^6 = 1 + sum_h E_h(x) u^h.
    es = {2: 3 * d, 3: a, 4: 3 * d * d + b,
          5: a * d + c, 6: d**3 + b * d + e}
    ec = {
        h: {int(k[0]): v for k, v in sp.Poly(z, x).terms() if k[0] <= n}
        for h, z in es.items()
    }

    @lru_cache(None)
    def prod(t):
        if not any(t):
            return {0: sp.Integer(1)}
        k = next(i for i in range(5) if t[i])
        tt = list(t)
        tt[k] -= 1
        answer = {}
        for i, value in prod(tuple(tt)).items():
            for h, coefficient in ec[k + 2].items():
                if i + h <= n:
                    answer[i + h] = answer.get(i + h, 0) + value * coefficient
        return answer

    answer = 0
    for r, mode in MODES.items():
        nx, uj = n - (5 - r), j + 2 * r
        if nx < 0 or uj < 0:
            continue

        def tuples(h, left, values):
            if h == 7:
                if left == 0:
                    yield tuple(values)
                return
            for k in range(min(left // h, nx) + 1):
                yield from tuples(h + 1, left - h * k, values + [k])

        for t in tuples(2, uj, []):
            order = sum(t)
            if order <= nx:
                answer += (
                    mode * sp.binomial(sp.Rational(r, 3), order)
                    * sp.factorial(order)
                    / sp.prod(sp.factorial(value) for value in t)
                    * prod(t).get(nx, 0)
                )
    return sp.expand(answer)


def equal(left, right):
    assert sp.expand(left - right) == 0


e1, c1, b1, a1, e2, c2 = sp.symbols("e1 c1 b1 a1 e2 c2")
zero = []
for n, j, expected, new in [
    (2, 2, sp.Rational(65, 9) * e1**2, ["e1"]),
    (3, 5, -sp.Rational(65, 81) * c1**3, ["c1"]),
    (3, 2, -sp.Rational(65, 81) * b1**3, ["b1"]),
]:
    equal(row(n, j, tuple(zero)), expected)
    zero += new

P = a1**4 - 9 * a1**2 * e2 + 27 * e2**2
Q = a1 * (7 * a1**4 - 60 * a1**2 * e2 + 135 * e2**2)
equal(row(4, 2, tuple(zero)), sp.Rational(65, 243) * P)
equal(row(5, 5, tuple(zero)), -sp.Rational(13, 729) * Q)
# This identity handles both a1=0 and a1!=0 without division or saturation.
equal(a1 * (70 * a1**2 - 225 * e2) * P
      + (45 * e2 - 9 * a1**2) * Q, 7 * a1**7)
zero += ["a1", "e2"]
equal(row(6, 5, tuple(zero)), -sp.Rational(65, 81) * c2**3)
zero += ["c2"]

d, a, b, c, e = sp.symbols("d1 a2 b2 c3 e3")
F = 65 * b**3 - 396 * b * e - 135 * b - 585 * e**2 - 378 * e - 243
G0 = -44 * b**3 - 195 * b**2 * e - 63 * b**2
G0 += 198 * e**2 + 135 * e + 162
m11 = 65 * b**2 - 132 * e - 45
m12 = -132 * b - 390 * e - 126
m21 = d * m11 - 44 * b**2 - 130 * b * e - 42 * b
m22 = d * m12 - 65 * b**2 + 132 * e + 45
ell1, ell2 = m11 * a + m12 * c, m21 * a + m22 * c
equal(row(6, 2, tuple(zero)), -F / 81)
equal(row(7, 4, tuple(zero)), (d * F + G0) / 81)
equal(row(6, 1, tuple(zero)), -ell1 / 27)
equal(row(7, 3, tuple(zero)), ell2 / 27)
Delta = sp.expand(m11 * m22 - m12 * m21)
equal(9 * Delta, sp.diff(F, b) * sp.diff(G0, e)
      - sp.diff(F, e) * sp.diff(G0, b))

Ha = (260 * b**3 - 585 * b**2 * d**2 + 792 * b**2 * d
      + 2340 * b * d * e + 756 * b * d - 792 * b * e - 270 * b
      + 1188 * d**2 * e + 405 * d**2 - 585 * e**2 - 378 * e - 243)
Hc = (1170 * b**2 * d - 396 * b**2 + 1188 * b * d**2
      - 1170 * b * e - 378 * b + 3510 * d**2 * e + 1134 * d**2
      - 2376 * d * e - 810 * d)
slope = row(8, 5, tuple(zero))
equal(243 * slope, a * Ha + c * Hc)

# Degree-seven Macaulay/Bezout certificate, solved over Q without saturation.
polys = (F, G0, Delta)
bases = [[b**i * e**(k - i) for k in range(8 - sp.total_degree(f))
          for i in range(k + 1)] for f in polys]
columns = [sp.Poly(m * f, b, e) for f, basis in zip(polys, bases)
           for m in basis]
monomials = sorted(set().union(*(set(z.monoms()) for z in columns), {(0, 0)}))
matrix = sp.Matrix([
    [z.coeff_monomial(m) for z in columns] + [int(m == (0, 0))]
    for m in monomials
])
reduced, pivots = matrix.rref()
assert len(columns) not in pivots
vector = [sp.S(0)] * len(columns)
for i, pivot in enumerate(pivots):
    vector[pivot] = reduced[i, -1]
K = sp.ilcm(*(sp.denom(z) for z in vector))
coefficients = []
offset = 0
for basis in bases:
    coefficients.append(sp.expand(sum(
        K * z * m for z, m in zip(vector[offset:offset + len(basis)], basis)
    )))
    offset += len(basis)
U, V, W = coefficients
equal(U * F + V * G0 + W * Delta, K)
equal(243 * K * slope,
      (U * F + V * G0) * (a * Ha + c * Hc)
      + W * ((Ha * m22 - Hc * m21) * ell1
             + (Hc * m11 - Ha * m12) * ell2))

print("PASS: full-jet rows and exact Bezout scalar-membership certificate")
print("certificate verified over QQ; conclusion holds over C")
print("Macaulay matrix: %d x %d, rank %d" %
      (len(monomials), len(columns), len(pivots)))
print("K =", K)
print("coefficient degrees:", [sp.total_degree(z) for z in coefficients])
if "--print-certificate" in sys.argv:
    for name, value in zip(("U", "V", "W"), coefficients):
        print(name, "=", value)
