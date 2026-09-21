#!/usr/bin/env python3
"""Emit exact certificates for the R1 integral-normalizer polar-tail lane."""

from __future__ import annotations

import json
import sympy as sp

X, Z, U, V, u, t = sp.symbols("X Z U V u t")


def valuation(poly: sp.Expr, var: sp.Symbol) -> int:
    terms = sp.Poly(sp.expand(poly), var).terms()
    return min(monomial[0] for monomial, coefficient in terms if coefficient)


def row(e: int, a: int) -> dict[str, int | str]:
    fz = Z**3 + a * Z**4
    ft = t**3 + a * t**4
    H = sp.integrate((fz - X) ** (e - 1), Z)
    p = ft + u
    q = sp.expand(H.subs({X: p, Z: t}))
    jac = sp.expand(sp.diff(p, u) * sp.diff(q, t) - sp.diff(p, t) * sp.diff(q, u))

    resultant = sp.resultant(U - fz, V - H.subs(X, U), Z)
    h = sp.Poly(resultant, U, V).sqf_part().primitive()[1].as_expr()
    pullback = sp.expand(h.subs({U: p, V: q}))
    branch_q = sp.expand(H.subs({X: ft, Z: t}))

    h_v = sp.diff(h, V).subs({U: ft, V: branch_q})
    lam = sp.cancel(h_v / sp.diff(ft, t))
    grad_normal = (
        sp.diff(h, U).subs({U: p, V: q}) * sp.diff(p, u)
        + sp.diff(h, V).subs({U: p, V: q}) * sp.diff(q, u)
    )
    pi = sp.Poly(sp.expand(grad_normal + lam * jac), u).coeff_monomial(u ** (e - 1))
    g0 = sp.Poly(pullback, u).coeff_monomial(u**e)
    j0 = sp.Poly(jac, u).coeff_monomial(u ** (e - 1))

    assert sp.cancel(jac - (-u) ** (e - 1)) == 0
    assert valuation(pullback, u) == e
    assert sp.cancel(e * g0 + lam * j0 - pi) == 0
    assert sp.cancel(pi) == 0
    return {
        "a": a,
        "e": e,
        "h_total_degree": int(sp.Poly(h, U, V).total_degree()),
        "jacobian_sign": (-1) ** (e - 1),
        "pi": "0",
        "pullback_u_order": valuation(pullback, u),
        "branch_p_degree": int(sp.degree(ft, t)),
        "branch_q_degree": int(sp.degree(branch_q, t)),
    }


def main() -> None:
    payload = {
        "base": "293d91bc84f6cf8a10592d9e493cdcf877dadc5e",
        "class": "f=z^3+a*z^4; H_Z=(f-X)^(e-1)",
        "range": {"e": [2, 6], "a": [-2, -1, 0, 1, 2]},
        "rows": [row(e, a) for e in range(2, 7) for a in (-2, -1, 0, 1, 2)],
    }
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
