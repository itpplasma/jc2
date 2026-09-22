#!/usr/bin/env python3
"""Exact original-source and multiplication-trace controls, not a JC2 test."""
import sympy as sp

k, U, V, Z, s, t, c, u = sp.symbols("k U V Z s t c u")
a = -sp.Rational(4, 27)
v = k**2 * (k - 1)
p = sp.diff(v, k)
field = sp.QQ.frac_field(U, V)
checks = 0


def equal(actual, expected):
    global checks
    assert sp.cancel(actual - expected) == 0, (actual, expected)
    checks += 1


def bracket(F, G, x, y):
    return sp.diff(F, x) * sp.diff(G, y) - sp.diff(F, y) * sp.diff(G, x)


def quotient_trace(element, relation):
    """Trace of multiplication using the k-basis, without Newton sums."""
    element = sp.Poly(element, k, domain=field)
    n = relation.degree()
    diagonal = []
    for i in range(n):
        image = (element * sp.Poly(k**i, k, domain=field)).rem(relation)
        diagonal.append(image.nth(i))
    return sp.cancel(sum(diagonal))


for m in range(1, 7):
    f = v - v ** (m + 1) / a**m
    relation = sp.Poly(-a**m * (f - U**2 * V), k, domain=field)
    equal(quotient_trace(1, relation), 3 * (m + 1))
    for j in range(1, m):
        equal(quotient_trace(v**j / U ** (2 * j), relation), 0)
    expected = 3 * m * a**m / U ** (2 * m)
    observed = quotient_trace(v**m / U ** (2 * m), relation)
    equal(observed, expected)
    assert sp.cancel(observed - expected / 3) != 0  # omitted tower factor
    checks += 1

    critical = sp.Poly(1 - (m + 1) * (v / a)**m, k)
    assert sp.gcd(critical, sp.Poly(p * v, k)).degree() == 0
    assert sp.gcd(critical, critical.diff()).degree() == 0
    checks += 2

    chart_J = sp.expand(u * critical.as_expr().subs(k, c * u))
    equal(chart_J / u - 1,
          -(m + 1) * (c**2 * u**2 * (c * u - 1) / a)**m)
    assert sp.Poly(chart_J / u - 1, u).terms()[-1][0][0] == 2 * m
    checks += 1

    if m <= 3:
        ks = 1 + s**2 * t
        P = s * p.subs(k, ks)
        Q = sp.cancel(f.subs(k, ks) / P**2)
        assert sp.denom(Q) == 1
        checks += 1
        equal(bracket(P, Q, s, t), critical.as_expr().subs(k, ks))
        Q0 = t / (3 * ks - 2)**2
        equal(bracket(P, Q0, s, t), 1)

    if m <= 2:
        n = relation.degree()
        element = sp.Poly(v / U**2, k, domain=field)
        columns = []
        for i in range(n):
            rem = (element * sp.Poly(k**i, k, domain=field)).rem(relation)
            columns.append([rem.nth(j) for j in range(n)])
        matrix = sp.Matrix.hstack(*(sp.Matrix(col) for col in columns))
        expected_char = (Z**(m + 1) - a**m / U**(2*m) * Z
                         + a**m / U**(2*m) * V)**3
        equal(matrix.charpoly(Z).as_expr(), expected_char)

print(f"PASS: {checks} exact source, field-trace, characteristic, and pole checks")
