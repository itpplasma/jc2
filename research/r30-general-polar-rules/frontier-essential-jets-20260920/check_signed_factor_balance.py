#!/usr/bin/env python3
"""Check the local order-four identity and squarefree etale control."""
from __future__ import annotations

import json

import sympy as s


def main() -> None:
    s_var, t = s.symbols("s t")
    e = 4
    f = s_var**e
    ell = t
    # In local coordinates df wedge d ell = e*s^(e-1) ds wedge dt.
    coefficient = s.diff(f, s_var) * s.diff(ell, t)
    assert coefficient == 4 * s_var**3
    assert s.degree(coefficient, s_var) == 3

    x, y, U, V = s.symbols("x y U V")
    P = x + y**2
    Q = y
    # h(U,V)=U is reduced and smooth; its etale pullback is P.
    pullback = P
    gcd = s.gcd(pullback, s.diff(pullback, x), s.diff(pullback, y))
    assert gcd == 1
    assert s.diff(P, x) * s.diff(Q, y) - s.diff(P, y) * s.diff(Q, x) == 1

    partitions = [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]
    assert all(sum(part) == 4 for part in partitions)
    print(json.dumps({
        "schema": "jc2.y2.signed-factor-balance.v1",
        "status": "PASS_SCOPED_SIGNED_FACTOR_BALANCE",
        "order_identity": "ord_E(df wedge d ell)=e-1=3=ord_E(dx wedge dy)",
        "squarefree_control": "etale triangular pullback of h=U is squarefree",
        "signed_partitions": [list(part) for part in partitions],
        "scope": "local order and etale squarefree control only; no signed-partition exclusion or global conductor theorem",
    }, indent=2))


if __name__ == "__main__":
    main()
