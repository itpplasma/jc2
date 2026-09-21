#!/usr/bin/env python3
"""Independent audit oracle for the R1 polar-tail discovery packet.

This file intentionally does not import enumerate.py or verify.py.  It builds
the antiderivative from polynomial coefficients, factors every resultant in
the advertised 25-row range, and checks the local coefficient identity from
the resulting reduced image equation.  It is a finite algebra oracle only.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

import sympy as sp


U, V, X, Z, t, u = sp.symbols("U V X Z t u")

PACKET = Path(__file__).resolve().parents[1]
CERT = PACKET / "certificates.json"


def antiderivative_in_z(expr: sp.Expr) -> sp.Expr:
    """Integrate a polynomial in Z without calling SymPy's integrate API."""
    out = sp.S.Zero
    for (power,), coeff in sp.Poly(sp.expand(expr), Z).terms():
        out += coeff * Z ** (power + 1) / (power + 1)
    return sp.expand(out)


def reduced_image(f: sp.Expr, H: sp.Expr) -> sp.Expr:
    """Compute the reduced implicit image by an independently factored resultant."""
    raw = sp.resultant(U - f, V - H.subs(X, U), Z)
    factors = sp.factor_list(raw, U, V)[1]
    assert len(factors) == 1, f"unexpected image factors: {factors}"
    factor, multiplicity = factors[0]
    assert multiplicity >= 1
    return sp.Poly(factor, U, V).primitive()[1].as_expr()


def u_order(expr: sp.Expr) -> int:
    terms = sp.Poly(sp.expand(expr), u).terms()
    assert terms, "zero expression has no u-order"
    return min(monomial[0] for monomial, coeff in terms if coeff != 0)


def normalizer_data(f_z: sp.Expr, e: int, eliminate: bool = True):
    """Build one integral-normalizer row and, optionally, its image equation."""
    n = e - 1
    H = antiderivative_in_z((f_z - X) ** n)
    f_t = f_z.subs(Z, t)
    P = f_t + u
    Q = sp.expand(H.subs({X: P, Z: t}))
    H_z = sp.diff(H, Z).subs({X: P, Z: t})
    J = sp.expand(sp.diff(P, u) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, u))
    assert sp.cancel(H_z - (-u) ** n) == 0
    assert sp.cancel(J - (-u) ** n) == 0

    if not eliminate:
        return H, f_t, P, Q, J

    h = reduced_image(f_z, H)
    q0 = sp.expand(H.subs({X: f_t, Z: t}))
    assert sp.cancel(h.subs({U: f_t, V: q0})) == 0
    pullback = sp.expand(h.subs({U: P, V: Q}))
    assert u_order(pullback) == e

    fp = sp.diff(f_t, t)
    assert fp != 0
    lam = sp.cancel(sp.diff(h, V).subs({U: f_t, V: q0}) / fp)
    j0 = sp.Poly(J, u).coeff_monomial(u ** n)
    grad_u = (
        sp.diff(h, U).subs({U: P, V: Q})
        + sp.diff(h, V).subs({U: P, V: Q}) * sp.diff(Q, u)
    )
    S = sp.expand(grad_u + lam * J)
    Pi = sp.Poly(S, u).coeff_monomial(u ** n)
    G0 = sp.Poly(pullback, u).coeff_monomial(u ** e)
    assert sp.cancel(e * G0 + lam * j0 - Pi) == 0
    return H, f_t, P, Q, J, h, q0, pullback, lam, j0, G0, Pi


def audit_certificate_rows() -> int:
    data = json.loads(CERT.read_text())
    assert data["base"] == "293d91bc84f6cf8a10592d9e493cdcf877dadc5e"
    assert data["range"] == {"e": [2, 6], "a": [-2, -1, 0, 1, 2]}
    assert len(data["rows"]) == 25
    expected_keys = {(e, a) for e in range(2, 7) for a in (-2, -1, 0, 1, 2)}
    seen = {(int(row["e"]), int(row["a"])) for row in data["rows"]}
    assert seen == expected_keys

    for row in data["rows"]:
        e, a = int(row["e"]), int(row["a"])
        f_z = Z**3 + a * Z**4
        result = normalizer_data(f_z, e, eliminate=True)
        H, f_t, P, Q, J, h, q0, pullback, lam, j0, G0, Pi = result
        expected_q_degree = 3 * e - 2 if a == 0 else 4 * e - 3
        assert int(sp.degree(f_t, t)) == row["branch_p_degree"]
        assert int(sp.degree(q0, t)) == expected_q_degree
        assert int(sp.Poly(h, U, V).total_degree()) == expected_q_degree
        assert row["branch_q_degree"] == expected_q_degree
        assert row["h_total_degree"] == expected_q_degree
        assert row["jacobian_sign"] == (-1) ** (e - 1)
        assert row["pullback_u_order"] == e
        assert row["pi"] == "0"
        assert sp.cancel(Pi) == 0

    return len(data["rows"])


