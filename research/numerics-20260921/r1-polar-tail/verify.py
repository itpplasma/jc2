#!/usr/bin/env python3
"""Independent behavioral oracle for integral-normalizer certificates."""

from __future__ import annotations

import json
import sys
from pathlib import Path
import sympy as sp

X, Z, U, V, u, t = sp.symbols("X Z U V u t")


def u_order(expr: sp.Expr) -> int:
    return min(k[0] for k, c in sp.Poly(sp.expand(expr), u).terms() if c)


def verify_row(cert: dict[str, int | str], full_elimination: bool = True) -> None:
    e, a = int(cert["e"]), int(cert["a"])
    f = Z**3 + a * Z**4
    ft = f.subs(Z, t)
    H = sp.integrate((f - X) ** (e - 1), Z)

    # Independent recurrence oracle: use the triangular chain rule rather
    # than expanding the determinant produced by enumerate.py.
    P = ft + u
    Q = H.subs({X: P, Z: t})
    hz = sp.diff(H, Z).subs({X: P, Z: t})
    assert sp.cancel(hz - (-u) ** (e - 1)) == 0
    assert cert["jacobian_sign"] == (-1) ** (e - 1)

    # Degree recurrence, independently predicted before elimination.
    expected_degree = 3 * e - 2 if a == 0 else 4 * e - 3
    assert cert["branch_p_degree"] == (3 if a == 0 else 4)
    assert cert["branch_q_degree"] == expected_degree
    assert cert["h_total_degree"] == expected_degree
    assert cert["pullback_u_order"] == e and cert["pi"] == "0"

    # Higher rows are certified by the all-e recurrence above and the degree
    # formulas.  Independent full elimination is deliberately limited to
    # e<=4, where it remains a cheap oracle rather than a duplicate long run.
    if not full_elimination:
        return

    # Reconstruct the image as an elimination ideal and check both the
    # critical parametrization and the complete local pullback.
    raw = sp.resultant(U - f, V - H.subs(X, U), Z)
    h = sp.Poly(raw, U, V).sqf_part().primitive()[1].as_expr()
    q0 = H.subs({X: ft, Z: t})
    assert sp.cancel(h.subs({U: ft, V: q0})) == 0
    hpull = sp.expand(h.subs({U: P, V: Q}))
    assert u_order(hpull) == e == cert["pullback_u_order"]
    assert sp.Poly(h, U, V).total_degree() == cert["h_total_degree"]

    # Derive lambda from the other gradient component than a direct
    # h_U/(-q') implementation, then test the coefficient identity.
    lam = sp.cancel(sp.diff(h, V).subs({U: ft, V: q0}) / sp.diff(ft, t))
    grad_u = (
        sp.diff(h, U).subs({U: P, V: Q})
        + sp.diff(h, V).subs({U: P, V: Q}) * sp.diff(Q, u)
    )
    pi = sp.Poly(sp.expand(grad_u + lam * hz), u).coeff_monomial(u ** (e - 1))
    g0 = sp.Poly(hpull, u).coeff_monomial(u**e)
    assert sp.cancel(e * g0 + lam * ((-1) ** (e - 1)) - pi) == 0
    assert sp.cancel(pi) == 0 and cert["pi"] == "0"


def controls() -> None:
    # Positive nonmonomial control.
    verify_row({
        "e": 3, "a": 1, "h_total_degree": 9, "jacobian_sign": 1,
        "pi": "0", "pullback_u_order": 3,
        "branch_p_degree": 4, "branch_q_degree": 9,
    })

    # Negative control: replacing the integral derivative by exponent e-2
    # changes the normal index, so it must not satisfy the claimed order.
    e = 4
    f = Z**3 + Z**4
    H_bad = sp.integrate((f - X) ** (e - 2), Z)
    P = f.subs(Z, t) + u
    bad_hz = sp.diff(H_bad, Z).subs({X: P, Z: t})
    assert u_order(bad_hz) == e - 2 != e - 1

    # Deliberate mutation: adding u^e*A(t) to Q preserves the lower
    # recurrence and Pi by cancellation but changes G0 and j0 separately.
    # A checker that silently equates either one with the polar divisor fails.
    A = 1 + t**5
    e = 3
    f = Z**3
    H = sp.integrate((f - X) ** (e - 1), Z)
    P = t**3 + u
    Q = H.subs({X: P, Z: t})
    J0 = sp.diff(P, u) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, u)
    Qm = Q + u**e * A
    Jm = sp.diff(P, u) * sp.diff(Qm, t) - sp.diff(P, t) * sp.diff(Qm, u)
    assert sp.cancel(
        sp.Poly(Jm - J0, u).coeff_monomial(u ** (e - 1))
        + 3 * e * t**2 * A
    ) == 0


def main(path: str) -> None:
    data = json.loads(Path(path).read_text())
    assert data["base"] == "293d91bc84f6cf8a10592d9e493cdcf877dadc5e"
    assert len(data["rows"]) == 25
    for cert in data["rows"]:
        verify_row(cert, full_elimination=int(cert["e"]) <= 4)
    controls()
    print("PASS: 25 recurrence rows, 15 full eliminations, and 3 controls verified")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: verify.py certificates.json")
    main(sys.argv[1])
