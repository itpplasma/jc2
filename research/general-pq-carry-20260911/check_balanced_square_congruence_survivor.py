from fractions import Fraction


class C:
    """Q[c] modulo c^3=3/4."""

    def __init__(self, a=0, b=0, d=0):
        self.v = (Fraction(a), Fraction(b), Fraction(d))

    def __add__(self, other):
        other = as_c(other)
        return C(*(x + y for x, y in zip(self.v, other.v)))

    __radd__ = __add__

    def __neg__(self):
        return C(*(-x for x in self.v))

    def __sub__(self, other):
        return self + (-as_c(other))

    def __rsub__(self, other):
        return as_c(other) - self

    def __mul__(self, other):
        other = as_c(other)
        raw = [Fraction(0)] * 5
        for i, x in enumerate(self.v):
            for j, y in enumerate(other.v):
                raw[i + j] += x * y
        raw[0] += Fraction(3, 4) * raw[3]
        raw[1] += Fraction(3, 4) * raw[4]
        return C(raw[0], raw[1], raw[2])

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Fraction(other)
        return C(*(x / other for x in self.v))

    def __eq__(self, other):
        return isinstance(other, C) and self.v == other.v


def as_c(value):
    return value if isinstance(value, C) else C(value)


ZERO = C()
ONE = C(1)
c = C(0, 1)
c2 = c * c
c4 = c2 * c2


def add(a, b):
    out = dict(a)
    for key, value in b.items():
        out[key] = out.get(key, ZERO) + value
    return {key: value for key, value in out.items() if value != ZERO}


def scale(a, coefficient):
    coefficient = as_c(coefficient)
    return {key: coefficient * value for key, value in a.items()
            if coefficient * value != ZERO}


def mul(a, b):
    out = {}
    for i, av in a.items():
        for j, bv in b.items():
            out[i + j] = out.get(i + j, ZERO) + av * bv
    return {key: value for key, value in out.items() if value != ZERO}


def power(a, exponent):
    out = {0: ONE}
    for _ in range(exponent):
        out = mul(out, a)
    return out


def derivative(a):
    return {degree - 1: coefficient * degree
            for degree, coefficient in a.items() if degree}


T = {1: ONE}
S = {2: ONE, 0: c2}
D = {0: ONE}
A = {0: ONE}
L = {}
a = T
u = scale(S, c)
v = {}
G = power(T, 3)
gamma = c2 * 4
q = scale(mul(T, power(S, 2)), gamma)
n = scale(mul(power(T, 2), S), c * 2)
M = scale(S, -c)
r = power(S, 3)

assert add(scale(mul(n, u), 2),
           scale(add(mul(a, q), mul(G, v)), -1)) == {}
assert add(r, scale(power(M, 2), -1)) == mul(power(T, 2), power(S, 2))

N2 = scale(S, c2 / 3)
assert scale(mul(n, N2), 2) == mul(power(T, 2), power(S, 2))

b = {4: C(-Fraction(1, 2)),
     2: -c2 * Fraction(3, 2),
     0: -c4 * Fraction(3, 2)}
bracket_row = add(
    scale(mul(T, mul(power(S, 2), derivative(S))), 3 * 3),
    add(
        scale(mul(power(T, 2), b), 6 * (7 * 2 - 4 * 3)),
        scale(mul(power(T, 3), derivative(b)), 2 * 3),
    ),
)
assert bracket_row == {}

assert max(a) == 1  # a=T, so T^2 cannot divide a.
print("balanced square-congruence survivor: exact replay passed")
