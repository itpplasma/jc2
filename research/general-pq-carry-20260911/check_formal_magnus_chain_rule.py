"""Exact dual-number replay of the pre-projection Magnus chain-rule nullspace."""

from fractions import Fraction


def add(left, right):
    out = dict(left)
    for key, value in right.items():
        out[key] = out.get(key, Fraction(0)) + value
        if not out[key]:
            del out[key]
    return out


def scale(poly, factor):
    factor = Fraction(factor)
    return {key: value * factor for key, value in poly.items() if value * factor}


def mul(left, right):
    out = {}
    for (i, j), left_value in left.items():
        for (k, ell), right_value in right.items():
            key = (i + k, j + ell)
            out[key] = out.get(key, Fraction(0)) + left_value * right_value
    return {key: value for key, value in out.items() if value}


def xdx(poly):
    return {(i, j): i * value for (i, j), value in poly.items() if i * value}


def dw(poly):
    return {(i, j - 1): j * value for (i, j), value in poly.items() if j * value}


def pair_add(left, right):
    return add(left[0], right[0]), add(left[1], right[1])


def pair_scale(poly, factor):
    return scale(poly[0], factor), scale(poly[1], factor)


def pair_mul(left, right):
    return (
        mul(left[0], right[0]),
        add(mul(left[0], right[1]), mul(left[1], right[0])),
    )


def pair_xdx(poly):
    return xdx(poly[0]), xdx(poly[1])


def pair_dw(poly):
    return dw(poly[0]), dw(poly[1])


def pair_sub(left, right):
    return pair_add(left, pair_scale(right, -1))


def monomial(x_degree, w_degree, coefficient=1):
    return {(x_degree, w_degree): Fraction(coefficient)}


def replay(c, L, modes, K_degree, slice_degree, slice_coefficients):
    K_power = lambda exponent: monomial(0, K_degree * exponent)
    A = (
        K_power(2 * c),
        {(slice_degree, j): Fraction(value) for j, value in slice_coefficients.items()},
    )
    B = ({}, {})
    for ell, coefficient in modes:
        row = (3 * c - ell) * L
        theta = Fraction(ell, 2 * c)
        B = pair_add(
            B,
            (
                monomial(row, K_degree * ell, coefficient),
                {
                    (row + slice_degree, K_degree * (ell - 2 * c) + j):
                    Fraction(coefficient) * theta * value
                    for j, value in slice_coefficients.items()
                },
            ),
        )

    u, v = 2 * c * L, 3 * c * L
    A_weight = pair_sub(pair_xdx(A), pair_scale(A, u))
    B_weight = pair_sub(pair_xdx(B), pair_scale(B, v))
    bracket = pair_sub(
        pair_mul(A_weight, pair_dw(B)),
        pair_mul(pair_dw(A), B_weight),
    )
    return bracket


CASES = (
    (2, 1, ((6, 1), (5, 2), (3, -1), (1, 3)), 2, 7, {4: 3, 1: -2, 0: 5}),
    (3, 2, ((9, 1), (8, -2), (4, 3), (1, 5)), 3, 11, {5: 1, 2: -3, 0: 1}),
    (4, 1, ((12, 1), (10, 2), (7, -3), (2, 4)), 2, 5, {6: 2, 1: -1, 0: 4}),
)

for case in CASES:
    assert replay(*case) == ({}, {}), case


def weighted_bracket(left, right, u, v):
    return add(
        mul(add(xdx(left), scale(left, -u)), dw(right)),
        scale(mul(dw(left), add(xdx(right), scale(right, -v))), -1),
    )


A = {(0, 4): Fraction(1), (5, 0): Fraction(1)}
B = {(0, 6): Fraction(1), (5, 2): Fraction(3, 2)}
T = {(10, -2): Fraction(3, 8)}
E_B = weighted_bracket(A, B, 4, 6)
E_T = weighted_bracket(A, T, 4, 6)
assert E_B.get((10, 1)) == Fraction(3)
assert E_T.get((10, 1)) == Fraction(-3)
assert add(E_B, E_T).get((10, 1), Fraction(0)) == 0

print("formal Magnus chain-rule nullspace: exact replay passed (3 arbitrary-slice cases)")
print("projection-defect sign control: exact scalar-row replay passed")
