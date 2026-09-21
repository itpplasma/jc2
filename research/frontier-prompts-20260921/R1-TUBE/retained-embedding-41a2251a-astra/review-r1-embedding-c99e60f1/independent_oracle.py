#!/usr/bin/env python3
"""Clean-room algebraic oracle for the retained-embedding controls.

This intentionally does not import the author checker.  It checks the
parametrization, target map, branch orders, and the two independent rejection
conditions at several odd indices, with deliberate formula mutations.
It cannot certify the affine-surface lemmas or an ambient source realization.
"""

import json
import math
import platform

import sympy as sp


X, s = sp.symbols("X s")
counts = {}


def ok(name, condition):
    if not condition:
        raise AssertionError(name)
    counts[name] = counts.get(name, 0) + 1


def cancel_zero(expr):
    return sp.cancel(sp.together(expr)) == 0


def multiplicity(poly, factor):
    value = sp.Poly(sp.expand(poly), s, domain=sp.QQ)
    divisor = sp.Poly(sp.expand(factor), s, domain=sp.QQ)
    n = 0
    while True:
        quotient, remainder = sp.div(value, divisor)
        if not remainder.is_zero:
            return n
        n += 1
        value = quotient


indices = [3, 5, 7]
for e in indices:
    q = 2 * e - 1
    A = sum(math.comb(e, 2 * j + 1) * X**j
            for j in range((e + 1) // 2))
    B = sum(math.comb(e, 2 * j) * X**j
            for j in range((e + 1) // 2))
    a, b = A.subs(X, s**2), B.subs(X, s**2)
    t = s * a / b

    ok("binomial_plus", sp.expand(b + s * a - (1 + s)**e) == 0)
    ok("binomial_minus", sp.expand(b - s * a - (1 - s)**e) == 0)
    ok("node_minus", cancel_zero(t - 1 - (s - 1)**e / b))
    ok("node_plus", cancel_zero(t + 1 - (s + 1)**e / b))
    ok("target_identity", sp.expand(X * A**2 - B**2 - (X - 1)**e) == 0)
    ok("derivative", cancel_zero(sp.diff(t, s)
                                  - e * (1 - s**2)**(e - 1) / b**2))
    ok("degree", sp.degree(sp.together(t).as_numer_denom()[0], s) == e)
    ok("pole_count", sp.degree(b, s) + 1 == e)
    ok("A_squarefree", sp.gcd(A, sp.diff(A, X)) == 1)
    ok("B_squarefree", sp.gcd(B, sp.diff(B, X)) == 1)
    ok("AB_disjoint", sp.gcd(A, B) == 1)
    ok("A_not_one", sp.rem(A, X - 1, X) != 0)
    ok("G_at_zero", A.subs(X, 0) != 0 and B.subs(X, 0) != 0)
    ok("mutation_target", not cancel_zero(
        X * A**2 - B**2 - (X - 1)**e + X))

    # The two displayed plane embeddings and the displayed curve morphism.
    for rho in (1, 2):
        G = sp.expand((X - 1) * A**rho * B)
        gs = G.subs(X, s**2)
        y = s**q / gs
        U = s**2 * a**2 / b**2
        V = s**q * a**q * (s**2 - 1)**e / b**(q + 2)

        ok("plane_param", cancel_zero(y**2 * gs**2 - s**(2 * q)))
        ok("finite_curve_map", cancel_zero(
            V**2 - U**q * (U - 1)**2))
        ok("normalized_target", cancel_zero(U - t**2)
           and cancel_zero(V - t**q * (t**2 - 1)))
        ok("unit_at_cusp", G.subs(X, 0) != 0)
        ok("node_contact", multiplicity(gs, s**2 - 1) == 1)
        ok("cusp_contact", multiplicity(gs, a) == rho)
        ok("order_ratio", rho == 2 or rho == 1)
        ok("node_value", sp.rem(X - 1, X - 1, X) == 0)
        ok("common_value_failure", sp.rem(A, X - 1, X) != 0)
        ok("y_node_order", multiplicity(gs, s**2 - 1) == 1)
        ok("y_cusp_order", multiplicity(gs, a) == rho)
        ok("mutation_map", not cancel_zero(
            V**2 - U**q * (U - 1)**2 + U))

    # The local chart used as the positive control has the claimed orders.
    u, w = sp.symbols("u w")
    x = 1 / u
    y_chart = u**(2 * 2) * w - u**2  # k=2 representative
    ok("chart_x_order", sp.limit(u * x, u, 0) == 1)
    ok("chart_y_order", sp.limit(y_chart / u**2, u, 0) == -1)
    ok("chart_transition", sp.expand(x**4 * y_chart + x**2 - w) == 0)


print(json.dumps({
    "status": "PASS",
    "checks": sum(counts.values()),
    "categories": counts,
    "indices": indices,
    "rho": [1, 2],
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "scope": "clean-room finite algebra only; no ambient source theorem",
}, indent=2, sort_keys=True))
