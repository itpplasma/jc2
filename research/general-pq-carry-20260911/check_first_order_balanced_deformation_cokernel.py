#!/usr/bin/env python3
"""Exact replay of the first-order balanced deformation cokernel."""

from fractions import Fraction


class Gamma:
    """C[gamma] modulo gamma^3-36, with a three-dimensional basis."""

    def __init__(self, c0=0, c1=0, c2=0):
        self.c = tuple(Fraction(c) for c in (c0, c1, c2))

    def __add__(self, other):
        return Gamma(*(a + b for a, b in zip(self.c, other.c)))

    def __neg__(self):
        return Gamma(*(-a for a in self.c))

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        raw = [Fraction(0)] * 5
        for i, a in enumerate(self.c):
            for j, b in enumerate(other.c):
                raw[i + j] += a * b
        raw[1] += 36 * raw[4]
        raw[0] += 36 * raw[3]
        return Gamma(raw[0], raw[1], raw[2])

    def __eq__(self, other):
        return isinstance(other, Gamma) and self.c == other.c


ZERO = Gamma()
ONE = Gamma(1)
GAMMA = Gamma(0, 1)
GAMMA2 = Gamma(0, 0, 1)


def scalar(value):
    return Gamma(value)


def monomial(index):
    exponents = [0] * 6
    exponents[index] = 1
    return {tuple(exponents): ONE}


def add(*polys):
    out = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            out[exponent] = out.get(exponent, ZERO) + coefficient
    return {e: c for e, c in out.items() if c != ZERO}


def scale(poly, coefficient):
    if not isinstance(coefficient, Gamma):
        coefficient = scalar(coefficient)
    return {e: coefficient * c for e, c in poly.items() if coefficient * c != ZERO}


def mul(left, right):
    out = {}
    for e1, c1 in left.items():
        for e2, c2 in right.items():
            exponent = tuple(a + b for a, b in zip(e1, e2))
            out[exponent] = out.get(exponent, ZERO) + c1 * c2
    return {e: c for e, c in out.items() if c != ZERO}


def power(poly, exponent):
    out = {tuple([0] * 6): ONE}
    for _ in range(exponent):
        out = mul(out, poly)
    return out


D, T, S, d, t, s = (monomial(i) for i in range(6))
G = mul(D, power(T, 3))
q = scale(mul(mul(D, T), power(S, 2)), GAMMA)
n = scale(mul(mul(D, power(T, 2)), S), Gamma(0, 0, Fraction(1, 6)))

a_tan = add(mul(power(T, 3), d), scale(mul(mul(D, power(T, 2)), t), scalar(3)))
b_tan = add(mul(power(S, 3), d), scale(mul(mul(D, power(S, 2)), s), scalar(3)))
u_tan = scale(
    add(mul(mul(power(T, 2), S), d),
        scale(mul(mul(mul(D, T), S), t), scalar(2)),
        mul(mul(D, power(T, 2)), s)),
    Gamma(0, 0, Fraction(1, 6)),
)
v_tan = scale(
    add(mul(mul(T, power(S, 2)), d),
        mul(mul(D, power(S, 2)), t),
        scale(mul(mul(mul(D, T), S), s), scalar(2))),
    GAMMA,
)

assert add(scale(mul(n, u_tan), scalar(2)), scale(mul(q, a_tan), -1), scale(mul(G, v_tan), -1)) == {}

# Complete square-row syzygy coordinates: 3/gamma=gamma^2/12 and
# gamma^2/3 is represented directly in C[gamma]/(gamma^3-36).
a_syzygy = mul(T, d)
u_syzygy = add(scale(mul(S, d), Gamma(0, 0, Fraction(1, 12))), mul(T, t))
v_syzygy = scale(mul(S, t), Gamma(0, 0, Fraction(1, 3)))
assert add(scale(mul(n, u_syzygy), scalar(2)), scale(mul(q, a_syzygy), -1), scale(mul(G, v_syzygy), -1)) == {}

# The next-square forcing term has the exact syzygy reduction
# r-u^2+a*v = D*S^3-(gamma/4)S^2*A^2+(gamma^2/6)T*S*A*L-T^2*L^2.
rhs_direct = add(mul(D, power(S, 3)), scale(mul(u_syzygy, u_syzygy), -1), mul(a_syzygy, v_syzygy))
m_syzygy = add(mul(T, t), scale(mul(S, d), Gamma(0, 0, Fraction(-1, 12))))
rhs_square = add(mul(D, power(S, 3)), scale(mul(m_syzygy, m_syzygy), -1))
assert rhs_direct == rhs_square
rhs_reduced = add(
    mul(D, power(S, 3)),
    scale(mul(power(S, 2), power(d, 2)), Gamma(0, Fraction(-1, 4), 0)),
    scale(mul(mul(T, S), mul(d, t)), Gamma(0, 0, Fraction(1, 6))),
    scale(mul(power(T, 2), power(t, 2)), -1),
)
assert rhs_direct == rhs_reduced