def audit_unrelated_polynomials() -> int:
    """Check the recurrence and Pi cancellation outside z^3+a z^4."""
    examples = [
        Z,
        2 + 3 * Z,
        Z**2,
        1 + Z + Z**2,
        Z**2 + 2 * Z**4,
        2 * Z**2 + 3 * Z**3 + Z**5,
        Z**3 + 2 * Z**4 + Z**5,
    ]
    rows = 0
    for f_z in examples:
        for e in (2, 3):
            normalizer_data(f_z, e, eliminate=True)
            rows += 1
    return rows


def audit_mutations() -> int:
    """Require the advertised order/sign mutations to fail, and expose cancellation."""
    e = 4
    f_z = Z**3 + Z**4
    n = e - 1
    H_bad = antiderivative_in_z((f_z - X) ** (n - 1))
    f_t = f_z.subs(Z, t)
    P = f_t + u
    bad_j = sp.diff(H_bad, Z).subs({X: P, Z: t})
    assert u_order(bad_j) == n - 1 != n

    # Wrong sign in the compensating term is not the boundary identity.
    H, f_t, P, Q, J, h, q0, pullback, lam, j0, G0, Pi = normalizer_data(
        Z**3, 3, eliminate=True
    )
    grad_u = (
        sp.diff(h, U).subs({U: P, V: Q})
        + sp.diff(h, V).subs({U: P, V: Q}) * sp.diff(Q, u)
    )
    wrong_pi = sp.Poly(sp.expand(grad_u - lam * J), u).coeff_monomial(u**2)
    assert sp.cancel(3 * G0 + lam * j0 - wrong_pi) != 0

    # A u^e tangential perturbation changes G0 and j0 separately but keeps
    # their exact cancellation in eG0 + lambda*j0 = Pi.
    A = 1 + t**5
    Qm = Q + u**3 * A
    Jm = sp.expand(sp.diff(P, u) * sp.diff(Qm, t) - sp.diff(P, t) * sp.diff(Qm, u))
    Gm = sp.cancel(h.subs({U: P, V: Qm}) / u**3)
    Gm0 = sp.Poly(sp.expand(Gm), u).coeff_monomial(1)
    jm0 = sp.Poly(Jm, u).coeff_monomial(u**2)
    Sm = (
        sp.diff(h, U).subs({U: P, V: Qm})
        + sp.diff(h, V).subs({U: P, V: Qm}) * sp.diff(Qm, u)
        + lam * Jm
    )
    Pim = sp.Poly(sp.expand(Sm), u).coeff_monomial(u**2)
    assert sp.cancel(Gm0 - G0) != 0
    assert sp.cancel(jm0 - j0) != 0
    assert sp.cancel(Pim) == 0
    assert sp.cancel(3 * Gm0 + lam * jm0) == 0
    return 4


def audit_frame_change() -> int:
    """Check one independent normal/tangential frame transform."""
    e = 3
    H, f_t, P, Q, J, h, q0, pullback, lam, j0, G0, Pi = normalizer_data(
        Z**3, e, eliminate=True
    )
    v, s = sp.symbols("v s")
    Pn = sp.cancel(P.subs({u: v / 2, t: s - v / 2}))
    Qn = sp.cancel(Q.subs({u: v / 2, t: s - v / 2}))
    Jn = sp.cancel(sp.diff(Pn, v) * sp.diff(Qn, s) - sp.diff(Pn, s) * sp.diff(Qn, v))
    lam_s = sp.cancel(lam.subs(t, s))
    Sn = (
        sp.diff(h, U).subs({U: Pn, V: Qn}) * sp.diff(Pn, v)
        + sp.diff(h, V).subs({U: Pn, V: Qn}) * sp.diff(Qn, v)
        + lam_s * Jn
    )
    Pin = sp.Poly(sp.expand(Sn), v).coeff_monomial(v ** (e - 1))
    assert sp.cancel(Pin - Pi.subs(t, s) / 2**e) == 0
    return 1


def main() -> None:
    print("HEAD", subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip())
    print("python", subprocess.check_output(["python3", "--version"], text=True).strip())
    print("sympy", sp.__version__)
    for path in sorted(PACKET.glob("*.py")) + sorted(PACKET.glob("*.json")):
        print("sha256", hashlib.sha256(path.read_bytes()).hexdigest(), path.name)
    rows = audit_certificate_rows()
    general = audit_unrelated_polynomials()
    mutations = audit_mutations()
    frames = audit_frame_change()
    print(
        f"PASS: {rows} certificate rows with full elimination; "
        f"{general} unrelated-polynomial rows; {mutations} mutation assertions; "
        f"{frames} frame assertion"
    )


if __name__ == "__main__":
    main()
