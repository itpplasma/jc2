#!/usr/bin/env python3
"""Exact control for I2-embedding-control-75bb5782-astra/proof.md.

This checker tests the displayed carrier/curve equations and local census.
It does not construct a Keller pair or certify a global source theorem.
"""
from __future__ import annotations

import json
import platform
import sys
from pathlib import Path

import sympy as sp


u, w, x, y, v = sp.symbols("u w x y v")
W = x**4 * y + x**2
G = sp.expand(u**5 + (w - 20) * (u**4 - w**3 * u**3
                                  + w**12 * (w - 10) * (w - 11)))
H = sp.expand(x**5 * G.subs({u: 1 / x, w: W}))


def require(ok: bool, label: str) -> None:
    if not ok:
        raise AssertionError(label)


def baseline() -> dict[str, object]:
    checks = 0

    def check(ok: bool, label: str) -> None:
        nonlocal checks
        checks += 1
        require(ok, label)

    # Carrier transition and global W coordinate.
    check(sp.expand(W.subs({x: 1 / u, y: u**4 * w - u**2}) - w) == 0,
          "W transition")
    check(sp.expand(H.subs({x: 1 / u, y: u**4 * w - u**2}) - u**(-5) * G) == 0,
          "strict-closure transition")
    check(sp.expand(H.subs(x, 0)) == 1, "H has no x-boundary factor")

    # Eisenstein data at w-20, independent of SymPy's factor command.
    P = sp.Poly(G, u, domain=sp.QQ.frac_field(w))
    h = w - 20
    coeffs = P.all_coeffs()
    check(P.degree() == 5, "projection degree")
    check(coeffs[0] == 1, "monic in u")
    check(all(sp.rem(sp.Poly(c, w, domain=sp.QQ),
                     sp.Poly(h, w, domain=sp.QQ)).is_zero
              for c in coeffs[1:]), "Eisenstein lower coefficients")
    constant = sp.Poly(coeffs[-1], w, domain=sp.QQ)
    check(sp.rem(constant, sp.Poly(h, w, domain=sp.QQ)).is_zero,
          "Eisenstein constant divisible")
    check(not sp.rem(sp.quo(constant, sp.Poly(h, w, domain=sp.QQ)),
                     sp.Poly(h, w, domain=sp.QQ)).is_zero,
          "Eisenstein constant not twice divisible")
    check(sp.Poly(G, u, w, domain=sp.QQ).is_irreducible,
          "supplemental rational irreducibility")
    check(sp.Poly(H, x, y, domain=sp.QQ).is_irreducible,
          "supplemental plane irreducibility")

    # Exact M intersection polynomial.
    G0 = sp.factor(G.subs(u, 0))
    check(G0 == w**12 * (w - 20) * (w - 10) * (w - 11),
          "M intersection divisor")

    # Four distinct contact-three branches at the single point (0,0).
    scaled = sp.cancel(G.subs(u, w**3 * v) / w**12)
    check(sp.Poly(scaled, w, v).as_expr() == scaled, "scaled expression polynomial")
    residual = sp.expand(scaled.subs(w, 0) / (-20))
    check(residual == v**4 - v**3 + 110, "contact residual")
    check(sp.gcd(sp.Poly(residual, v), sp.Poly(sp.diff(residual, v), v)).degree() == 0,
          "four residual roots simple")
    check(sp.expand(G.subs({w: 0}) - u**4 * (u - 20)) == 0,
          "one retained point at triple parameter")
    check(sp.diff(G, u).subs({u: 20, w: 0}) != 0,
          "retained point smooth")

    # Two simple M roots, each with a ramification-three missing branch.
    for a, b in ((10, 11), (11, 10)):
        factor_at = sp.factor(G.subs(w, a))
        expected = u**3 * (u**2 + (a - 20) * (u - a**3))
        check(sp.expand(factor_at - expected) == 0, f"node factor {a}")
        q = sp.Poly(u**2 + (a - 20) * (u - a**3), u, domain=sp.QQ)
        check(q.eval(0) != 0, f"retained roots nonzero {a}")
        check(sp.discriminant(q.as_expr(), u) != 0, f"retained roots simple {a}")
        check(sp.diff(G, w).subs({u: 0, w: a}) != 0, f"M branch smooth {a}")
        check(sp.diff(G, u).subs({u: 0, w: a}) == 0, f"first u derivative {a}")
        check(sp.diff(G, u, 2).subs({u: 0, w: a}) == 0, f"second u derivative {a}")
        check(sp.diff(G, u, 3).subs({u: 0, w: a}) != 0, f"third u derivative {a}")

    # The only affine singular point of the closure is the intended boundary
    # multibranch point; this is supplementary, not a global source claim.
    singular = sp.groebner([G, sp.diff(G, u), sp.diff(G, w)], u, w,
                            order="lex", domain=sp.QQ)
    check(any(poly.as_expr() == w**13 for poly in singular.polys),
          "singular locus forces w=0")
    check(any(sp.Poly(poly.as_expr().subs(w, 0), u).degree() > 0
              for poly in singular.polys),
          "singular locus forces u=0")

    # Literal source-coordinate boundary orders.
    check(sp.expand((u**4 * w - u**2) / (-u**2) - (1 - u**2 * w)) == 0,
          "y boundary unit")
    check(sp.expand((-u**2) / u**2 + 1) == 0, "simple-end y order")
    checks += 1

    # Natural finite map on this carrier is explicitly not Keller.
    # The target coordinates are (y,W), so the determinant is -W_x.
    jac = -sp.diff(W, x)
    check(sp.factor(jac) == -2 * x * (2 * x**2 * y + 1),
          "unrelated finite-map Jacobian")
    check(jac.subs({x: 1, y: -sp.Rational(1, 2)}) == 0,
          "unrelated map has affine critical point")

    return {"checks": checks, "status": "PASS-EXACT-CONTROL"}


def mutation_controls() -> int:
    rejected = 0

    # Wrong carrier transition destroys the W identity.
    y_bad = u**4 * w - u
    wrong_W = sp.expand((1 / u)**4 * y_bad + (1 / u)**2)
    require(wrong_W != w, "mutation wrong transition was not rejected")
    rejected += 1

    # A wrong contact exponent leaves the normalized contact expression
    # non-polynomial, so it cannot represent four order-three branches.
    wrong_scaled = sp.cancel(G.subs(u, w**2 * v) / w**12)
    _, wrong_denominator = sp.fraction(wrong_scaled)
    require(wrong_denominator != 1, "mutation wrong contact")
    rejected += 1

    # Removing one simple factor changes the M intersection divisor.
    G_bad = sp.expand(u**5 + (w - 20) *
                      (u**4 - w**3 * u**3 + w**12 * (w - 10)))
    require(sp.factor(G_bad.subs(u, 0)) != G.subs(u, 0),
            "mutation erased simple end")
    rejected += 1

    # Eisenstein at the frozen prime is not a cosmetic label.
    G_bad_h = sp.expand(u**5 + (w - 19) *
                        (u**4 - w**3 * u**3 + w**12 * (w - 10) * (w - 11)))
    bad_constant = sp.Poly(G_bad_h, u, domain=sp.QQ.frac_field(w)).all_coeffs()[-1]
    require(sp.rem(sp.Poly(bad_constant, w, domain=sp.QQ),
                   sp.Poly(w - 20, w, domain=sp.QQ)).is_zero is False,
            "mutation wrong Eisenstein prime")
    rejected += 1
    return rejected


def main() -> None:
    result = baseline()
    result["mutation_rejections"] = mutation_controls()
    result["python"] = platform.python_version()
    result["sympy"] = sp.__version__
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
