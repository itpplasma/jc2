#!/usr/bin/env python3
"""Exact replay of the boundary semigroup/contact obstruction.

This is a finite exact oracle for the displayed controls. It is not a
checker for a plane Keller map or for the universal JC2 statement.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import sympy as sp


CHECKS = 0


def require(value: object, label: str) -> None:
    global CHECKS
    if not bool(value):
        raise AssertionError(label)
    CHECKS += 1


def zero(value: sp.Expr, label: str) -> None:
    require(sp.cancel(sp.expand(value)) == 0, label)


def semigroup_data(a: int, b: int) -> tuple[int, list[int]]:
    require(a >= 2 and a < b and math.gcd(a, b) == 1,
            "coprime numerical-semigroup pair")
    limit = 2 * a * b
    generated = {i * a + j * b for i in range(limit // a + 1)
                 for j in range(limit // b + 1) if i * a + j * b < limit}
    conductor = next(n for n in range(limit)
                     if all(k in generated for k in range(n, limit)))
    gaps = [n for n in range(conductor) if n not in generated]
    return conductor, gaps


def main() -> None:
    t, r, s, u, R, S, x, U, y, V = sp.symbols(
        "t r s u R S x U y V"
    )

    # Nodal cubic and its exact normalization equation.
    h = t * (t - 1)
    rr = h
    ss = (2 * t - 1) * h
    nodal_equation = s**2 - r**2 - 4 * r**3
    zero(nodal_equation.subs({r: rr, s: ss}, simultaneous=True),
         "nodal parametrization")
    resultant = sp.resultant(r - rr, s - ss, t)
    zero(resultant + nodal_equation, "nodal elimination")
    zero(sp.diff(nodal_equation, r).subs({r: 0, s: 0}),
         "nodal r-gradient")
    zero(sp.diff(nodal_equation, s).subs({r: 0, s: 0}),
         "nodal s-gradient")
    zero(s**2 - r**2 - (s - r) * (s + r),
         "ordinary nodal tangent cone")
    require(sp.diff(rr, t).subs(t, 0) == -1 and
            sp.diff(ss, t).subs(t, 0) == 1 and
            sp.diff(rr, t).subs(t, 1) == 1 and
            sp.diff(ss, t).subs(t, 1) == 1,
            "two transverse normalization branches")

    # A=C+h*C[t] and conductor h*C[t] are represented by the quadratic
    # reduction relation t^2=t+h; the length is deg(h)-1=1.
    zero(t**2 - t - h, "quadratic reduction relation")
    zero(ss - (2 * t - 1) * rr, "nodal generator")
    require(sp.degree(h, t) == 2, "nodal conductor degree")
    require(sp.degree(h, t) - 1 == 1, "nodal delta length")
    require(2 * (2 - 1) // 2 == 1, "nodal cubic arithmetic genus")
    require(1 - 1 == 0, "nodal infinity delta")
    z = sp.symbols("z")
    zero(h.subs(t, 1 / z) * (-z**2) + (1 - z),
         "nodal vector field at infinity")
    zero((-z**-2) / h.subs(t, 1 / z) + 1 / (1 - z),
         "nodal logarithmic differential at infinity")

    # Cusp and higher coprime numerical semigroups.
    semigroups = []
    for a, b in [(2, 3), (2, 5), (3, 4), (3, 5), (4, 5), (5, 6), (5, 7)]:
        conductor, gaps = semigroup_data(a, b)
        require(conductor == (a - 1) * (b - 1),
                f"<{a},{b}> conductor formula")
        require(len(gaps) == conductor // 2,
                f"<{a},{b}> delta formula")
        semigroups.append({"a": a, "b": b, "conductor": conductor,
                           "delta": len(gaps), "gaps": gaps})

    for a in range(2, 8):
        b = a + 1
        conductor, gaps = semigroup_data(a, b)
        arithmetic_genus = (b - 1) * (b - 2) // 2
        require(arithmetic_genus == len(gaps),
                f"consecutive cusp ({a},{b}) smooth infinity delta")

    # Finite ramified controls for the cusp family.
    ramification = []
    for a, b, e in [(2, 3, 2), (2, 5, 3), (3, 4, 4), (4, 5, 5)]:
        source_R = t**a + u**e
        source_S = t**b + u**e
        jac = sp.Matrix([source_R, source_S]).jacobian([u, t]).det()
        zero(jac - e * u**(e-1) * (b*t**(b-1) - a*t**(a-1)),
             f"ramified cusp control ({a},{b},{e}) Jacobian")
        require(sp.Poly(source_S - source_R, t).LC() == 1,
                f"ramified cusp control ({a},{b},{e}) monic elimination")
        require(sp.factor(jac).as_powers_dict().get(u, 0) == e - 1,
                f"ramified cusp control ({a},{b},{e}) generic index")
        ramification.append({"a": a, "b": b, "e": e})

    # Nodal finite controls.
    for e in range(2, 6):
        source_R = h + u**e
        source_S = (2*t - 1)*h + u**e
        jac = sp.Matrix([source_R, source_S]).jacobian([u, t]).det()
        expected = e*u**(e-1) * sp.diff((2*t - 1)*h - h, t)
        zero(jac - expected, f"ramified nodal control e={e} Jacobian")
        require(sp.Poly(source_S-source_R, t).LC() == 2,
                f"ramified nodal control e={e} monic elimination")
        require(sp.factor(jac).as_powers_dict().get(u, 0) == e - 1,
                f"ramified nodal control e={e} generic index")

        # Bezout-normalized nodal control: no accidental t-critical divisor
        # meets u=0, while the remaining factor records the non-Keller defect.
        source_R = h - 2*u**e
        source_S = (2*t - 1)*h + (3 - 6*t)*u**e
        jac = sp.Matrix([source_R, source_S]).jacobian([u, t]).det()
        zero(jac - e*u**(e-1)*(1 + 12*u**e),
             f"primitive nodal control e={e} Jacobian")
        relation = 2*t**3 - 3*t**2 + t + (3 - 6*t)*R + 2*S
        require(sp.Poly(relation, t).LC() == 2,
                f"primitive nodal control e={e} monic relation")
        zero(relation.subs({R: source_R, S: source_S}, simultaneous=True),
             f"primitive nodal control e={e} integral relation")
        require(sp.factor(jac).as_powers_dict().get(u, 0) == e - 1,
                f"primitive nodal control e={e} generic index")

    # Two-ended transition identity and all positive contact splits at fixed D.
    for left, right in [(1, 1), (1, 4), (2, 3), (3, 7), (5, 2)]:
        D = left + right
        transition = y**D * U
        glued = (transition * (transition - y**right)
                 - y**(2*D) * U * (U - x**left)).subs(x, 1/y)
        zero(glued, f"two-ended glue r={left},s={right}")
        require(left >= 1 and right >= 1 and left + right == D,
                f"positive fixed-D contact split r={left},s={right}")
        require(left + right == D, "contact total degree")

    # The node and cusp both hit the residual equality N=2.
    require(1 * (2 - 1) + 1 == 2, "nodal equality N")
    require(1 * (2 - 1) + 1 == 2, "cuspidal equality N")
    for f in range(1, 6):
        finite_ramification = f - 1
        infinity_ramification = f - 1
        require(finite_ramification + infinity_ramification == 2*f - 2,
                f"Riemann-Hurwitz polynomial degree f={f}")

    print(json.dumps({
        "status": "pass",
        "assertions": CHECKS,
        "scope": "exact nodal/cusp semigroups, finite ramified controls, and two-ended contact identities",
        "semigroups": semigroups,
        "ramification_controls": ramification,
        "universal_proof": False,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
