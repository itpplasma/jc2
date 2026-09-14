#!/usr/bin/env python3
"""Replay the bracket row after the complete square-row syzygy substitution."""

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


def derivative(poly):
    return trim([i * poly[i] for i in range(1, len(poly))])


def product(*polys):
    out = [Fraction(1)]
    for poly in polys:
        out = mul(out, poly)
    return out


D = [Fraction(0), Fraction(1)]
T = [Fraction(2), Fraction(1)]
S = [Fraction(1), Fraction(1)]
A = [Fraction(3), Fraction(-1), Fraction(1)]
L = [Fraction(-2), Fraction(0), Fraction(1)]
b = [Fraction(1), Fraction(2)]


def check(delta, h):
    q0 = product(D, T, S, S)
    n0 = product(D, T, T, S)
    r = product(D, S, S, S)

    # A-part, after cancelling the gamma factor.
    a = product(T, A)
    u_a = scale(product(S, A), 3)
    direct_a = add(
        scale(product(u_a, derivative(q0)), 3 * h - 2 * delta),
        scale(product(derivative(u_a), q0), 3 * delta - 4 * h),
        scale(product(a, derivative(r)), -2 * (h - delta)),
        scale(product(derivative(a), r), -2 * (4 * delta - 6 * h)),
    )
    reduced_a = add(
        scale(product(T, S, S, S, A, derivative(D)), 7 * h - 4 * delta),
        scale(product(D, S, S, S, A, derivative(T)), 7 * (3 * h - 2 * delta)),
        scale(product(D, T, S, S, A, derivative(S)), 3 * delta),
        scale(product(D, T, S, S, S, derivative(A)), delta),
    )

    # L-part, after dividing by the common gamma factor.
    u_l = product(T, L)
    v_l = product(S, L)
    direct_l = add(
        scale(product(u_l, derivative(q0)), 3 * h - 2 * delta),
        scale(product(n0, derivative(v_l)), -2 * (2 * delta - 2 * h)),
        scale(product(derivative(u_l), q0), 3 * delta - 4 * h),
        scale(product(derivative(n0), v_l), -2 * (5 * h - 3 * delta)),
    )
    reduced_l = add(
        scale(product(T, T, S, S, L, derivative(D)), 4 * delta - 7 * h),
        scale(product(D, T, S, S, L, derivative(T)), 13 * delta - 21 * h),
        scale(product(D, T, T, S, L, derivative(S)), -2 * delta),
        scale(product(D, T, T, S, S, derivative(L)), -delta),
    )

    # Free remainder-correction part.
    G = product(D, T, T, T)
    direct_b = add(
        scale(product(G, derivative(b)), 2 * delta),
        scale(product(derivative(G), b), 2 * (7 * h - 4 * delta)),
    )
    reduced_b = add(
        scale(product(T, T, T, b, derivative(D)), 2 * (7 * h - 4 * delta)),
        scale(product(D, T, T, b, derivative(T)), 6 * (7 * h - 4 * delta)),
        scale(product(D, T, T, T, derivative(b)), 2 * delta),
    )

    assert direct_a == reduced_a
    assert direct_l == reduced_l
    assert direct_b == reduced_b


for delta, h in ((4, 1), (7, 2), (11, 3), (18, 5), (21, 12)):
    check(delta, h)


print("balanced syzygy bracket reduction: exact replay passed")

