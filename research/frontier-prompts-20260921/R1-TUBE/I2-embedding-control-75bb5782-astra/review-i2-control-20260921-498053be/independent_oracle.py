#!/usr/bin/env python3
"""Independent algebraic oracle for the I=2 carrier/contact control.

This is deliberately separate from check_i2_embedding.py.  It checks the
displayed chart, curve, local contact, singular-locus, and auxiliary-map
identities, and includes positive and mutation controls.  It does not test
existence of a Keller pair or a source action.
"""
from __future__ import annotations

import json
import platform

import sympy as sp


u, w, x, y, v = sp.symbols("u w x y v")
W = x**4 * y + x**2
G = sp.expand(
    u**5
    + (w - 20) * (u**4 - w**3 * u**3 + w**12 * (w - 10) * (w - 11))
)
H = sp.expand(x**5 * G.subs({u: 1 / x, w: W}))


def eq(ok: bool, label: str, counts: list[str]) -> None:
    if not ok:
        raise AssertionError(label)
    counts.append(label)


def main() -> None:
    checks: list[str] = []

    # Independent reconstruction of the two chart transition and strict
    # transform.  The first equation is W=w; the second is H=u^-5 G.
    eq(sp.expand(W.subs({x: 1 / u, y: u**4 * w - u**2}) - w) == 0,
       "chart W transition", checks)
    eq(sp.expand(H.subs({x: 1 / u, y: u**4 * w - u**2}) - u**(-5) * G) == 0,
       "strict transform", checks)
    eq(H.subs(x, 0) == 1, "no x=0 component", checks)

    # Eisenstein at w-20, checked coefficientwise rather than by factor().
    P = sp.Poly(G, u, domain=sp.QQ.frac_field(w))
    p = sp.Poly(w - 20, w, domain=sp.QQ)
    coeffs = P.all_coeffs()
    eq(P.degree() == 5 and coeffs[0] == 1, "monic degree five", checks)
    eq(all(sp.rem(sp.Poly(c, w, domain=sp.QQ), p).is_zero
           for c in coeffs[1:]), "all lower coefficients p-divisible", checks)
    c0 = sp.Poly(coeffs[-1], w, domain=sp.QQ)
    eq(sp.rem(c0, p).is_zero, "constant p-divisible", checks)
    eq(not sp.rem(sp.quo(c0, p), p).is_zero,
       "constant not p-squared-divisible", checks)
    eq(sp.Poly(G, u, w, domain=sp.QQ).is_irreducible,
       "supplemental rational irreducibility", checks)

    # The exact boundary divisor and all local contact residuals.
    eq(sp.factor(G.subs(u, 0)) == w**12 * (w - 20) * (w - 10) * (w - 11),
       "boundary intersection divisor", checks)
    scaled = sp.cancel(G.subs(u, w**3 * v) / w**12)
    residual = sp.expand(scaled.subs(w, 0) / (-20))
    eq(sp.denom(scaled) == 1, "order-three scaled equation polynomial", checks)
    eq(residual == v**4 - v**3 + 110, "four-branch residual", checks)
    eq(sp.gcd(sp.Poly(residual, v), sp.Poly(sp.diff(residual, v), v)).degree() == 0,
       "residual squarefree", checks)
    eq(sp.expand(G.subs(w, 0) - u**4 * (u - 20)) == 0,
       "retained point over w=0", checks)

    for a, b in ((10, 11), (11, 10)):
        q = u**2 + (a - 20) * (u - a**3)
        eq(sp.expand(G.subs(w, a) - u**3 * q) == 0,
           f"triple factor at {a}", checks)
        eq(q.subs(u, 0) != 0 and sp.discriminant(q, u) != 0,
           f"two simple retained roots at {a}", checks)
        eq(sp.diff(G, w).subs({u: 0, w: a}) != 0,
           f"smooth missing branch at {a}", checks)
        eq(sp.diff(G, u).subs({u: 0, w: a}) == 0
           and sp.diff(G, u, 2).subs({u: 0, w: a}) == 0
           and sp.diff(G, u, 3).subs({u: 0, w: a}) != 0,
           f"order-three projection at {a}", checks)

    # A full Groebner elimination independently pins the singular locus down
    # to (u,w)=(0,0), rather than merely checking that w=0 is necessary.
    J = sp.groebner([G, sp.diff(G, u), sp.diff(G, w)], u, w,
                    order="lex", domain=sp.QQ)
    eq(any(sp.factor(q.as_expr()) == w**13 for q in J.polys),
       "singular locus has w=0", checks)
    eq(any(sp.factor(q.as_expr().subs(w, 0)) == u**3
           for q in J.polys), "singular locus has u=0", checks)

    # Literal source-coordinate orders on the two types of missing branch.
    eq(sp.factor((u**4 * w - u**2) / u**2) == u**2 * w - 1,
       "y has order two per M-contact", checks)
    y_contact = sp.expand((u**4 * w - u**2).subs(u, w**3 * v))
    eq(sp.Poly(y_contact, w).terms()[-1][0][0] >= 6,
       "order-six y on contact-three branch", checks)

    # The auxiliary finite-map candidate is not Keller and has normal index 2.
    jac = -sp.diff(W, x)
    eq(sp.factor(jac) == -2 * x * (2 * x**2 * y + 1),
       "auxiliary-map Jacobian", checks)
    eq(jac.subs({x: 1, y: -sp.Rational(1, 2)}) == 0,
       "auxiliary map has affine critical point", checks)
    eq(sp.diff(u**4 * w - u**2, u).subs(u, 0) == 0
       and sp.diff(u**4 * w - u**2, u, 2).subs(u, 0) != 0,
       "auxiliary map normal index two", checks)

    # Deliberate mutations: each must destroy a claimed certificate.
    wrong_y = u**4 * w - u
    eq(sp.expand(W.subs({x: 1 / u, y: wrong_y}) - w) != 0,
       "mutation wrong chart rejected", checks)
    wrong_contact = sp.cancel(G.subs(u, w**2 * v) / w**12)
    eq(sp.denom(wrong_contact) != 1, "mutation wrong contact rejected", checks)
    erased_end = sp.expand(
        u**5 + (w - 20) * (u**4 - w**3 * u**3 + w**12 * (w - 10))
    )
    eq(sp.factor(erased_end.subs(u, 0)) != G.subs(u, 0),
       "mutation erased end rejected", checks)
    wrong_prime = sp.expand(
        u**5 + (w - 19) * (u**4 - w**3 * u**3
                           + w**12 * (w - 10) * (w - 11))
    )
    wrong_c0 = sp.Poly(wrong_prime, u,
                       domain=sp.QQ.frac_field(w)).all_coeffs()[-1]
    eq(not sp.rem(sp.Poly(wrong_c0, w, domain=sp.QQ), p).is_zero,
       "mutation wrong Eisenstein prime rejected", checks)

    print(json.dumps({
        "checks": len(checks),
        "mutation_controls": 4,
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "status": "PASS-INDEPENDENT-ALGEBRAIC-CONTROL",
    }, sort_keys=True))


if __name__ == "__main__":
    main()
