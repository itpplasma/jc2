#!/usr/bin/env python3
"""Clean-room checks for the trace-power control.

This uses a resultant and Newton recurrence, rather than the supplied
remainder/quotient multiplication trace.
"""
import sympy as sp

k, U, V, Z, s, t = sp.symbols("k U V Z s t")
a = -sp.Rational(4, 27)
v = k**2 * (k - 1)
p = sp.diff(v, k)
Ffield = sp.QQ.frac_field(U, V)
checks = 0


def same(lhs, rhs):
    global checks
    assert sp.cancel(lhs - rhs) == 0, (lhs, rhs)
    checks += 1


for m in (1, 2, 3, 7):
    f = v - v**(m + 1) / a**m
    rel = sp.Poly(-a**m * (f - U**2 * V), k, domain=Ffield)
    assert rel.LC() == 1 and rel.degree() == 3 * (m + 1)
    checks += 2

    # The resultant directly computes the full characteristic product in k;
    # it does not use the author's k-basis remainder trace.
    resultant = sp.resultant(rel.as_expr(), U**2 * Z - v, k)
    expected = U ** (2 * rel.degree()) * (
        Z ** (m + 1) - a**m / U ** (2 * m) * Z
        + a**m / U ** (2 * m) * V
    ) ** 3
    same(resultant, expected)

    # Newton sums for the v-tower, including the m=1 edge where the
    # vanishing range is empty.
    n = m + 1
    q = sp.Poly(Z**n - a**m * Z + a**m * U**2 * V, Z, domain=Ffield)
    coeff = [q.nth(n - i) for i in range(1, n + 1)]
    sums = []
    for j in range(1, n):
        value = -j * coeff[j - 1]
        value -= sum(coeff[i - 1] * sums[j - i - 1] for i in range(1, j))
        sums.append(sp.cancel(value))
    assert all(value == 0 for value in sums[: m - 1])
    assert sums[m - 1] == m * a**m
    checks += 2

    # Direct source-coordinate check and a small exact moment sample.
    ks = 1 + s**2 * t
    P = s * p.subs(k, ks)
    Q = sp.cancel(f.subs(k, ks) / P**2)
    assert sp.denom(Q) == 1
    checks += 1
    jac = sp.diff(P, s) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, s)
    same(jac, (1 - (m + 1) * (v / a) ** m).subs(k, ks))

    qk = sp.cancel(f / p**2)
    for i in range(4):
        for j in range(3):
            if i - 2 * j == 1:
                assert sp.cancel(sp.integrate(p**i * qk**j, (k, 1, 0))) == 0
            checks += 1

# The critical divisor is disjoint from p*v: its zeros are retained and do
# not lie on the missing boundary k=0.
for m in (1, 2, 7):
    critical = sp.Poly(1 - (m + 1) * (v / a) ** m, k)
    assert sp.gcd(critical, sp.Poly(p * v, k)).degree() == 0
    checks += 1

print(f"PASS-CLEAN-ROOM: {checks} resultant, Newton, source, moment, and pole checks")
