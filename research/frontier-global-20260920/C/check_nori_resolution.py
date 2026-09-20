#!/usr/bin/env python3
"""Bounded exact checks for 01-nori-nodal-exclusion.md, not a proof of Nori.

The implicit-curve oracle uses polynomial blowups and multiplicities, separately
from the integer Euclidean identities used in the author proof.
"""

from math import gcd

import sympy as sp


t, u, v = sp.symbols("t u v")


def multiplicities(a, b):
    if a <= 0 or b <= 0 or gcd(a, b) != 1:
        raise ValueError("the one-pair calculation requires positive coprime orders")
    result = []
    while a != b:
        result.append(min(a, b))
        if a < b:
            b -= a
        else:
            a -= b
    assert a == b == 1
    return result + [1]


def infinity_polynomial(p, q):
    implicit = sp.Poly(sp.resultant(p - u, q - v, t), u, v)
    degree = implicit.total_degree()
    # Homogenize, then work in target chart [u:1:v].
    chart = sum(c * u**i * v**(degree - i - j)
                for (i, j), c in implicit.terms())
    return sp.Poly(chart, u, v), degree


def implicit_resolution(p, q):
    r, s = sp.degree(p, t), sp.degree(q, t)
    assert 1 < r < s and gcd(r, s) == 1
    f, degree = infinity_polynomial(p, q)
    assert degree == s
    a, b = s - r, s
    found = []
    while True:
        m = min(i + j for (i, j), _ in f.terms())
        assert m == min(a, b)
        found.append(m)
        if a == b:
            assert a == b == m == 1
            tangent_slope = -f.coeff_monomial(u) / f.coeff_monomial(v)
            assert tangent_slope != 0
            transformed = f.as_expr().subs(v, u * (v + tangent_slope))
            f = sp.Poly(sp.cancel(transformed / u), u, v)
            assert f.eval({u: 0, v: 0}) == 0
            assert f.diff(v).eval({u: 0, v: 0}) != 0
            break
        if a < b:
            transformed = f.as_expr().subs(v, u * v)
            f = sp.Poly(sp.cancel(transformed / u**m), u, v)
            b -= a
        else:
            transformed = f.as_expr().subs(u, v * u)
            f = sp.Poly(sp.cancel(transformed / v**m), u, v)
            a -= b
    return found


def semigroup_delta(a, b):
    # Independent delta oracle: gaps of the numerical semigroup <a,b>.
    bound = a * b
    represented = {i * a + j * b
                   for i in range(b + 1) for j in range(a + 1)
                   if i * a + j * b <= bound}
    return sum(n not in represented for n in range(bound + 1))


def main():
    rows = 0
    for s in range(3, 36):
        for r in range(2, s):
            if gcd(r, s) != 1:
                continue
            ms = multiplicities(s - r, s)
            delta_inf = semigroup_delta(s - r, s)
            delta_aff = (s - 1) * (s - 2) // 2 - delta_inf
            selfint = s * s - sum(m * m for m in ms)
            assert sum(ms) == 2 * s - r - 1
            assert selfint == r * s
            assert 2 * delta_aff == (r - 1) * (s - 1)
            assert selfint - 2 * delta_aff == r + s - 1
            assert sum(m * (m - 1) for m in ms) == 2 * delta_inf
            rows += 1

    examples = [
        (t**2 - 1, t**3 - t),
        (t**3 - 3*t, t**4 + t**2 + 2*t),
        (t**3 - 3*t, t**5 + t**3 + 2*t**2 + t),
        (t**2, t**3),  # Same infinity orders, non-nodal affine control.
    ]
    for p, q in examples:
        r, s = int(sp.degree(p, t)), int(sp.degree(q, t))
        actual = implicit_resolution(p, q)
        assert actual == multiplicities(s - r, s)
        print(f"implicit polynomial blowups ({r},{s}): {actual}")

    # Exact positive and negative affine controls, using their local equations.
    node = v**2 - u**2 * (u + 1)
    assert sp.solve([sp.diff(node, u), sp.diff(node, v), node], (u, v)) == [(0, 0)]
    assert sp.det(sp.hessian(node, (u, v))).subs({u: 0, v: 0}) != 0
    cusp = v**2 - u**3
    assert sp.det(sp.hessian(cusp, (u, v))).subs({u: 0, v: 0}) == 0
    assert sum(multiplicities(2, 3)) == 4 == 2 + 3 - 1
    assert 2 * 3 - sum(m*m for m in multiplicities(2, 3)) == 0

    # Deliberate wrong infinity formula and omitted last blowup are detected.
    assert 3**2 - sum(m*m for m in multiplicities(1, 3)[:-1]) != 2 * 3
    assert 3**2 - sum(multiplicities(1, 3)) - 4 != 2 * 3
    try:
        multiplicities(2, 4)
    except ValueError:
        pass
    else:
        raise AssertionError("non-coprime mutation was accepted")
    print(f"PASS: {rows} coprime degree pairs; 4 implicit-curve oracles;")
    print("nodal/cusp controls and three boundary/scope mutations.")
    print(f"SymPy {sp.__version__}; universal proof and Nori import remain in the note.")


if __name__ == "__main__":
    main()
