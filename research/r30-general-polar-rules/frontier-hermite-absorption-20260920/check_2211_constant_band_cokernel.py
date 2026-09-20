#!/usr/bin/env python3
"""Exact [2,2,1,1] order-six constant-band Hermite cokernel control.

This is a changed-partition falsifier for a g5-only Hermite obstruction. It
reconstructs the literal packet on the algebraic legal slice from R30 note 30,
computes the two critical graphs through order seven, and checks the actual
residual vectors. It then applies the degree-zero and degree-one evaluation
maps for a hypothetical new order-six band.
"""
from __future__ import annotations

import sympy as sp


p, b, u = sp.symbols("p b u")
f = 9 * p**3 + 13 * p**2 - 9 * p - 1
root = sp.CRootOf(f, 0)
K = sp.QQ.algebraic_field(root)
p0 = K.from_sympy(root)
T = -2 * p0**2 * (p0 + K.one) ** 2 * (p0 + 2 * K.one)


class E:
    """Q(p,b)/(f(p), b^2-T), represented as x+y*b."""

    def __init__(self, x=0, y=0):
        self.x = K.convert(x)
        self.y = K.convert(y)

    def __add__(self, value):
        value = value if isinstance(value, E) else E(value)
        return E(self.x + value.x, self.y + value.y)

    __radd__ = __add__

    def __neg__(self):
        return E(-self.x, -self.y)

    def __sub__(self, value):
        return self + (-value if isinstance(value, E) else -E(value))

    def __rsub__(self, value):
        return E(value) - self

    def __mul__(self, value):
        value = value if isinstance(value, E) else E(value)
        return E(self.x * value.x + T * self.y * value.y,
                 self.x * value.y + self.y * value.x)

    __rmul__ = __mul__

    def inv(self):
        denominator = self.x * self.x - T * self.y * self.y
        assert denominator != K.zero
        return E(self.x / denominator, -self.y / denominator)

    def __truediv__(self, value):
        return self * (value if isinstance(value, E) else E(value)).inv()

    def __eq__(self, value):
        value = value if isinstance(value, E) else E(value)
        return self.x == value.x and self.y == value.y

    def __bool__(self):
        return self.x != K.zero or self.y != K.zero


