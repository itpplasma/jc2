#!/usr/bin/env python3
"""Exact replay for the Y2 conductor/primitive source-algebra control."""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
NOTE = HERE / "11-conductor-primitive-replay.md"
RECEIPT = HERE / "conductor-primitive-replay-receipt.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reduce_y2(expr: sp.Expr, y: sp.Symbol, R: sp.Expr) -> sp.Expr:
    return sp.rem(sp.Poly(sp.expand(expr), y), sp.Poly(y**2 - R, y)).as_expr().expand()


def bracket(f: sp.Expr, g: sp.Expr, x: sp.Symbol, H: sp.Symbol) -> sp.Expr:
    return sp.diff(f, x) * sp.diff(g, H) - sp.diff(f, H) * sp.diff(g, x)


def decompose_jacobian(
    a: sp.Expr,
    b: sp.Expr,
    c: sp.Expr,
    d: sp.Expr,
    x: sp.Symbol,
    y: sp.Symbol,
    H: sp.Symbol,
) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    R = x**3 + 2 * x + H
    Rx = sp.diff(R, x)
    Hx = -Rx
    Hy = 2 * y
    P_x = sp.diff(a, x) + sp.diff(a, H) * Hx + y * (sp.diff(b, x) + sp.diff(b, H) * Hx)
    P_y = sp.diff(a, H) * Hy + b + y * sp.diff(b, H) * Hy
    Q_x = sp.diff(c, x) + sp.diff(c, H) * Hx + y * (sp.diff(d, x) + sp.diff(d, H) * Hx)
    Q_y = sp.diff(c, H) * Hy + d + y * sp.diff(d, H) * Hy
    J = reduce_y2(P_x * Q_y - P_y * Q_x, y, R)

    def T(f: sp.Expr, g: sp.Expr) -> sp.Expr:
        return g * (sp.diff(f, x) - Rx * sp.diff(f, H)) + 2 * R * bracket(f, g, x, H)

    E = T(a, d) - T(c, b)
    O = (
        2 * bracket(a, c, x, H)
        + d * sp.diff(b, x)
        - b * sp.diff(d, x)
        + Rx * (b * sp.diff(d, H) - d * sp.diff(b, H))
        + 2 * R * bracket(b, d, x, H)
    )
    return sp.expand(J - (E + y * O)), sp.expand(E), sp.expand(O)


def reduce_at_a4(expr: sp.Expr, a: sp.Symbol) -> sp.Expr:
    return sp.rem(sp.Poly(sp.expand(expr), a), sp.Poly(a**4 + 1, a)).as_expr().expand()


def main() -> None:
    x, y, H, z, a = sp.symbols("x y H z a")
    source_H = y**2 - x**3 - 2 * x
    K = x * source_H - 1
    L = x * K**2
    U = y * K**3
    V = y * source_H * K
    W = y * source_H**2
    A = (1 + K) ** 3 + 2 * (1 + K) * source_H**2 + source_H**4

    relations = [
        W**2 - source_H * A,
        W * V - K * A,
        source_H * L - K**2 * (1 + K),
        V**2 - ((1 + K) ** 2 * L + source_H**3 * K**2 + 2 * (1 + K) * source_H * K**2),
        V * L - (1 + K) * U,
        U**2 - (source_H * K**6 + L**3 + 2 * L * K**4),
    ]
    assert all(sp.expand(relation) == 0 for relation in relations)

    tuples = [
        (1 + x * H, H + x, x**2 + H, x * H + 2),
        (x + H**2, x + 1, H**2 + x, H + x**2),
        (x**2 + H, x + 1, x + H, H**2 + 2),
    ]
    for values in tuples:
        error, _, _ = decompose_jacobian(*values, x, y, H)
        assert error == 0

    xz = z**-2
    yz = z**-3 + z
    Hz = sp.expand(yz**2 - xz**3 - 2 * xz)
    Kz = sp.expand(xz * Hz - 1)
    Wz = sp.expand(yz * Hz**2)
    assert Hz == z**2
    assert Kz == 0
    assert Wz == z + z**5

    R0 = sp.Rational(3, 5) * xz * yz - sp.Rational(8, 5) * yz * Hz
    alpha = sp.expand(xz * sp.diff(yz, z) - sp.diff(R0, z))
    assert sp.expand(R0 - (sp.Rational(3, 5) * z**-5 - z**-1 - sp.Rational(8, 5) * z**3)) == 0
    assert alpha == sp.Rational(24, 5) * z**2

    P = source_H + V
    Q = sp.Rational(1, 4) * source_H**2 + W * source_H**2 * (28 + 27 * source_H**2)
    J = sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))
    _, remainder = sp.div(sp.Poly(J, x, y), sp.Poly(source_H**2, x, y))
    assert remainder == 0
    assert J != 1
    assert sp.expand(P.subs({x: xz, y: yz})) == z**2
    qz = sp.expand(Q.subs({x: xz, y: yz}))
    expected_qz = sp.Rational(1, 4) * z**4 + z**5 * (1 + z**4) * (28 + 27 * z**4)
    assert sp.expand(qz - expected_qz) == 0

    integral = sp.integrate(z**2 * sp.diff(qz, z), (z, -a, a))
    tangent = (
        sp.diff(z**2, z).subs(z, a) * sp.diff(qz, z).subs(z, -a)
        - sp.diff(qz, z).subs(z, a) * sp.diff(z**2, z).subs(z, -a)
    )
    assert reduce_at_a4(integral - sp.Rational(16, 5) * a**3, a) == 0
    assert reduce_at_a4(tangent - 16 * a, a) == 0

    q, p = sp.symbols("q p")
    fiber = sp.expand(q**2 * x**3 - 2 * q * x**2 + x - p)
    assert sp.Poly(fiber, x).degree() == 3
    assert sp.Poly(fiber.subs(q, 0), x).degree() == 1

    receipt = {
        "schema": "jc2.y2.conductor-primitive-replay.v1",
        "status": "PASS_EXACT_CONDUCTOR_PRIMITIVE_NONKELLER_CONTROL",
        "source_generators": ["H", "K", "L", "U", "V", "W"],
        "decomposition_tuples": len(tuples),
        "central_curve": {"x": "z^-2", "y": "z^-3+z", "H": "z^2", "K": "0", "W": "z+z^5"},
        "primitive": {"R0": "3/5*z^-5-z^-1-8/5*z^3", "alpha": "24/5*z^2 dz"},
        "conductor_identities": [
            "integral_{-a}^a p q' dz = 16/5*a^3 mod (a^4+1)",
            "p'(a)q'(-a)-q'(a)p'(-a) = 16*a mod (a^4+1)",
        ],
        "nonkeller_control": {
            "jacobian_divisible_by": "H^2",
            "jacobian_is_one": False,
            "boundary_restrictions": ["P|E=V", "Q|E=0"],
        },
        "first_unsupported_bridge": "J(P,Q)=1 in the source algebra -> both restrictions P|E and Q|E are constant",
        "note_sha256": sha256(NOTE),
        "checker_sha256": sha256(Path(__file__).resolve()),
        "python": platform.python_version(),
        "sympy": sp.__version__,
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
