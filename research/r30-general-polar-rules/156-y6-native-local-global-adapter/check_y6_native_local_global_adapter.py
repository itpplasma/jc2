#!/usr/bin/env python3
"""Exact Y6 control for the native/local cyclic-dual adapter.

This does not recompute the reviewed local dual.  It checks that a complete
native column already leaves the regular local chart domain, that the chain
rule is exact, that the obvious regular-part projection fails, and that the
displayed source slice is outside the native submersion hypotheses.
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


X, Y, x, y, t, v, c, s = sp.symbols("X Y x y t v c s")


def jac(left: sp.Expr, right: sp.Expr, a: sp.Symbol, b: sp.Symbol) -> sp.Expr:
    return sp.expand(sp.diff(left, a) * sp.diff(right, b)
                     - sp.diff(left, b) * sp.diff(right, a))


def laurent_terms(expr: sp.Expr) -> dict[tuple[int, int], sp.Expr]:
    out: dict[tuple[int, int], sp.Expr] = {}
    for term in sp.Add.make_args(sp.expand(expr)):
        powers = term.as_powers_dict()
        et = powers.get(t, sp.Integer(0))
        ev = powers.get(v, sp.Integer(0))
        assert et.is_Integer and ev.is_Integer, (term, et, ev)
        key = (int(et), int(ev))
        out[key] = sp.cancel(out.get(key, 0) + term / (t**et * v**ev))
    return {key: sp.cancel(value) for key, value in out.items()
            if value != 0}


def coefficient(expr: sp.Expr, et: int, ev: int) -> sp.Expr:
    return laurent_terms(expr).get((et, ev), sp.Integer(0))


def main() -> None:
    H = Y * (X**2 * Y**3 - 1)
    delta = X**4 * Y**4 - X**2 * Y
    P = sp.expand(H**2 + X + c * delta)

    # Native degree and the first successful shear.
    degree = sp.Poly(P, X, Y).total_degree()
    assert degree == 12
    sheared = sp.expand(P.subs({X: x + y, Y: y}, simultaneous=True))
    y_leading = sp.Poly(sheared, x, y).coeff_monomial(y**degree)
    assert y_leading == 1
    assert sp.Poly(P, X, Y).degree(Y) == 8
    cutoff = 2 * degree * degree - degree
    assert cutoff == 276
    assert (0, 1) != (0, 0) and 1 < degree and 0 + 1 <= cutoff

    # Original and transported sheared charts.
    X_chart = t**3
    Y_chart = t**-2 + v / 3
    x_sheared_chart = X_chart - Y_chart
    B_original = sp.expand(P.subs({X: X_chart, Y: Y_chart}, simultaneous=True))
    B_sheared = sp.expand(
        sheared.subs({x: x_sheared_chart, y: Y_chart}, simultaneous=True))
    assert sp.cancel(B_original - B_sheared) == 0
    chart_det = sp.expand(jac(X_chart, Y_chart, t, v))
    assert chart_det == t**2

    # The complete native column q=y is not in the regular local source ring.
    q_chart = Y_chart
    assert coefficient(q_chart, -2, 0) == 1
    response = sp.expand(jac(B_original, q_chart, t, v))
    native_response = sp.expand(
        chart_det * sp.diff(P, X).subs({X: X_chart, Y: Y_chart},
                                       simultaneous=True))
    assert sp.cancel(response - native_response) == 0
    assert coefficient(response, -3, 1) == 4
    assert coefficient(response, -1, 2) == 8

    # The reviewed local functional, evaluated on the naive regular-part
    # projection of this native response, gives a nonzero value.
    terms = laurent_terms(response)
    regular_part = sum(coef * t**et * v**ev
                       for (et, ev), coef in terms.items() if et >= 0)
    ell = {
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
    ell_value = sp.cancel(sum(value * coefficient(regular_part, *key)
                              for key, value in ell.items()))
    assert ell_value == -sp.Rational(71, 8)

    # The source slice is not a submersion for any parameter c.  The
    # parameterization below is exact; the final polynomial has a nonzero
    # constant term, so every c has a nonzero complex root by FTA.
    critical_x = 4 * s**3
    critical_y = 1 / (4 * s**2)
    critical_c = 1 / s - sp.Rational(3, 256) / s**8
    substitutions = {X: critical_x, Y: critical_y, c: critical_c}
    assert sp.factor(sp.diff(P, X).subs(substitutions, simultaneous=True)) == 0
    assert sp.factor(sp.diff(P, Y).subs(substitutions, simultaneous=True)) == 0
    critical_equation = sp.expand(c * s**8 - s**7 + sp.Rational(3, 256))
    assert sp.factor(critical_c * s**8 - s**7 + sp.Rational(3, 256)) == 0
    assert critical_equation.subs(s, 0) == sp.Rational(3, 256)

    receipt = {
        "status": "PASS_EXACT_NATIVE_ADAPTER_GAP_CONTROL",
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "degree": degree,
        "shear": 1,
        "cutoff": cutoff,
        "native_column": "q=y, (i,j)=(0,1)",
        "chart_determinant": str(chart_det),
        "negative_response_terms": {
            "t^-3*v": str(coefficient(response, -3, 1)),
            "t^-1*v^2": str(coefficient(response, -1, 2)),
        },
        "naive_regular_part_pairing": str(ell_value),
        "critical_parameter_equation": str(critical_equation),
        "nonclaims": [
            "does not recompute or review the local cyclic dual",
            "does not identify local and complete native cokernels",
            "does not prove source-uniform target nonvanishing",
            "does not prove JC2",
        ],
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
