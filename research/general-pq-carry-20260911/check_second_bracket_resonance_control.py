"""Exact replay of the resonant monomial square/bracket control."""

from fractions import Fraction


class Gamma:
    """C[gamma] modulo gamma^3-36."""

    def __init__(self, c0=0, c1=0, c2=0):
        self.c = tuple(Fraction(c) for c in (c0, c1, c2))

    def __add__(self, other):
        other = gamma(other)
        return Gamma(*(a + b for a, b in zip(self.c, other.c)))

    __radd__ = __add__

    def __neg__(self):
        return Gamma(*(-a for a in self.c))

    def __sub__(self, other):
        return self + (-gamma(other))

    def __rsub__(self, other):
        return gamma(other) - self

    def __mul__(self, other):
        other = gamma(other)
        raw = [Fraction(0)] * 5
        for i, a in enumerate(self.c):
            for j, b in enumerate(other.c):
                raw[i + j] += a * b
        raw[1] += 36 * raw[4]
        raw[0] += 36 * raw[3]
        return Gamma(raw[0], raw[1], raw[2])

    __rmul__ = __mul__

    def __truediv__(self, other):
        return Gamma(*(a / Fraction(other) for a in self.c))

    def __eq__(self, other):
        return isinstance(other, Gamma) and self.c == other.c


def gamma(value):
    return value if isinstance(value, Gamma) else Gamma(value)


ZERO = Gamma()
ONE = Gamma(1)
GAMMA = Gamma(0, 1)
GAMMA2 = Gamma(0, 0, 1)


def monomial(x_degree, w_degree, coefficient=ONE):
    return {(x_degree, w_degree): gamma(coefficient)}


def add(*polys):
    out = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            out[exponent] = out.get(exponent, ZERO) + coefficient
    return {e: c for e, c in out.items() if c != ZERO}


def scale(poly, coefficient):
    coefficient = gamma(coefficient)
    return {e: coefficient * c for e, c in poly.items() if coefficient * c != ZERO}


def mul(left, right):
    out = {}
    for (i, j), left_coefficient in left.items():
        for (k, l), right_coefficient in right.items():
            exponent = (i + k, j + l)
            out[exponent] = out.get(exponent, ZERO) + left_coefficient * right_coefficient
    return {e: c for e, c in out.items() if c != ZERO}


def dx(poly):
    return {
        (i - 1, j): coefficient * i
        for (i, j), coefficient in poly.items()
        if i and coefficient * i != ZERO
    }


def dw(poly):
    return {
        (i, j - 1): coefficient * j
        for (i, j), coefficient in poly.items()
        if j and coefficient * j != ZERO
    }


def xdx(poly):
    return {
        (i, j): coefficient * i
        for (i, j), coefficient in poly.items()
        if coefficient * i != ZERO
    }


def candidate(h, t_degree=1, e_degree=0):
    d_degree = 2 * t_degree + 2 * e_degree
    H = add(
        monomial(0, 5 * t_degree + 2 * e_degree),
        scale(monomial(h, 2 * t_degree + e_degree), GAMMA / 2),
    )
    N = add(
        scale(monomial(0, 4 * t_degree + 2 * e_degree), GAMMA2 / 6),
        scale(monomial(h, t_degree + e_degree), 2),
    )
    Q = add(
        scale(monomial(0, 3 * t_degree + 2 * e_degree), GAMMA),
        scale(monomial(h, e_degree), GAMMA2 / 6),
    )
    R = monomial(0, d_degree)
    return H, N, Q, R


def bracket(H, N, Q, R, h, delta):
    rho = 2 * h
    nq = add(
        mul(add(xdx(N), scale(N, -(2 * delta - rho))), dw(Q)),
        scale(mul(dw(N), add(xdx(Q), scale(Q, -(3 * delta - 2 * rho)))), -1),
    )
    hr = add(
        mul(add(xdx(H), scale(H, -delta)), dw(R)),
        scale(mul(dw(H), add(xdx(R), scale(R, -(4 * delta - 3 * rho)))), -1),
    )
    return add(nq, scale(hr, -2))


def shift_x(poly, amount):
    return {(i + amount, j): coefficient for (i, j), coefficient in poly.items()}


