#!/usr/bin/env python3
"""Replay the corrected HK quotient form expansions from the exact surface."""
from __future__ import annotations

import json
import platform

import sympy as s


def truncate(expr: s.Expr, variable: s.Symbol, order: int) -> s.Expr:
    return s.series(expr, variable, 0, order).removeO().expand()


def form(f: s.Expr, g: s.Expr, t: s.Symbol, w: s.Symbol,
         order_dt: int = 5, order_ds: int = 4) -> tuple[s.Expr, s.Expr]:
    return (
        truncate(f*s.diff(g, t), w, order_dt),
        truncate(f*s.diff(g, w), w, order_ds),
    )


def lambda_rows(dt: s.Expr, ds: s.Expr, t: s.Symbol, w: s.Symbol) -> tuple[s.Expr, s.Expr]:
    # The quotient convention kills ds and s*ds by exact differentials.
    lam1 = s.expand(dt.coeff(w, 1) - s.diff(ds.coeff(w, 0), t))
    lam2 = s.expand(dt.coeff(w, 2) - s.diff(ds.coeff(w, 1), t)/2)
    return lam1, lam2


def main() -> None:
    t, w = s.symbols("t w")
    N = 10
    H, K = w**2, w*t
    for _ in range(8):
        A = (1 + K)**3 + 2*(1 + K)*H**2 + H**4
        H = truncate(w**2/A, w, N)
        K = truncate(w*t/A, w, N)
    A = truncate((1 + K)**3 + 2*(1 + K)*H**2 + H**4, w, N)
    assert truncate(H*A - w**2, w, 8) == 0
    assert truncate(K*A - t*w, w, 8) == 0

    x = truncate((1 + K)/H, w, 8)
    y = truncate(w/H**2, w, 8)
    R0 = s.Rational(3, 5)*x*y - s.Rational(8, 5)*y*H
    alpha_t = truncate(x*s.diff(y, t) - s.diff(R0, t), w, 5)
    alpha_s = truncate(x*s.diff(y, w) - s.diff(R0, w), w, 4)
    assert alpha_t.coeff(w, 0) == s.Rational(8, 5)
    assert alpha_t.coeff(w, 1) == -s.Rational(16, 5)*t
    assert alpha_t.coeff(w, 2) == s.Rational(96, 5)*t**2
    assert alpha_s.coeff(w, 0) == -s.Rational(8, 5)*t**2
    assert alpha_s.coeff(w, 1) == s.Rational(64, 5)*t**3
    assert lambda_rows(alpha_t, alpha_s, t, w) == (0, 0)

    Pc = truncate(t + H, w, 8)
    Qc = truncate(s.Rational(1, 4)*H**2 + w*H**2*(28 + 27*H**2), w, 8)
    Pstar = truncate(x*K**2, w, 8)
    Qstar = H
    results = {}
    for name, P, Q in (("Pc", Pc, Qc), ("Pstar", Pstar, Qstar)):
        dt, ds = form(P, Q, t, w)
        dt = truncate(dt - alpha_t, w, 5)
        ds = truncate(ds - alpha_s, w, 4)
        lam1, lam2 = lambda_rows(dt, ds, t, w)
        results[name] = {
            "dt": str(dt),
            "ds": str(ds),
            "lambda1": str(lam1),
            "lambda2": str(lam2),
        }
    assert results["Pc"]["lambda1"] == "0"
    assert results["Pc"]["lambda2"] == "0"
    assert results["Pstar"]["lambda1"] == "0"
    assert results["Pstar"]["lambda2"] == "-2*t"

    print(json.dumps({
        "schema": "jc2.y2.hk-surface-repair.v1",
        "status": "PASS_EXACT_HK_SURFACE_REPAIR",
        "alpha": {
            "dt": "8/5-(16/5)t*s+(96/5)t^2*s^2+O(s^3)",
            "ds": "-(8/5)t^2+(64/5)t^3*s+O(s^2)",
            "lambda1": "0",
            "lambda2": "0",
        },
        "corrected_classes": {
            "Pc_dQc_minus_alpha": "0*[s^2 dt]",
            "Pstar_dQstar_minus_alpha": "-2*t*[s^2 dt]",
        },
        "details": results,
        "first_invalidated_input": "the prior quotient classes computed from the refuted source-chart inverse",
        "python": platform.python_version(),
        "sympy": s.__version__,
        "scope": "exact formal surface replay through the displayed quotient order; no global conductor or JC2 conclusion",
    }, indent=2))


if __name__ == "__main__":
    main()
