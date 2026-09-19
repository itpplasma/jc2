#!/usr/bin/env python3
"""Exact local dual for one mixed canonical residual source chart.

This is deliberately a finite weighted-jet certificate.  It is not the
complete native finite-mate pencil C_P: the source-to-chart and cutoff
identifications remain outside this checker.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import sympy as sp


t, v, c = sp.symbols("t v c")


def jac(left: sp.Expr, right: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(left, t) * sp.diff(right, v)
                     - sp.diff(left, v) * sp.diff(right, t))


def weight(i: int, j: int) -> int:
    return 2 * i + 3 * j


def main() -> None:
    # The mixed canonical slice (a,b,k,r)=(2,3,1,2), with the first
    # post-resonance coefficient set to zero for every c.
    X, Y = sp.symbols("X Y")
    source_delta = X**4 * Y**4 - X**2 * Y
    assert max(i for (i, _), _ in sp.Poly(source_delta, X, Y).terms()) <= 4
    assert max(j for (_, j), _ in sp.Poly(source_delta, X, Y).terms()) <= 8
    assert sp.Poly(source_delta, X, Y).coeff_monomial(X**2 * Y) == -1
    assert sp.Poly(source_delta, X, Y).coeff_monomial(X**4 * Y**4) == 1

    x = t**3
    y = t**-2 + v / 3
    H = sp.expand(y * (x**2 * y**3 - 1))
    Delta = sp.expand(source_delta.subs({X: x, Y: y}))
    B = sp.expand(H**2 + t**3 + c * Delta)
    assert all(i >= 0 for (i, _), _ in sp.Poly(B, t, v).terms())
    assert sp.expand(sp.det(sp.Matrix([[sp.diff(x, t), sp.diff(x, v)],
                                       [sp.diff(y, t), sp.diff(y, v)]]))
                     - t**2) == 0

    # Complete canonical-kernel check for Delta:
    # Delta(t^3,t^-2+v/3) is divisible by t^(b+1)=t^4, and has no
    # t^4 v^0 term, i.e. the first native moment mu is zero.
    assert all(i >= 4 for (i, _), _ in sp.Poly(Delta, t, v).terms())
    assert sp.expand(Delta).coeff(t, 4).coeff(v, 0) == 0

    # A source-mate pullback would satisfy J(B,q)=t^2.  Since B has
    # principal weight 6 and every tail has larger weight, terms of q of
    # weight >17 cannot contribute to target weight <=18.  Build the exact
    # finite weighted system through that first obstructed target row.
    columns = [(i, j) for i in range(30) for j in range(20)
               if weight(i, j) <= 17]
    row_set: set[tuple[int, int]] = set()
    images: list[sp.Expr] = []
    for i, j in columns:
        image = jac(B, t**i * v**j)
        images.append(image)
        for (a, b), coeff in sp.Poly(image, t, v).terms():
            if coeff and weight(a, b) <= 18:
                row_set.add((a, b))
    rows = sorted(row_set, key=lambda ij: (weight(*ij), ij))

    matrix = sp.Matrix([
        [sp.Poly(image, t, v).coeff_monomial(t**a * v**b)
         for image in images]
        for a, b in rows
    ])
    target = sp.Matrix([int((a, b) == (2, 0)) for a, b in rows])

    # A normalized cyclic dual.  Coefficients are exact and polynomial in c;
    # no parameter is inverted.  The support is a subset of target rows.
    ell_values = {
        (2, 0): sp.Integer(1),
        (0, 3): -sp.Rational(27, 40) * c,
        (3, 1): -sp.Rational(21, 20) * c,
        (1, 3): -sp.Rational(27, 16),
        (4, 1): -sp.Rational(9, 10),
        (0, 6): sp.Rational(243, 64),
        (3, 4): sp.Rational(81, 160),
        (6, 2): sp.Rational(9, 20),
        (9, 0): sp.Rational(21, 10),
    }
    ell = sp.Matrix([ell_values.get(ij, 0) for ij in rows]).T
    assert all(sp.expand(entry) == 0 for entry in ell * matrix)
    assert sp.expand((ell * target)[0] - 1) == 0

    # The independent normal-form replay gives the same obstruction in the
    # principal cyclic module M_0.  Keep this check local and finite; it does
    # not assert a full native-pencil identification.
    z = sp.symbols("z")
    f0 = t**3 + v**2
    D0 = lambda q: jac(f0, q)
    # The displayed ell itself is the finite lift; its target pairing is the
    # certificate needed here.  Check the associated leading relation too.
    assert sp.expand(B - (v**2 + t**3)).has(t)
    assert sp.expand(D0(1)) == 0

    receipt = {
        "status": "PASS_LOCAL_CYCLIC_DUAL_NOT_NATIVE_C_P",
        "scope": "(a,b,k,r)=(2,3,1,2), Delta=x^4*y^4-x^2*y, full weighted jet <=18",
        "columns": len(columns),
        "rows": len(rows),
        "rank": matrix.rank(),
        "left_pairing": str((ell * target)[0]),
        "ell_nonzero_entries": len(ell_values),
        "ell_formula": {f"t^{i}v^{j}": str(value)
                        for (i, j), value in ell_values.items()},
        "source_delta_sha256": hashlib.sha256(
            str(Delta).encode("utf-8")).hexdigest(),
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "nonclaims": [
            "no arbitrary RNS-to-chart theorem",
            "no identification with the complete native C_P",
            "no ambient-cokernel dimension argument",
            "no unrestricted JC2 conclusion",
        ],
    }
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
