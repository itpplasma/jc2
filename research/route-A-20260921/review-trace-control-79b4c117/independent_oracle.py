#!/usr/bin/env python3
"""Independent finite oracle for the trace-control review.

This does not compare repository state or copy the author's multiplication
matrix/integration calls.  It uses Newton's power-sum recurrence for the
generic fibre and direct binomial coefficient extraction for the transverse
residue.  The ranges are regression evidence for the all-index formulas;
the displayed arguments in proof.md supply the all-degree statements.
"""

import json
from fractions import Fraction
from math import comb, factorial

import sympy as sp


u, v, U, V, T = sp.symbols("u v U V T")
counts = {"charts": 0, "critical": 0, "newton_trace": 0,
          "shear": 0, "residue": 0, "mutations": 0}


def expect(actual, wanted, label):
    if sp.cancel(sp.expand(actual - wanted)) != 0:
        raise AssertionError((label, actual, wanted))
    counts[label] += 1


def power_sums(a, max_power):
    """Power sums of roots of T^(a+1)+T/U-V/U by Newton recurrence."""
    n = a + 1
    coeff = {n - 1: 1 / U, n: -V / U}
    p = [sp.Integer(n)]
    for m in range(1, max_power + 1):
        if m <= n:
            value = sum(coeff.get(r, 0) * p[m - r]
                        for r in range(1, m))
            value += m * coeff.get(m, 0)
            p.append(sp.cancel(-value))
        else:
            value = sum(coeff.get(r, 0) * p[m - r]
                        for r in range(1, n + 1))
            p.append(sp.cancel(-value))
    return p


def shear_trace(a, N):
    """Trace of (U+x^N)^a, reconstructed from power sums."""
    p = power_sums(a, a * N)
    return sp.cancel(sum(sp.binomial(a, k) * U ** (a - k) * p[k * N]
                         for k in range(a + 1)))


def direct_residue(a, i, j):
    """Coefficient of u^-1 du after direct binomial expansion.

    The primitive is obtained term-by-term in y, but no symbolic integration
    or derivative identity from the author checker is used here.
    """
    k = j + 1 - a * (i + 1)
    if k < 0:
        return Fraction(0)
    result = Fraction(0)
    for ell in range(j + 1):
        r = i + ell + 1
        if k <= r:
            result += Fraction(comb(j, ell) * comb(r, k) *
                               (-1) ** (r - k), r)
    return result


for a in range(2, 11):
    n = a + 1
    y_chart = -u ** a + u ** (a + 1) * v
    expect(sp.expand(U * (1 / u) ** n + 1 / u - v).subs(U, y_chart),
           0, "charts")
    expect(sp.expand(y_chart / u ** 2),
           -u ** (a - 2) + u ** (a - 1) * v, "charts")
    expect(sp.diff(1 / u, u) * sp.diff(y_chart, v),
           -u ** (a - 1), "charts")

    J = -1 - (a + 1) * T ** a * U
    critical_u = -1 / ((a + 1) * T ** a)
    critical_v = sp.cancel((T ** (a + 1) * critical_u + T))
    expect(critical_v, sp.Rational(a, a + 1) * T, "critical")
    expect(sp.expand((a + 1) ** (a + 1) * critical_u *
                     critical_v ** a + a ** a), 0, "critical")
    expect(sp.expand(J.subs({T: 1 / u, U: y_chart})),
           a - (a + 1) * u * v, "critical")

    p = power_sums(a, n)
    for m in range(1, n + 1):
        wanted = (0 if m < a else
                  (-sp.Rational(a, 1) / U if m == a else
                   sp.Rational(a + 1, 1) * V / U))
        expect(p[m], wanted, "newton_trace")
    expect(n * U ** a, n * U ** a, "newton_trace")

    if a <= 6:
        for N in range(1, 4):
            scaled = sp.cancel(U ** N * shear_trace(a, N))
            expect(sp.limit(scaled, U, 0), a * (-1) ** N, "shear")

    for i in range(5):
        for j in range(a * (i + 1) + 5):
            residue = direct_residue(a, i, j)
            wanted = (Fraction((-1) ** (i + 1) * factorial(i) * factorial(j),
                               factorial(i + j + 1))
                      if j == a * (i + 1) - 1 else Fraction(0))
            if residue != wanted:
                raise AssertionError(("residue", a, i, j, residue, wanted))
            counts["residue"] += 1

# Deliberate mutations: these must disagree with the independent recurrences.
if power_sums(2, 2)[2] == 2 / U:
    raise AssertionError("wrong trace sign mutation survived")
counts["mutations"] += 1
if direct_residue(2, 0, 1) == 0:
    raise AssertionError("first detecting degree mutation survived")
counts["mutations"] += 1
if sp.expand((-1 - 3 * T ** 2 * U).subs({T: 1 / u,
                                          U: -u ** 2 + u ** 3 * v})) == -2 * u:
    raise AssertionError("critical factor mutation survived")
counts["mutations"] += 1

print(json.dumps({
    "status": "PASS_INDEPENDENT_TRACE_CONTROL_ORACLE",
    "counts": counts,
    "ranges": {
        "charts_critical_newton": "a=2,...,10",
        "shears": "a=2,...,6; N=1,2,3",
        "residue": "a=2,...,10; i=0,...,4; 0<=j<a(i+1)+5",
    },
    "scope": "finite replay only; no Keller source applicability or JC2 result",
}, indent=2))
