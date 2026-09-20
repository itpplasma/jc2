#!/usr/bin/env python3
"""Replay the corrected formal HK Lambda_3 no-go identity."""
from __future__ import annotations

import json
import platform

import sympy as s


def trunc(expr: s.Expr, variable: s.Symbol, order: int) -> s.Expr:
    return s.series(expr, variable, 0, order).removeO().expand()


def form(f: s.Expr, g: s.Expr, t: s.Symbol, w: s.Symbol) -> tuple[s.Expr, s.Expr]:
    return (
        trunc(f * s.diff(g, t), w, 6),
        trunc(f * s.diff(g, w), w, 5),
    )


def lambda3(dt: s.Expr, ds: s.Expr, t: s.Symbol, w: s.Symbol) -> s.Expr:
    return s.expand(dt.coeff(w, 3) - s.diff(ds.coeff(w, 2), t) / 3)


def main() -> None:
    t, w = s.symbols("t w")
    N = 12
    H, K = w**2, w*t
    for _ in range(8):
        A = (1 + K)**3 + 2 * (1 + K) * H**2 + H**4
        H = trunc(w**2 / A, w, N)
        K = trunc(w * t / A, w, N)
    A = trunc((1 + K)**3 + 2 * (1 + K) * H**2 + H**4, w, N)
    assert trunc(H * A - w**2, w, 8) == 0
    assert trunc(K * A - t * w, w, 8) == 0

    # The displayed s^4 lift is obtained after truncating the normalized
    # surface coordinates at order eight; carrying higher unstable terms from
    # the fixed-point iteration contaminates the s^3 coefficient.
    x = trunc((1 + K) / H, w, 8)
    y = trunc(w / H**2, w, 8)
    R0 = s.Rational(3, 5) * x * y - s.Rational(8, 5) * y * H
    alpha_t = trunc(x * s.diff(y, t) - s.diff(R0, t), w, 6)
    alpha_s = trunc(x * s.diff(y, w) - s.diff(R0, w), w, 5)
    assert [alpha_t.coeff(w, i) for i in range(4)] == [
        s.Rational(8, 5), -s.Rational(16, 5) * t,
        s.Rational(96, 5) * t**2, -s.Rational(704, 5) * t**3,
    ]
    assert [alpha_s.coeff(w, i) for i in range(3)] == [
        -s.Rational(8, 5) * t**2, s.Rational(64, 5) * t**3,
        s.Rational(24, 5) - s.Rational(528, 5) * t**4,
    ]
    assert lambda3(alpha_t, alpha_s, t, w) == 0

    Pc = trunc(t + H, w, 8)
    Qc = trunc(s.Rational(1, 4) * H**2 + w * H**2 * (28 + 27 * H**2), w, 8)
    Pstar = trunc(x * K**2, w, 8)
    Qstar = H
    values = {}
    for name, P, Q in (("Pc", Pc, Qc), ("Pstar", Pstar, Qstar)):
        dt, ds = form(P, Q, t, w)
        values[name] = str(lambda3(
            trunc(dt - alpha_t, w, 6), trunc(ds - alpha_s, w, 5), t, w
        ))
    assert values == {"Pc": "0", "Pstar": "10*t**2"}

    # On the collision quotient C[[t,w]]/(t*w^3), the displayed control
    # class 10*t^2*[w^3 dt] is killed; Lambda_3 is not intrinsic there.
    assert s.rem(10 * t**2 * w**3, t * w**3, w) == 0
    print(json.dumps({
        "schema": "jc2.y2.hk-lambda3-repair.v1",
        "status": "PASS_EXACT_HK_LAMBDA3_REPAIR",
        "functional": "Lambda_3=a_3-(1/3)*partial_t(b_2)",
        "identity": "Lambda_3(P dQ)=-(1/3)*[s^2](dP wedge dQ)",
        "alpha_lambda3": "0",
        "control_classes": values,
        "collision_class": "10*t^2*[s^3 dt]=0 modulo (t*s^3)",
        "first_invalidated_input": "intrinsic descent of Lambda_3 to the collision quotient",
        "python": platform.python_version(),
        "sympy": s.__version__,
        "scope": "exact formal s^4-lift replay; no intrinsic collision functional, global conductor, or JC2 conclusion",
    }, indent=2))


if __name__ == "__main__":
    main()
