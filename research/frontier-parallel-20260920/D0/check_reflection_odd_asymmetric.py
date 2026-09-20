"""Exact finite controls for the D0 reflection-odd asymmetric closure.

This checker verifies the q-adic resultant order and the nonconstant residual
factor for lambda=mu=sigma=1 and b=2,3,4,5. It is not a universal proof.
"""

from __future__ import annotations

import sympy as sp


def q_order(poly: sp.Expr, q: sp.Symbol) -> int:
    p = sp.Poly(sp.expand(poly), q)
    terms = [monom[0] for monom, coeff in p.terms() if coeff != 0]
    if not terms:
        raise AssertionError("zero resultant")
    return min(terms)


def main() -> None:
    q, T = sp.symbols("q T")
    records = []
    for b in (2, 3, 4, 5):
        f = 4 * T**6 + 2 * T * q**2 - b * q ** (b + 4)
        g = (4 * T + 1) * (6 * T**5 + q**2) ** 2 - 4 * q**8
        resultant = sp.factor(sp.resultant(f, g, T))
        order = q_order(resultant, q)
        residual = sp.cancel(resultant / q**order)
        assert order == 24
        assert sp.Poly(residual, q).degree() > 0
        records.append({"b": b, "q_order": order,
                        "residual_degree": sp.Poly(residual, q).degree()})
    print({"status": "PASS", "scope": "b=2,3,4,5; lambda=mu=sigma=1",
           "records": records})


if __name__ == "__main__":
    main()
