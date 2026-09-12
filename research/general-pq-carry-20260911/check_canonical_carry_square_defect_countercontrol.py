#!/usr/bin/env python3
"""Exact replay of the canonical-carry square-defect countercontrol."""

from fractions import Fraction


def monomial(coefficient, degree):
    return {degree: Fraction(coefficient)}


def mul(left, right):
    out = {}
    for degree_left, coefficient_left in left.items():
        for degree_right, coefficient_right in right.items():
            degree = degree_left + degree_right
            out[degree] = out.get(degree, Fraction(0)) + coefficient_left * coefficient_right
    return {degree: coefficient for degree, coefficient in out.items() if coefficient}


def add(*polys):
    out = {}
    for poly in polys:
        for degree, coefficient in poly.items():
            out[degree] = out.get(degree, Fraction(0)) + coefficient
    return {degree: coefficient for degree, coefficient in out.items() if coefficient}


def scale(poly, coefficient):
    return {degree: coefficient * value for degree, value in poly.items() if coefficient * value}


def power(poly, exponent):
    out = {0: Fraction(1)}
    for _ in range(exponent):
        out = mul(out, poly)
    return out


for beta in range(2, 21):
    D = monomial(1, beta)
    U = monomial(1, beta - 1)
    carry = monomial(1, beta - 2)
    C4 = scale(U, 2)
    C3 = carry
    C2 = C1 = C0 = {}

    # U^2 = D*carry: exact Euclidean carry, with zero remainder.
    assert mul(U, U) == mul(D, carry)
    G = add(power(D, 3), mul(U, D))
    canonical_A = add(
        power(D, 6),
        mul(scale(U, 2), power(D, 4)),
        mul(carry, power(D, 3)),
    )
    assert mul(G, G) == canonical_A

    psi2 = add(scale(C2, 4), scale(mul(C4, C4), -1))
    psi1 = add(scale(C1, 2), scale(mul(C4, C3), -1))
    psi0 = add(scale(C0, 4), scale(mul(C3, C3), -1))

    assert psi2 == monomial(-4, 2 * beta - 2)
    assert psi1 == monomial(-2, 2 * beta - 3)
    assert psi0 == monomial(-1, 2 * beta - 4)
    assert psi2 and psi1 and psi0


print("canonical-carry square-defect countercontrol: exact replay passed")
