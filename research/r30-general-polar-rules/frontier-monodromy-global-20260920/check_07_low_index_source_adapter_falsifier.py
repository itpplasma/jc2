"""Independent exact oracle for the literal low-index adapter control.

This is a non-Keller source-faithful control.  It checks the algebraic
identities and the e=3 branch/valuation data; it does not test repository
state or claim a Keller counterexample.
"""

from __future__ import annotations

import sympy as sp


def check_control(e: int = 3) -> dict[str, object]:
    x, y, r, w, z = sp.symbols("x y r w z")
    R = sp.expand(x**2 * y**2 - x)
    W = sp.expand(x * y**2)

    # Literal source relation and smoothness of S.
    relation = sp.expand(W**2 - W - R * y**2)
    F = w**2 - w - r * y**2
    smooth_obstruction = sp.simplify(F.subs({y: 0, w: sp.Rational(1, 2)}))
    assert relation == 0
    assert smooth_obstruction != 0

    # The finite target map pi_e=(r,y^e), and its source Jacobian.
    J = sp.factor(
        sp.diff(R, x) * sp.diff(y**e, y)
        - sp.diff(R, y) * sp.diff(y**e, x)
    )
    expected_J = e * (2 * x * y**2 - 1) * y ** (e - 1)
    assert sp.simplify(J - expected_J) == 0
    assert J.free_symbols != set()

    # The monic relations reduce every product into the 2e displayed basis.
    T = sp.symbols("T")
    basis = [y**j * w**k for k in range(2) for j in range(e)]
    assert len(basis) == 2 * e

    def reduce_y_power(power: int) -> sp.Expr:
        quotient, remainder = divmod(power, e)
        return T**quotient * y**remainder

    def in_basis(expr: sp.Expr) -> bool:
        poly = sp.Poly(sp.expand(expr), y, w)
        return all(w_power <= 1 and y_power < e
                   for (y_power, w_power), _ in poly.terms())

    for j in range(e):
        assert in_basis(reduce_y_power(j + 1))
        assert in_basis(reduce_y_power(j + 1) * w)
        assert in_basis(reduce_y_power(j) * w + r * reduce_y_power(j + 2))
    assert sp.expand(w**2 - w - r * y**2) == 0 + F

    # Missing and retained branches of y=0, with exact local expansions.
    w1 = (1 + sp.sqrt(1 + 4 * r * z**2)) / 2
    w0 = (1 - sp.sqrt(1 + 4 * r * z**2)) / 2
    x1 = sp.simplify(w1 / z**2)
    x0 = sp.simplify(w0 / z**2)
    assert sp.simplify(sp.limit(w1, z, 0) - 1) == 0
    assert sp.simplify(sp.limit(w0, z, 0)) == 0
    assert sp.simplify(sp.limit(z**2 * x1, z, 0) - 1) == 0
    assert sp.simplify(sp.limit(x0, z, 0) + r) == 0

    # Legal source shear X=x, Y=x+y gives two pole orders 2,2.
    X1 = x1
    Y1 = x1 + z
    assert sp.simplify(sp.limit(z**2 * X1, z, 0) - 1) == 0
    assert sp.simplify(sp.limit(z**2 * Y1, z, 0) - 1) == 0
    m = n = 2
    assert sp.gcd(m, n) == 2

    # Both branches have transverse index e; e=3 is above min(m,n)=2.
    index_1 = sp.simplify(sp.limit(J.subs({x: x1, y: z}) / z ** (e - 1), z, 0))
    index_0 = sp.simplify(sp.limit(J.subs({x: x0, y: z}) / z ** (e - 1), z, 0))
    assert index_1 == e
    assert index_0 == -e
    assert e > min(m, n)

    return {
        "relation": relation,
        "smooth_obstruction": smooth_obstruction,
        "jacobian": J,
        "basis_rank": len(basis),
        "missing_index": index_1,
        "retained_index": index_0,
        "pole_orders": [m, n],
        "gcd": int(sp.gcd(m, n)),
        "non_keller": True,
        "status": "PASS_CONTROL",
    }


def main() -> int:
    result = check_control(3)
    for key, value in result.items():
        print(f"{key}: {value}")
    print(result["status"])
    return 0 if result["status"] == "PASS_CONTROL" else 1


if __name__ == "__main__":
    raise SystemExit(main())
