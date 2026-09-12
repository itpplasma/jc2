#!/usr/bin/env python3
"""Exact replay of the carry-corrected p=6,q=9 endpoint image."""

from fractions import Fraction


def trim(poly):
    out = poly[:]
    while out and out[-1] == 0:
        out.pop()
    return out


def add(*polys):
    size = max((len(poly) for poly in polys), default=0)
    out = [Fraction(0)] * size
    for poly in polys:
        for i, coefficient in enumerate(poly):
            out[i] += coefficient
    return trim(out)


def scale(poly, coefficient):
    return trim([coefficient * value for value in poly])


def mul(left, right):
    out = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return trim(out)


def power(poly, exponent):
    out = [Fraction(1)]
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def divmod_poly(dividend, divisor):
    remainder = dividend[:]
    quotient = [Fraction(0)] * max(1, len(remainder) - len(divisor) + 1)
    while len(remainder) >= len(divisor) and remainder:
        shift = len(remainder) - len(divisor)
        factor = remainder[-1] / divisor[-1]
        quotient[shift] += factor
        for i, coefficient in enumerate(divisor):
            remainder[i + shift] -= factor * coefficient
        remainder = trim(remainder)
    return trim(quotient), remainder


def carry_product(D, left, right):
    quotient, remainder = divmod_poly(mul(left, right), D)
    assert len(remainder) <= len(D) - 1
    return quotient, remainder


def canonical_sum(D, leading_power, digits):
    out = power(D, leading_power)
    for exponent, coefficient in digits.items():
        out = add(out, mul(coefficient, power(D, exponent)))
    return out


def canonical_square(D, U, V):
    q_u, r_u = carry_product(D, U, U)
    q_uv, r_uv = carry_product(D, U, V)
    q_v, r_v = carry_product(D, V, V)
    return {
        4: scale(U, 2),
        3: add(scale(V, 2), q_u),
        2: add(r_u, scale(q_uv, 2)),
        1: add(scale(r_uv, 2), q_v),
        0: r_v,
    }


def canonical_cubic(D, square_digits, U, V):
    c = {6: [Fraction(1)], 5: []}
    c.update(square_digits)
    zero = []
    digits = {}
    for k in range(9):
        term = c.get(k - 3, zero)[:]
        if c.get(k - 1, zero):
            _, remainder = carry_product(D, c[k - 1], U)
            term = add(term, remainder)
        if c.get(k - 2, zero):
            quotient, _ = carry_product(D, c[k - 2], U)
            term = add(term, quotient)
        if c.get(k, zero):
            _, remainder = carry_product(D, c[k], V)
            term = add(term, remainder)
        if c.get(k - 1, zero):
            quotient, _ = carry_product(D, c[k - 1], V)
            term = add(term, quotient)
        digits[k] = term
    return digits


for beta in range(2, 11):
    # Nontrivial monic D, U, V with exact rational coefficients.
    D = [Fraction(2), Fraction(-1)] + [Fraction(0)] * (beta - 2) + [Fraction(1)]
    U = [Fraction(1), Fraction(2)] + [Fraction(0)] * (beta - 2)
    V = [Fraction(-2), Fraction(1)] + [Fraction(3)] * (beta - 2)
    D = trim(D)
    U = trim(U)
    V = trim(V)

    G = add(power(D, 3), mul(U, D), V)
    square_digits = canonical_square(D, U, V)
    assert canonical_sum(D, 6, square_digits) == mul(G, G)

    cubic_digits = canonical_cubic(D, square_digits, U, V)
    assert cubic_digits[8] == []
    assert canonical_sum(D, 9, cubic_digits) == mul(mul(G, G), G)


print("p6 carry-corrected endpoint image: exact replay passed")