def elem(expr: sp.Expr) -> E:
    poly = sp.Poly(sp.expand(expr), b, p, domain=sp.QQ)
    value = E()
    for (b_degree, p_degree), coefficient in poly.terms():
        coefficient = K.convert(coefficient) * p0**p_degree
        if b_degree % 2:
            value += E(0, coefficient * T ** (b_degree // 2))
        else:
            value += E(coefficient * T ** (b_degree // 2), 0)
    return value


def coefficient_list(poly: sp.Expr) -> list[E]:
    polynomial = sp.Poly(sp.expand(poly), u)
    return [elem(polynomial.nth(i)) for i in range(polynomial.degree() + 1)]


def multiply(left: list[E], right: list[E], order: int) -> list[E]:
    result = [E() for _ in range(order + 1)]
    for i, left_value in enumerate(left[: order + 1]):
        for j, right_value in enumerate(right[: order + 1 - i]):
            result[i + j] += left_value * right_value
    return result


def compose(coefficients: list[E], series: list[E], order: int) -> list[E]:
    result = [E() for _ in range(order + 1)]
    for coefficient in reversed(coefficients):
        result = multiply(result, series, order)
        result[0] += coefficient
    return result


def evaluate(bands: list[list[E]], series: list[E], order: int) -> list[E]:
    result = [E() for _ in range(order + 1)]
    for band_order, coefficients in enumerate(bands[: order + 1]):
        composed = compose(coefficients, series, order - band_order)
        for coefficient_order, value in enumerate(composed):
            result[band_order + coefficient_order] += value
    return result


c0 = -p * (p + 1) ** 2 * (p + 2) / 2
c1 = -p * (p**2 + 2 * p + 2)
c2 = p * (3 * p**2 + 7 * p + 10) / 2
d0 = b * (p**2 + 2 * p + 2) / 2
A = u**2 * (u - 1) ** 2 * (u**2 + p)
B = b * u * (u - 1)
C = c0 + c1 * u + c2 * u**2 - 2 * (p + 1) * u**3 + 4 * u**4 - 2 * u**5
D = d0 - b * u
Eband = u**4 - 2 * u**3 + (p + 1) * u**2 - (c2 - 2 * p) * u - (c1 + p)
polynomial_bands = [A, B, C, D, Eband]
bands = [coefficient_list(value) for value in polynomial_bands]
derivative_bands = []
for value in polynomial_bands:
    coefficients = coefficient_list(value)
    derivative_bands.append(
        [(index + 1) * coefficients[index + 1]
         for index in range(len(coefficients) - 1)]
    )


def contact_vector(root_position: int, order: int = 7) -> list[E]:
    slope = elem(sp.diff(A, u, 2).subs(u, root_position))
    branch = [E(root_position)] + [E() for _ in range(order)]
    for coefficient_order in range(1, order + 1):
        branch[coefficient_order] = (
            -evaluate(derivative_bands, branch, coefficient_order)[coefficient_order]
            / slope
        )
    euler_bands = [
        [(4 - band_order) * coefficient for coefficient in coefficients]
        for band_order, coefficients in enumerate(bands)
    ]
    return evaluate(euler_bands, branch, order)


g0 = contact_vector(0)
g1 = contact_vector(1)
assert all(not g0[index] and not g1[index] for index in range(6))

expected_g60 = elem(-(17932 * p**2 + 33831 * p - 1585) / 108)
expected_g61 = elem(-(158 * p**2 + 326 * p + 29) / 108)
assert g0[6] == expected_g60
assert g1[6] == expected_g61
# The displayed formulas must be individually nonzero, not merely distinct.
g6_numerator_0 = 17932 * p**2 + 33831 * p - 1585
g6_numerator_1 = 158 * p**2 + 326 * p + 29
assert g0[6]
assert g1[6]
assert sp.gcd(f, g6_numerator_0) == 1
assert sp.gcd(f, g6_numerator_1) == 1
expected_g70 = elem(b * (4709 * p**2 + 783 * p - 16070) / 24)
expected_g71 = elem(-b * (2997 * p**2 + 6394 * p + 569) / 864)
assert g0[7] == expected_g70
assert g1[7] == expected_g71

# The order-six constant band has values (r,r), so (1,-1) is its left-null
# vector. The forced difference is nonzero on the exact legal algebraic slice.
g6_difference = sp.expand(
    -(17932 * p**2 + 33831 * p - 1585) / 108
    + (158 * p**2 + 326 * p + 29) / 108
)
g6_numerator = sp.together(g6_difference).as_numer_denom()[0]
assert sp.gcd(f, g6_numerator) == 1

# A degree-one band has evaluation matrix [[1,0],[1,1]], so it interpolates.
evaluation_degree_one = sp.Matrix([[1, 0], [1, 1]])
assert evaluation_degree_one.det() == 1

# The distinct resonant values are an independent changed-partition control.
critical_value_difference = 45 * p**2 + 95 * p + 16
assert sp.gcd(f, critical_value_difference) == 1

print("PASS R30 [2,2,1,1] actual g6 residual and constant-band cokernel")
print("g6(0)-g6(1) =", sp.factor(g6_difference))
print("gcd(f, g6(0) numerator) =", sp.gcd(f, g6_numerator_0))
print("gcd(f, g6(1) numerator) =", sp.gcd(f, g6_numerator_1))
print("gcd(f, numerator) =", sp.gcd(f, g6_numerator))
print("degree-one evaluation determinant =", evaluation_degree_one.det())
print("critical-value difference numerator gcd =", sp.gcd(f, critical_value_difference))
print("scope: literal q=3 ell=0 r=2 changed partition; order-six band degree boundary only")
