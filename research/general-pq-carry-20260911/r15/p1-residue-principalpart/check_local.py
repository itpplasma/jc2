#!/usr/bin/env python3
"""Exact calibrations for the original-source principal-part theorem.

The unbounded proof is in 01-original-source-local-cancellation.md.
Finite tests are not a universal or terminal JC2 certificate.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import platform
import sympy as sp

COUNTS: dict[str, int] = {}


def check(section: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(f"failed: {section}")
    COUNTS[section] = COUNTS.get(section, 0) + 1


def zero(section: str, expression: sp.Expr) -> None:
    check(section, sp.cancel(expression) == 0)


def main() -> None:
    s, x, y, p, q = sp.symbols("s x y p q")
    # Independent differentiation oracle versus the triangular jet formula.
    for depth in range(1, 17):
        rows = list(range(1, depth + 2))
        matrix = sp.zeros(depth + 1, depth)
        for col, j in enumerate(range(1, depth + 1)):
            actual = sp.diff(s ** (-j), s).expand()
            for row, order in enumerate(rows):
                expected = -j if order == j + 1 else 0
                zero("local_jet_entries", actual.coeff(s, -order) - expected)
                matrix[row, col] = actual.coeff(s, -order)
        check("local_cokernel", matrix.rank() == depth)
        check("local_cokernel", matrix.T.nullspace() == [sp.eye(depth + 1)[:, 0]])
        # The falsely proposed higher-order annihilator is explicitly rejected.
        for row in range(1, depth + 1):
            check("higher_selector_rejected", any(matrix[row, col] != 0 for col in range(depth)))

    # q=s^e: theta(delta H)=dH, including ramified and unramified cases.
    for e in range(1, 10):
        dq = sp.diff(s**e, s)
        for power in range(-15, 10):
            H = s**power
            delta_H = sp.diff(H, s) / dq
            zero("ramified_native_chain_rule", delta_H * dq - sp.diff(H, s))
            zero("residue_of_derivative", sp.residue(delta_H * dq, s, 0))
        for power in range(0, 10):
            # Constant source dq is regular at a finite-q place.
            zero("source_has_no_principal_part", sp.expand(dq).coeff(s, -power - 1))

    # Three individual deleted places, including two over q=1.
    q_s = s**2
    h = 1 / (s * (s**2 - 1))
    omega = sp.cancel(h * sp.diff(q_s, s))
    check("same_value_residues", sp.residue(omega, s, 1) == 1)
    check("same_value_residues", sp.residue(omega, s, -1) == -1)
    zero("same_value_aggregate_loses_data", h + h.subs(s, -s))
    for place in (1, -1):
        for j in range(1, 9):
            H = (s - place) ** (-j)
            derivative = sp.diff(H, s)
            zero("individual_selector", sp.residue(derivative, s, place))
            zero("individual_selector", sp.residue(derivative, s, -place))
            check("individual_selector", sp.limit((s-place)**(j+1)*derivative, s, place) == -j)

    # Actual polynomial P with rational, NOT polynomial, mate; generic source retained.
    P = x + x**2*y
    Qrat = x*y/P
    J = lambda a, b: sp.diff(a, x)*sp.diff(b, y)-sp.diff(a, y)*sp.diff(b, x)
    zero("rational_mate_guard", J(P, Qrat) - 1)
    check("rational_mate_guard", sp.denom(sp.cancel(Qrat)) != 1)
    xs, ys = 1/s, p*s**2-s
    zero("original_generic_curve", P.subs({x: xs, y: ys}) - p)
    zero("original_generic_curve", Qrat.subs({x: xs, y: ys}) - (s-1/p))
    for i in range(5):
        for j in range(5):
            H = x**i*y**j
            zero("original_native_rows", J(P,H).subs({x:xs,y:ys})-sp.diff(H.subs({x:xs,y:ys}),s))

    # Composed-shear automorphisms, with separate checks of all four identities.
    U, V = sp.symbols("U V")
    for n in range(1, 6):
        for k in range(1, 4):
            P0 = x+y**n
            Q0 = y+P0**k
            B = V-U**k
            A = U-B**n
            zero("automorphism_jacobian", J(P0,Q0)-1)
            zero("inverse_left_x", A.subs({U:P0,V:Q0}, simultaneous=True)-x)
            zero("inverse_left_y", B.subs({U:P0,V:Q0}, simultaneous=True)-y)
            zero("inverse_right_P", P0.subs({x:A,y:B}, simultaneous=True)-U)
            zero("inverse_right_Q", Q0.subs({x:A,y:B}, simultaneous=True)-V)

    script = Path(__file__)
    print(json.dumps({
        "status": "PASS",
        "scope": "finite exact controls; no terminal theorem or full repository gate",
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "assertions": sum(COUNTS.values()),
        "by_section": COUNTS,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
