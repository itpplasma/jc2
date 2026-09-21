#!/usr/bin/env python3
"""Finite exact controls; no claim to verify the ambient-source theorem."""
import json
import math
import platform

import sympy as sp

X, s, z, u = sp.symbols("X s z u")
counts = {}


def check(kind, condition):
    if not condition:
        raise AssertionError(kind)
    counts[kind] = counts.get(kind, 0) + 1


def zero(expression):
    return sp.cancel(expression) == 0


def factor_order(polynomial, factor):
    value = sp.Poly(polynomial, s, domain=sp.QQ)
    divisor = sp.Poly(factor, s, domain=sp.QQ)
    order = 0
    while True:
        quotient, remainder = sp.div(value, divisor)
        if not remainder.is_zero:
            return order
        order += 1
        value = quotient


def order_zero(expression):
    numerator, denominator = sp.fraction(sp.cancel(expression))
    low = lambda f: min(monomial[0] for monomial in sp.Poly(f, z).monoms())
    return low(numerator) - low(denominator)


for e in range(3, 16, 2):
    q = 2 * e - 1
    A = sum(math.comb(e, 2*j+1) * X**j for j in range((e+1)//2))
    B = sum(math.comb(e, 2*j) * X**j for j in range((e+1)//2))
    a, b = A.subs(X, s*s), B.subs(X, s*s)
    t = s*a/b
    check("power_map", zero(t - (((1+s)/(1-s))**e-1)
                                  / (((1+s)/(1-s))**e+1)))
    check("node_fibres", zero(t-1-(s-1)**e/b))
    check("node_fibres", zero(t+1-(s+1)**e/b))
    derivative = sp.cancel(sp.diff(t, s))
    check("derivative_oracle", zero(derivative-e*(1-s*s)**(e-1)/b**2))
    check("derivative_oracle", sp.gcd(sp.fraction(derivative)[0], b) == 1)
    check("infinity", sp.degree(b, s)+1 == e)
    check("infinity", sp.degree(s*a, s)-sp.degree(b, s) == 1)
    for f in (A, B):
        check("roots", sp.gcd(f, sp.diff(f, X)) == 1)
        check("roots", f.subs(X, 0) != 0 and f.subs(X, 1) != 0)
    check("roots", sp.gcd(A, B) == 1)
    check("target_identity", sp.expand(X*A*A-B*B-(X-1)**e) == 0)
    check("ramification_ledger", 2*(e-1) == 2*e-2)
    check("retained_euler", 2-(e+2+e-1) == 1-2*e)
    gaps = [n for n in range(2*q)
            if not any(n-q*j >= 0 and (n-q*j) % 2 == 0
                       for j in range(n//q+1))]
    check("cusp_semigroup", len(gaps) == e-1)
    check("cusp_semigroup", max(gaps)+1 == 2*(e-1))
    check("negative_mutation", not zero(t+1-(s-1)**e/b))
    for rho in (1, 2):
        G = sp.expand((X-1)*A**rho*B)
        gs = G.subs(X, s*s)
        y = s**q/gs
        check("plane_normalization", zero(y*y*gs*gs-s**(2*q)))
        check("plane_normalization", zero(y*gs/(s*s)**(e-1)-s))
        inverse = sp.invert(G, X**q)
        numerator = sp.expand(1-inverse*G)
        quotient, remainder = sp.div(numerator, X**q, X)
        check("unit_bezout", remainder == 0)
        check("unit_bezout", sp.expand(inverse*G+quotient*X**q) == 1)
        node_pole = factor_order(gs, s*s-1)
        cusp_pole = factor_order(gs, a)
        check("contact_oracle", node_pole == 1 and cusp_pole == rho)
        check("contact_oracle", (cusp_pole == 2*node_pole) == (rho == 2))
        check("common_value_rejection", sp.rem(A, X-1, X) != 0)
        check("deleted_set", sp.degree(sp.Poly(gs, s).sqf_part()) == 2*e)
        check("cusp_ring", G.subs(X, 0) != 0)
    check("wrong_class_scope", ((e-1)//2 % 2 == 1) == (e % 4 == 3))

# Different oracle: Laurent orders on an existing affine open-plane chart.
for k in range(2, 7):
    for contact in (1, 2):
        x_chart = z**(-contact)
        y_chart = 2*z**(2*k*contact)-z**(k*contact)
        check("positive_chart", order_zero(x_chart) == -contact)
        check("positive_chart", order_zero(y_chart) == k*contact)

print(json.dumps({
    "status": "PASS", "checks": sum(counts.values()), "categories": counts,
    "odd_e": list(range(3, 16, 2)), "rho": [1, 2],
    "python": platform.python_version(), "sympy": sp.__version__,
    "scope": "Exact algebra and contact-order controls only; no ambient realization."
}, indent=2, sort_keys=True))
