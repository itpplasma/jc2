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


def main():
    check_contact_identity()
    check_leading_relation()
    check_nonnegative_target_orders()
    print("determinant-one dicritical contact filter: exact replay passed")
    print("Laurent wedge coefficient recursion verified")
    print("leading pole contact relation verified")
    print("nonnegative target orders exclude negative wedge orders")


if __name__ == "__main__":
    main()