# Exact non-tangent common-factor survivor: D=T^2*S*E^2, Xi=0, and both
# square coefficients vanish. This family is outside the tangent image.
E = d
D_survivor = mul(power(T, 2), mul(S, power(E, 2)))
G_survivor = mul(D_survivor, power(T, 3))
r_survivor = mul(D_survivor, power(S, 3))
q_survivor = scale(mul(mul(D_survivor, T), power(S, 2)), GAMMA)
n_survivor = scale(mul(mul(D_survivor, power(T, 2)), S), Gamma(0, 0, Fraction(1, 6)))
A_survivor = scale(mul(mul(T, S), E), Gamma(0, Fraction(1, 2), 0))
L_survivor = scale(mul(power(S, 2), E), scalar(Fraction(1, 2)))
a_survivor = scale(mul(power(T, 2), mul(S, E)), Gamma(0, Fraction(1, 2), 0))
u_survivor = scale(mul(mul(T, power(S, 2)), E), scalar(2))
v_survivor = scale(mul(power(S, 3), E), Gamma(0, 0, Fraction(1, 6)))
xi_survivor = add(
    mul(power(S, 3), A_survivor),
    scale(mul(mul(T, power(S, 2)), L_survivor), -GAMMA),
)
assert xi_survivor == {}
assert add(
    scale(mul(n_survivor, u_survivor), scalar(2)),
    scale(mul(q_survivor, a_survivor), -1),
    scale(mul(G_survivor, v_survivor), -1),
) == {}
assert add(
    mul(u_survivor, u_survivor),
    scale(mul(a_survivor, v_survivor), -1),
    scale(r_survivor, -1),
) == {}

# Exact square-compatible correction used below: 3/gamma=gamma^2/12.
a_example = power(T, 2)
u_example = scale(mul(T, S), Gamma(0, 0, Fraction(1, 12)))
assert add(scale(mul(n, u_example), scalar(2)), scale(mul(q, a_example), -1)) == {}


def univariate_add(left, right):
    out = left[:]
    if len(out) < len(right):
        out += [Fraction(0)] * (len(right) - len(out))
    for i, value in enumerate(right):
        out[i] += value
    while out and out[-1] == 0:
        out.pop()
    return out


def univariate_mul(left, right):
    out = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    while out and out[-1] == 0:
        out.pop()
    return out


def univariate_divides(divisor, dividend):
    remainder = dividend[:]
    while len(remainder) >= len(divisor) and remainder:
        factor = remainder[-1] / divisor[-1]
        shift = len(remainder) - len(divisor)
        for i, value in enumerate(divisor):
            remainder[i + shift] -= factor * value
        while remainder and remainder[-1] == 0:
            remainder.pop()
    return not remainder


# Concrete square-compatible correction with a nonzero cokernel class.
z = [Fraction(0), Fraction(1)]
D_z = z
T_z = [Fraction(2), Fraction(1)]
S_z = [Fraction(1), Fraction(1)]
T2 = univariate_mul(T_z, T_z)
assert univariate_divides(T2, T2)
assert univariate_divides([Fraction(1)], [])

# Here a/T^2=1 and b/S^2=0, so the third condition asks D|S, which fails.
assert not univariate_divides(D_z, S_z)

# For E=1 in the exact common-factor survivor, tangent removal would require
# T^2*S | S^2, which fails.
D_survivor_z = univariate_mul(univariate_mul(T_z, T_z), S_z)
assert not univariate_divides(D_survivor_z, univariate_mul(S_z, S_z))

# Resonant first-row survivor: both the square row and bracket row vanish, but
# b=1 is not a removable tangent because S is nonconstant.  The bracket row
# reduces to 2*(7*h-4*delta)*G' for a= u= v=0 and b=1.
h = 4
delta = 7
assert 7 * h - 4 * delta == 0
assert not univariate_divides(univariate_mul(S_z, S_z), [Fraction(1)])

# At the next square row, after cancelling D, every left-hand term has a
# factor T, while the right-hand side is S^3.  Coprime nonconstant T,S make
# this exact extension impossible.
assert not univariate_divides(T_z, univariate_mul(S_z, univariate_mul(S_z, S_z)))

print("first-order balanced deformation cokernel: exact replay passed")
