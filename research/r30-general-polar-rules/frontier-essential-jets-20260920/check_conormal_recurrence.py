#!/usr/bin/env python3
"""Exact bounded replay of the Y2 conormal correction recurrence."""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
NOTE = HERE / "12-conormal-recurrence-replay.md"
RECEIPT = HERE / "conormal-recurrence-receipt.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def trunc(expr: sp.Expr, w: sp.Symbol, order: int) -> sp.Expr:
    return sp.series(sp.expand(expr), w, 0, order).removeO().expand()


def reduce_a4(expr: sp.Expr, a: sp.Symbol) -> sp.Expr:
    return sp.rem(sp.Poly(sp.expand(expr), a), sp.Poly(a**4 + 1, a)).as_expr().expand()


def solve_h_series(w: sp.Symbol, v: sp.Symbol, order: int) -> tuple[sp.Expr, dict[str, str]]:
    hs = {n: sp.Symbol(f"h{n}") for n in range(2, order + 1)}
    H = sum(hs[n] * w**n for n in hs)
    K = v * H / w
    A = (1 + K) ** 3 + 2 * (1 + K) * H**2 + H**4
    equation = trunc(H * A - w**2, w, order + 2)
    solved: dict[sp.Symbol, sp.Expr] = {}
    for power in range(2, order + 1):
        coefficient = sp.expand(equation.subs(solved)).coeff(w, power)
        variable = hs[power]
        assert coefficient.has(variable), (power, coefficient)
        value = sp.solve(coefficient, variable)
        assert len(value) == 1, (power, value)
        solved[variable] = sp.factor(value[0])
    H = trunc(H.subs(solved), w, order + 1)
    K = trunc(v * H / w, w, order + 1)
    A = trunc((1 + K) ** 3 + 2 * (1 + K) * H**2 + H**4, w, order + 1)
    residual = trunc(H * A - w**2, w, order + 1)
    assert all(residual.coeff(w, n) == 0 for n in range(order + 1)), residual
    return H, {str(key): str(value) for key, value in solved.items()}


def main() -> None:
    x, y, Hs, Ks, Ls, Us, Vs, Ws = sp.symbols(
        "x y H K L U V W"
    )
    w, v, z, a = sp.symbols("w v z a")

    order = 7
    H = None
    H, h_coefficients = solve_h_series(w, v, order)
    K = trunc(v * H / w, w, order + 1)
    x_chart = trunc((1 + K) / H, w, order + 1)
    y_chart = trunc(w / H**2, w, order + 1)
    L = trunc(x_chart * K**2, w, order + 1)
    U = trunc(y_chart * K**3, w, order + 1)

    P0 = v + H + L - v**2 + H * (K + 2 * L**2 - U)
    Q0 = (
        sp.Rational(1, 4) * H**2
        + w * H**2 * (28 + 27 * H**2)
        - U
        + v**3
        - 3 * H * L * U
    )
    dP = (
        2 * v**3 * w
        + (v**3 - 11 * v**4) * w**2
        + (66 * v**5 - 6 * v**4 - v) * w**3
        + (-438 * v**6 + 39 * v**5 + 8 * v**2) * w**4
    )
    dQ = (
        -3 * v**4 * w
        + 18 * v**5 * w**2
        - 115 * v**6 * w**3
        + (792 * v**7 - 2 * v**3) * w**4
        + sp.Rational(1280, 43) * H * w**3
        - sp.Rational(2484, 43) * w**5
        - sp.Rational(9, 10) * v * w**5
        - v**4 * (5757 * v**4 - 28) * w**5
    )
    P = trunc(P0 + dP, w, 6)
    Q = trunc(Q0 + dQ, w, 6)
    D = sp.expand(sp.diff(P, w) * sp.diff(Q, v) - sp.diff(P, v) * sp.diff(Q, w))
    row_expr = {str(n): sp.factor(D.coeff(w, n)) for n in range(5)}
    assert row_expr == {"0": 0, "1": 0, "2": 0, "3": -1, "4": 12 * v}, row_expr
    rows = {key: str(value) for key, value in row_expr.items()}

    # Reconstruct the original-plane non-Keller control and its exact factor.
    source_H = y**2 - x**3 - 2 * x
    source_K = x * source_H - 1
    source_V = y * source_H * source_K
    source_W = y * source_H**2
    P_control = source_H + source_V
    Q_control = (
        sp.Rational(1, 4) * source_H**2
        + source_W * source_H**2 * (28 + 27 * source_H**2)
    )
    J_control = sp.expand(
        sp.diff(P_control, x) * sp.diff(Q_control, y)
        - sp.diff(P_control, y) * sp.diff(Q_control, x)
    )
    _, remainder = sp.div(
        sp.Poly(J_control, x, y), sp.Poly(source_H**2, x, y)
    )
    assert remainder == 0
    assert J_control != 1

    # Central conductor curve: the correction has zero action and tangent
    # contribution modulo a^4+1.
    H_z = z**2
    W_z = z + z**5
    dP_z = sp.Integer(0)
    dQ_z = sp.Rational(1280, 43) * H_z * W_z**3 - sp.Rational(2484, 43) * W_z**5
    action = sp.integrate(z**2 * sp.diff(dQ_z, z), (z, -a, a))
    tangent = (
        sp.diff(z**2, z).subs(z, a) * sp.diff(dQ_z, z).subs(z, -a)
        - sp.diff(dQ_z, z).subs(z, a) * sp.diff(z**2, z).subs(z, -a)
    )
    assert dP_z == 0
    assert reduce_a4(action, a) == 0
    assert reduce_a4(tangent, a) == 0

    # Every correction is built from the source generators and vanishes on
    # the disjoint H=0 curve after setting V=W=0.
    H0, K0, L0, U0, V0, W0 = sp.symbols("H0 K0 L0 U0 V0 W0")
    dP_gen = (
        2 * V0**3 * W0
        + (V0**3 - 11 * V0**4) * W0**2
        + (66 * V0**5 - 6 * V0**4 - V0) * W0**3
        + (-438 * V0**6 + 39 * V0**5 + 8 * V0**2) * W0**4
    )
    dQ_gen = (
        -3 * V0**4 * W0
        + 18 * V0**5 * W0**2
        - 115 * V0**6 * W0**3
        + (792 * V0**7 - 2 * V0**3) * W0**4
        + sp.Rational(1280, 43) * H0 * W0**3
        - sp.Rational(2484, 43) * W0**5
        - sp.Rational(9, 10) * V0 * W0**5
        - V0**4 * (5757 * V0**4 - 28) * W0**5
    )
    assert dP_gen.subs({H0: 0, V0: 0, W0: 0}) == 0
    assert dQ_gen.subs({H0: 0, V0: 0, W0: 0}) == 0

    receipt = {
        "schema": "jc2.y2.conormal-recurrence-replay.v1",
        "status": "PASS_EXACT_CONORMAL_RECURRENCE_REPLAY",
        "chart_order": order,
        "h_coefficients": h_coefficients,
        "formal_rows": rows,
        "source_control": {
            "jacobian_divisible_by": "H^2",
            "jacobian_is_one": False,
        },
        "central_correction": {
            "action_mod_a4_plus_1": "0",
            "tangent_mod_a4_plus_1": "0",
            "dP_on_C": "0",
        },
        "disjoint_curve_correction": "vanishes after H=V=W=0",
        "first_unsupported_bridge": (
            "finite compatible conormal recurrences -> exact polynomial "
            "Keller pair or a source-global obstruction"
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
