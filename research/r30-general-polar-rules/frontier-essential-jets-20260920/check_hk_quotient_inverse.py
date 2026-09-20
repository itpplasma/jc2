#!/usr/bin/env python3
"""Exact audit of the displayed inverse in the concurrent HK quotient note."""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
NOTE = HERE / "13-hk-quotient-inverse-audit.md"
RECEIPT = HERE / "hk-quotient-inverse-audit-receipt.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def series_coefficients(expr: sp.Expr, var: sp.Symbol, order: int) -> dict[int, sp.Expr]:
    expansion = sp.series(expr, var, 0, order).removeO().expand()
    return {n: sp.factor(expansion.coeff(var, n)) for n in range(order)}


def main() -> None:
    z, w, s_var, t = sp.symbols("z w s t")
    x = z**-2
    y = z**-3 + z + z**6 * w
    H = sp.expand(y**2 - x**3 - 2 * x)
    K = sp.expand(x * H - 1)
    V = sp.expand(y * H * K)
    W = sp.expand(y * H**2)

    assert sp.series(V - (2 * w + 4 * w**2 * z), z, 0, 4).removeO().expand() == 0
    assert sp.series(W - (z + 4 * w * z**2 + 4 * w**2 * z**3), z, 0, 4).removeO().expand() == 0

    z_bad = s_var - t * s_var**2 + 3 * t**2 * s_var**3
    w_bad = t / 2 - t**2 * s_var / 2 + 3 * t**3 * s_var**2 / 2
    V_bad = sp.series(V.subs({z: z_bad, w: w_bad}), s_var, 0, 4).removeO().expand()
    W_bad = sp.series(W.subs({z: z_bad, w: w_bad}), s_var, 0, 4).removeO().expand()
    bad_V = series_coefficients(V_bad - t, s_var, 4)
    bad_W = series_coefficients(W_bad - s_var, s_var, 4)
    assert bad_V == {0: 0, 1: 0, 2: 0, 3: 12 * t**4}, bad_V
    assert bad_W == {0: 0, 1: 0, 2: t, 3: -2 * t**2}, bad_W

    z_good = s_var - 2 * t * s_var**2 + 9 * t**2 * s_var**3
    w_good = (
        t / 2
        - t**2 * s_var / 2
        + 2 * t**3 * s_var**2
        - 11 * t**4 * s_var**3
    )
    V_good = sp.series(V.subs({z: z_good, w: w_good}), s_var, 0, 4).removeO().expand()
    W_good = sp.series(W.subs({z: z_good, w: w_good}), s_var, 0, 4).removeO().expand()
    good_V = series_coefficients(V_good - t, s_var, 4)
    good_W = series_coefficients(W_good - s_var, s_var, 4)
    assert good_V == {0: 0, 1: 0, 2: 0, 3: 0}, good_V
    assert good_W == {0: 0, 1: 0, 2: 0, 3: 0}, good_W

    receipt = {
        "schema": "jc2.y2.hk-quotient-inverse-audit.v1",
        "status": "PASS_EXACT_HK_INVERSE_AUDIT",
        "bad_inverse_residuals": {
            "V_minus_t": {str(key): str(value) for key, value in bad_V.items()},
            "W_minus_s": {str(key): str(value) for key, value in bad_W.items()},
        },
        "corrected_inverse": {
            "z": "s-2*t*s^2+9*t^2*s^3+O(s^4)",
            "w": "t/2-(t^2/2)*s+2*t^3*s^2-11*t^4*s^3+O(s^4)",
        },
        "first_invalid_bridge": (
            "stated source-chart inverse -> transformed differential expansions "
            "and quotient classes"
        ),
        "note_sha256": sha256(NOTE),
        "checker_sha256": sha256(Path(__file__).resolve()),
        "python": platform.python_version(),
        "sympy": sp.__version__,
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