def second_row_candidate(h, A2, L2, B2):
    H, N, Q, R = candidate(h)
    H2 = mul(monomial(0, 1), A2)
    N2 = add(scale(A2, GAMMA2 / 12), mul(monomial(0, 1), L2))
    Q2 = scale(L2, GAMMA2 / 3)
    return (
        add(H, shift_x(H2, 2 * h)),
        add(N, shift_x(N2, 2 * h)),
        add(Q, shift_x(Q2, 2 * h)),
        add(R, shift_x(B2, 2 * h)),
    )


def second_row_expected(h, delta, A2, L2, B2):
    correction = add(
        scale(mul(monomial(0, 3), dw(A2)), delta),
        scale(mul(monomial(0, 2), A2), 2 * (20 * h - 11 * delta)),
        scale(mul(monomial(0, 4), dw(L2)), -GAMMA * delta),
        scale(mul(monomial(0, 3), L2), GAMMA * (21 * delta - 40 * h)),
        scale(mul(monomial(0, 5), dw(B2)), 2 * delta),
        scale(mul(monomial(0, 4), B2), 40 * (2 * h - delta)),
    )
    return add(
        shift_x(correction, 2 * h),
        scale(monomial(2 * h, 0), -(GAMMA2 / 3) * (5 * h - 3 * delta)),
    )


for h, delta in ((1, 1), (3, 4), (3, 5)):
    H, N, Q, R = candidate(h)
    square_defect = add(
        mul(N, N),
        scale(mul(H, Q), -1),
        scale(monomial(2 * h, 2), -1),
    )
    assert square_defect == {}, (h, delta, square_defect)
    actual = bracket(H, N, Q, R, h, delta)
    expected = scale(monomial(2 * h, 0), GAMMA2 / 3 * (3 * delta - 5 * h))
    assert actual == expected, (h, delta, actual, expected)


for h, delta in ((1, 1), (3, 4), (4, 7), (6, 11)):
    for A2, L2, B2 in (
        (monomial(0, 0), {}, {}),
        (add(monomial(0, 2), monomial(0, 0)), monomial(0, 1), monomial(0, 3)),
    ):
        H2, N2, Q2, R2 = second_row_candidate(h, A2, L2, B2)
        square_row = {
            exponent: coefficient
            for exponent, coefficient in add(
                mul(N2, N2),
                scale(mul(H2, Q2), -1),
                scale(shift_x(R2, 2 * h), -1),
            ).items()
            if exponent[0] == 2 * h
        }
        assert square_row == {}, (h, delta, square_row)
        actual = {
            exponent: coefficient
            for exponent, coefficient in bracket(H2, N2, Q2, R2, h, delta).items()
            if exponent[0] == 2 * h
        }
        expected = second_row_expected(h, delta, A2, L2, B2)
        assert actual == expected, (h, delta, actual, expected)

H, N, Q, R = candidate(3)
assert bracket(H, N, Q, R, 3, 5) == {}

# Strict classified case: h=6, delta=11, T=w, E=w^3, S=1.
# Here (3*delta-5*h) + (delta-2*h)*3 = 0.
assert (3 * 11 - 5 * 6) + (11 - 2 * 6) * 3 == 0
H, N, Q, R = candidate(6, t_degree=1, e_degree=3)
assert bracket(H, N, Q, R, 6, 11) == {}

# Constant-defect resonant family: D=1, T arbitrary, delta=3h/2.
for h, T in (
    (2, monomial(0, 1)),
    (2, add(monomial(0, 2), add(monomial(0, 1), monomial(0, 0)))),
    (4, add(monomial(0, 3), scale(monomial(0, 1), 2), monomial(0, 0))),
):
    delta = 3 * h // 2
    H = add(mul(mul(T, T), T), scale(mul(monomial(h, 0), T), GAMMA / 3))
    N = add(scale(mul(T, T), GAMMA2 / 6), monomial(h, 0))
    Q = scale(T, GAMMA)
    R = monomial(0, 0)
    square_defect = add(
        mul(N, N),
        scale(mul(H, Q), -1),
        scale(monomial(2 * h, 0), -1),
    )
    assert square_defect == {}
    assert bracket(H, N, Q, R, h, delta) == {}

print("second-bracket resonance control: exact replay passed")
