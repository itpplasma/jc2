#!/usr/bin/env python3
"""Exact bounded audit of the q=3 packet/front-end chart adapter."""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[1]
FRONT_END = RESEARCH / "general-pq-carry-20260911" / "unrestricted-minimal-source-front-end.md"
PACKET13 = RESEARCH / "r24-common-prefix" / "13-q3-smallest-source-polar-budget.md"
SOURCE_CONTROL = RESEARCH / "r30-general-polar-rules" / "107-q3-source-h13-bridge" / "q3-source-h13-bridge-control.md"

EXPECTED_HASHES = {
    FRONT_END: "900daedb078161b766e7014f38c28cc8196322b81c947abf4a6e624c20d21637",
    PACKET13: "1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4",
    SOURCE_CONTROL: "f047d66d164b5d84e2b8341379a7a478e15f1d049ca37aba36e5298356dcb0d0",
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def support(poly: sp.Expr, x: sp.Symbol, y: sp.Symbol) -> set[tuple[int, int]]:
    return {
        (int(i), int(j))
        for (i, j), coefficient in sp.Poly(sp.expand(poly), x, y).terms()
        if sp.expand(coefficient) != 0
    }


def coefficient(poly: sp.Expr, x: sp.Symbol, y: sp.Symbol, i: int, j: int) -> sp.Expr:
    return sp.expand(sp.Poly(sp.expand(poly), x, y).coeff_monomial(x**i * y**j))


def in_box(poly: sp.Expr, x: sp.Symbol, y: sp.Symbol, xmax: int, ymax: int) -> bool:
    return all(0 <= i <= xmax and 0 <= j <= ymax for i, j in support(poly, x, y))


def in_front_strip(poly: sp.Expr, x: sp.Symbol, y: sp.Symbol, bound: int = 2) -> bool:
    return all(j - i <= bound for i, j in support(poly, x, y))


def build_packet_family():
    x, y = sp.symbols("x y")
    X, Y = sp.symbols("X Y")
    a5, a4, a3, a2, a1, a0 = sp.symbols("a5 a4 a3 a2 a1 a0")
    b0, b1, b2 = sp.symbols("b0 b1 b2")
    c0, c1, c2 = sp.symbols("c0 c1 c2")
    d0 = sp.symbols("d0")
    A0 = y**6 + a5*y**5 + a4*y**4 + a3*y**3 + a2*y**2 + a1*y + a0
    B0 = b0 + b1*y + b2*y**2
    C0 = c0 + c1*y + c2*y**2 - 2*a4*y**3 - 2*a5*y**4 - 2*y**5
    D0 = d0 - b2*y
    E0 = y**4 + a5*y**3 + a4*y**2 - (c2 + a3)*y - (c1 + a2)
    P = sp.expand(x**4*A0 + x**3*B0 + x**2*C0 + x*D0 + E0)
    return x, y, X, Y, P


def main() -> None:
    for path, expected in EXPECTED_HASHES.items():
        actual = digest(path)
        if actual != expected:
            raise AssertionError(f"frozen input hash mismatch for {path}: {actual}")

    x, y, X, Y, P = build_packet_family()
    assert in_box(P, x, y, 4, 6)
    assert coefficient(P, x, y, 4, 6) == 1

    packet_face = {(0, 4), (2, 5), (4, 6)}
    face_coefficients = {
        "0,4": coefficient(P, x, y, 0, 4),
        "2,5": coefficient(P, x, y, 2, 5),
        "4,6": coefficient(P, x, y, 4, 6),
    }
    assert face_coefficients == {"0,4": 1, "2,5": -2, "4,6": 1}
    face_strip_values = {f"{i},{j}": j-i for i, j in sorted(packet_face)}
    assert face_strip_values == {"0,4": 4, "2,5": 3, "4,6": 2}
    assert sorted([list(mon) for mon in packet_face if mon[1]-mon[0] > 2]) == [[0, 4], [2, 5]]

    da, db = sp.symbols("da db", nonzero=True)
    P_diag = sp.expand(P.subs({x: da*X, y: db*Y}, simultaneous=True))
    assert in_box(P_diag, X, Y, 4, 6)
    assert coefficient(P_diag, X, Y, 4, 6) == da**4*db**6
    assert coefficient(P_diag, X, Y, 0, 4) == db**4
    assert coefficient(P_diag, X, Y, 2, 5) == -2*da**2*db**5
    assert not in_front_strip(P_diag, X, Y)

    c, d = sp.symbols("c d")
    P_y_translation = sp.expand(P.subs({x: da*X, y: db*Y+d}, simultaneous=True))
    assert in_box(P_y_translation, X, Y, 4, 6)
    assert coefficient(P_y_translation, X, Y, 0, 4) == db**4
    assert coefficient(P_y_translation, X, Y, 2, 5) == -2*da**2*db**5
    assert coefficient(P_y_translation, X, Y, 4, 6) == da**4*db**6
    assert not in_front_strip(P_y_translation, X, Y)

    P_x_translation = sp.expand(P.subs({x: da*X+c, y: db*Y+d}, simultaneous=True))
    x3_y6 = coefficient(P_x_translation, X, Y, 3, 6)
    assert sp.expand(x3_y6 - 4*da**3*c*db**6) == 0
    assert x3_y6 != 0  # on the legal branch c != 0

    x_shear_degrees = {}
    for k in (1, 2, 3):
        transformed = sp.expand(P.subs({x: da*X + Y**k, y: db*Y+d}, simultaneous=True))
        degree_y = int(sp.Poly(transformed, Y).degree())
        assert degree_y == 6 + 4*k > 6
        x_shear_degrees[str(k)] = degree_y

    y_shear_degrees = {}
    for k in (1, 2, 3):
        transformed = sp.expand(P.subs({x: da*X+c, y: db*Y + X**k}, simultaneous=True))
        degree_x = int(sp.Poly(transformed, X).degree())
        assert degree_x == 4 + 6*k > 4
        y_shear_degrees[str(k)] = degree_x

    A, B, C, D = sp.symbols("A B C D")
    linear_top = sp.expand((A*X+B*Y)**4 * (C*X+D*Y)**6)
    assert linear_top.coeff(X, 10) == A**4*C**6
    assert linear_top.coeff(Y, 10) == B**4*D**6
    assert sp.expand((A*D-B*C).subs({A: 0, D: 0})) == -B*C
    assert sp.expand((A*D-B*C).subs({B: 0, C: 0})) == A*D

    # Target triangular shear preserves J but leaves P and its strip data.
    px, py, qx, qy, beta, phi_prime = sp.symbols("p_x p_y q_x q_y beta phi_prime")
    shear_jacobian = sp.expand(px*(qy + beta*phi_prime*py) - py*(qx + beta*phi_prime*px))
    assert shear_jacobian == px*qy - py*qx
    assert not in_front_strip(P, x, y)

    result = {
        "schema": "jc2.y7.q3-chart-adapter.v1",
        "status": "PASS_SCOPED_ELEMENTARY_CHART_NO_GO_WITH_REMAINING_ROUTE_OPEN",
        "frozen_inputs": {str(path.relative_to(RESEARCH.parent)): digest(path) for path in EXPECTED_HASHES},
        "packet": {
            "H1_box": [4, 6],
            "packet_weight": "i-2*j",
            "packet_selected_face": [list(mon) for mon in sorted(packet_face)],
            "packet_face_coefficients": {key: str(value) for key, value in face_coefficients.items()},
            "strict_front_strip_violations": [[0, 4], [2, 5]],
            "front_strip": "j-i<=2",
        },
        "controls": {
            "diagonal": {"H1_box_preserved": True, "corner_coefficient": "da^4*db^6", "front_strip_reached": False},
            "y_translation": {"H1_box_preserved": True, "selected_coefficients_remain_nonzero": True, "front_strip_reached": False},
            "x_translation": {"coefficient_X3Y6": "4*da^3*c*db^6", "front_strip_reached_for_c_nonzero": False, "c_zero_reduces_to_diagonal": True},
            "nonconstant_x_triangular_shears": {"tested_degrees": x_shear_degrees, "universal_degree_formula": "deg_Y=6+4*deg(f)>6", "H1_preserved": False},
            "nonconstant_y_triangular_shears": {"tested_degrees": y_shear_degrees, "universal_degree_formula": "deg_X=4+6*deg(g)>4", "H1_preserved": False},
            "general_linear_mixing": {"pure_X10_coefficient": "A^4*C^6", "pure_Y10_coefficient": "B^4*D^6", "legal_H1_cases": ["diagonal", "anti-diagonal-before-fixed-box-check"], "anti_diagonal_preserves_fixed_H1_box": False},
            "target_triangular_shear": {"jacobian_preserved": True, "P_unchanged": True, "packet_strip_violations_removed": False},
        },
        "first_unsupported_bridge": "A general source-coordinate theorem or non-elementary polynomial-chart operation identifying packet-13's native selected face with the matched front-end strip while preserving H1/H2 and marked source data remains open.",
        "remaining_legal_routes": [
            "direct source-faithful identification of the two literal charts",
            "arbitrary composed polynomial automorphisms beyond one elementary triangular step",
            "derive H3 directly in packet-13 coordinates without importing the front-end strip",
            "a toric/formal adapter with proved descent to the original H1/H2 rectangle",
        ],
        "nonclaims": [
            "does not prove a universal packet-13/front-end adapter",
            "does not derive H3 or the 24-unit budget",
            "does not classify arbitrary composed polynomial automorphisms",
            "does not prove JC2 or construct a Keller counterexample",
        ],
        "environment": {"python": platform.python_version(), "sympy": sp.__version__},
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
