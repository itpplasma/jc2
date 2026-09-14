#!/usr/bin/env python3
"""Exact polynomial replay of the one-step intermediate bracket row."""

from fractions import Fraction


def add(*polys):
    out = {}
    for poly in polys:
        for degree, coefficient in poly.items():
            out[degree] = out.get(degree, Fraction(0)) + coefficient
    return {degree: coefficient for degree, coefficient in out.items() if coefficient}


def scale(poly, coefficient):
    return {degree: coefficient * value for degree, value in poly.items() if coefficient * value}


def mul(left, right):
    out = {}
    for degree_left, coefficient_left in left.items():
        for degree_right, coefficient_right in right.items():
            degree = degree_left + degree_right
            out[degree] = out.get(degree, Fraction(0)) + coefficient_left * coefficient_right
    return {degree: coefficient for degree, coefficient in out.items() if coefficient}


def derivative(poly):
    return {
        degree - 1: degree * coefficient
        for degree, coefficient in poly.items()
        if degree and degree * coefficient
    }


def power(poly, exponent):
    out = {0: Fraction(1)}
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def row_from_lift(delta, h, D, T, S, L):
    # Divide the full coefficient row by the common nonzero gamma factor and
    # reduce gamma^3=36.  Then n=(gamma^2/6)n0, q=gamma*q0,
    # k=(gamma^2/3)k0 contribute the exact factor 2 in n*k'.
    n0 = mul(D, mul(power(T, 2), S))
    q0 = mul(D, mul(T, power(S, 2)))
    ell = mul(T, L)
    k0 = mul(S, L)
    rho = 2 * h

    lhs = add(
        scale(mul(ell, derivative(q0)), 3 * h - 2 * delta),
        scale(mul(n0, derivative(k0)), -2 * (2 * delta - rho)),
        scale(mul(derivative(n0), k0), -2 * (5 * h - 3 * delta)),
        scale(mul(q0, derivative(ell)), 3 * delta - 2 * rho),
    )

    M = add(
        scale(mul(mul(mul(T, S), L), derivative(D)), 4 * delta - 7 * h),
        scale(mul(mul(mul(D, S), L), derivative(T)), 13 * delta - 21 * h),
        scale(mul(mul(mul(D, T), L), derivative(S)), -2 * delta),
        scale(mul(mul(mul(D, T), S), derivative(L)), -delta),
    )
    rhs = mul(T, mul(S, M))
    return lhs, rhs


for delta, h in ((4, 1), (7, 2), (11, 3), (18, 5)):
    D = {0: Fraction(2), 1: Fraction(1), 3: Fraction(1)}
    T = {0: Fraction(-1), 1: Fraction(2), 2: Fraction(1)}
    S = {0: Fraction(1), 1: Fraction(1)}
    L = {0: Fraction(3), 2: Fraction(1)}
    lhs, rhs = row_from_lift(delta, h, D, T, S, L)
    assert lhs == rhs


# Reproduce the pure-monomial control's nonzero first row at M=1.
T = {0: Fraction(-1), 2: Fraction(1)}
E = {2: Fraction(-2), 5: Fraction(1)}
D = mul(power(T, 2), power(E, 2))
S = {0: Fraction(1)}
L = E
lhs, rhs = row_from_lift(4, 1, D, T, S, L)
expected = scale(
    mul(
        mul(power(T, 3), power(E, 2)),
        add(
            scale(mul(E, derivative(T)), 7),
            scale(mul(T, derivative(E)), 2),
        ),
    ),
    7,
)
assert rhs == expected
assert rhs

# The same coprime pure-monomial shape has a nonzero first row for every
# positive one-step order h, not only h=M.
for h in range(1, 13):
    lhs_h, rhs_h = row_from_lift(4, h, D, T, S, L)
    expected_h = scale(
        mul(
            mul(D, T),
            add(
                scale(mul(E, derivative(T)), 3 * 4 - 5 * h),
                scale(mul(T, derivative(E)), 4 - 2 * h),
            ),
        ),
        7,
    )
    assert lhs_h == rhs_h == expected_h
    assert rhs_h

# The zero-lift stratum is retained separately from the first-nonzero-lift
# hypothesis and gives a zero row without dividing by L.
zero_lhs, zero_rhs = row_from_lift(4, 1, D, T, S, {})
assert not zero_lhs and not zero_rhs

# The same control misses the necessary degree resonance for a vanishing row.
assert 3 * 4 * 0 != 7 * (4 - 2 * 1) * 14 + 14 * (2 * 4 - 3 * 1) * 2

print("one-step intermediate bracket transport: exact replay passed")
