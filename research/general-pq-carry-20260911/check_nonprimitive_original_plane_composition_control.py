"""Exact replay of the smallest nonprimitive original-plane composition control."""

from fractions import Fraction


ZERO = Fraction(0)
ONE = Fraction(1)


def add(*polys):
    out = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            out[exponent] = out.get(exponent, ZERO) + coefficient
    return {e: c for e, c in out.items() if c}


def scale(poly, coefficient):
    return {e: coefficient * c for e, c in poly.items() if coefficient * c}


def mul(left, right):
    out = {}
    for (i, j), left_coefficient in left.items():
        for (k, ell), right_coefficient in right.items():
            exponent = (i + k, j + ell)
            out[exponent] = out.get(exponent, ZERO) + left_coefficient * right_coefficient
    return {e: c for e, c in out.items() if c}


def power(poly, exponent):
    result = {(0, 0): ONE}
    for _ in range(exponent):
        result = mul(result, poly)
    return result


def derivative(poly, axis):
    out = {}
    for (i, j), coefficient in poly.items():
        degree = (i, j)[axis]
        if degree:
            exponent = (i - 1, j) if axis == 0 else (i, j - 1)
            out[exponent] = out.get(exponent, ZERO) + degree * coefficient
    return {e: c for e, c in out.items() if c}


def hat_to_plane(poly, shift):
    out = {}
    for (x_degree, w_degree), coefficient in poly.items():
        x_plane_degree = x_degree + w_degree - shift
        assert x_plane_degree >= 0
        exponent = (x_plane_degree, w_degree)
        out[exponent] = out.get(exponent, ZERO) + coefficient
    return {e: c for e, c in out.items() if c}


def coefficient_x(poly, degree):
    return {(0, w): coefficient for (x, w), coefficient in poly.items() if x == degree}


def order_at_zero(poly):
    return min(w for (_unused, w) in poly)


# alpha=1, beta=2, Delta=1, d=p=2, b=3, q=6, k=2, ell=4, g=2.
K = {(0, 4): ONE, (0, 2): ONE}
X2 = {(2, 0): ONE}
Ahat = K
Bhat = add(power(K, 3), mul(X2, power(K, 2)))

P = hat_to_plane(Ahat, 2)
Q = hat_to_plane(Bhat, 6)
S = {(0, 0): ONE, (2, 2): ONE}
expected_P = mul({(0, 2): ONE}, S)
expected_Q = add(power(expected_P, 3), power(expected_P, 2))
assert P == expected_P, (P, expected_P)
assert Q == expected_Q, (Q, expected_Q)

jacobian = add(
    mul(derivative(P, 0), derivative(Q, 1)),
    scale(mul(derivative(P, 1), derivative(Q, 0)), -ONE),
)
assert jacobian == {}

# Endpoint powers and exact marked descent saturation.
assert coefficient_x(Ahat, 0) == K
assert coefficient_x(Bhat, 0) == power(K, 3)
mode = coefficient_x(Bhat, 2)
assert mode == power(K, 2)
assert order_at_zero(K) == 2       # d*Delta
assert order_at_zero(mode) == 4    # q*Delta-k*Delta

# The retained fractional power is an H-polynomial in this beta=2 instance.
H = {(0, 2): ONE, (0, 0): Fraction(1, 2)}
left = power(K, 2)
right = power(add(power(H, 2), scale({(0, 0): ONE}, -Fraction(1, 4))), 2)
assert left == right

# Source action: zeta=-1 fixes x=z^2 and w=z*t.
alpha, beta, Delta = 1, 2, 1
assert beta == Delta + alpha

print("nonprimitive original-plane composition control: exact replay passed")
