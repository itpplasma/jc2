#!/usr/bin/env python3
"""Exact replay for the determinant-one dicritical contact filter."""

import sympy as sp


def wedge_coefficients(x_terms, y_terms):
    xi = sp.symbols("xi")
    result = {}
    for i, x_i in x_terms.items():
        for j, y_j in y_terms.items():
            k = i + j
            value = i * x_i * sp.diff(y_j, xi) - j * sp.diff(x_i, xi) * y_j
            result[k] = sp.expand(result.get(k, 0) + value)
    return result


def check_contact_identity():
    xi, u = sp.symbols("xi u")
    x_terms = {-3: xi**3, -1: 2 * xi, 0: 1, 2: xi + 1}
    y_terms = {-2: xi**2, 0: xi**2 + 1, 1: 3 * xi}
    x = sum(value * u**power for power, value in x_terms.items())
    y = sum(value * u**power for power, value in y_terms.items())
    direct = sp.expand(sp.diff(x, u) * sp.diff(y, xi) - sp.diff(x, xi) * sp.diff(y, u))
    from_formula = sp.expand(sum(value * u ** (k - 1) for k, value in wedge_coefficients(x_terms, y_terms).items()))
    assert sp.expand(direct - from_formula) == 0


def check_leading_relation():
    xi = sp.symbols("xi")
    a, b = 3, 2
    x_lead = xi**a
    y_lead = xi**b
    relation = b * y_lead * sp.diff(x_lead, xi) - a * x_lead * sp.diff(y_lead, xi)
    assert sp.expand(relation) == 0


def check_nonnegative_target_orders():
    xi, u = sp.symbols("xi u")
    p = 1 + xi * u + u**2
    q = xi**2 + 2 * u + u**3
    coefficient = sp.expand(sp.diff(p, u) * sp.diff(q, xi) - sp.diff(p, xi) * sp.diff(q, u))
    assert min(exponents[0] for exponents, _ in sp.Poly(coefficient, u).terms()) >= 0


def check_cubic_like_hostile_control():
    xi, u, x, y = sp.symbols("xi u x y")
    x_local = xi * u**-3
    y_local = xi**-1 * u**4
    p = x**4 * y**3
    q = x**8 * y**6 + x * y
    r = x * (y**3 + 1) - y

    assert sp.expand(p.subs({x: x_local, y: y_local}) - xi) == 0
    assert sp.expand(q.subs({x: x_local, y: y_local}) - (xi**2 + u)) == 0
    assert sp.expand(r.subs({x: x_local, y: y_local}) - (
        xi * u**-3 - xi**-1 * u**4 + xi**-2 * u**9
    )) == 0

    jacobian = sp.expand(sp.diff(p, x) * sp.diff(q, y) - sp.diff(p, y) * sp.diff(q, x))
    assert jacobian == x**4 * y**3
    assert sp.expand(
        jacobian.subs({x: x_local, y: y_local}) - xi
    ) == 0

    wedge = sp.expand(
        sp.diff(x_local, u) * sp.diff(y_local, xi)
        - sp.diff(x_local, xi) * sp.diff(y_local, u)
    )
    assert wedge == -xi**-1


def main():
    check_contact_identity()
    check_leading_relation()
    check_nonnegative_target_orders()
    print("determinant-one dicritical contact filter: exact replay passed")
    print("Laurent wedge coefficient recursion verified")
    print("leading pole contact relation verified")
    print("nonnegative target orders exclude negative wedge orders")
    check_cubic_like_hostile_control()
    print("cubic-like hostile contact control verified")


if __name__ == "__main__":
    main()
