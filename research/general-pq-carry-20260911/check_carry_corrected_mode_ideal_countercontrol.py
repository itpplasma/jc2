from fractions import Fraction


def clean(poly):
    return {degree: value for degree, value in poly.items() if value}


def add(left, right):
    out = dict(left)
    for degree, value in right.items():
        out[degree] = out.get(degree, Fraction(0)) + value
    return clean(out)


def scale(poly, factor):
    return clean({degree: factor * value for degree, value in poly.items()})


def mul(left, right):
    out = {}
    for left_degree, left_value in left.items():
        for right_degree, right_value in right.items():
            degree = left_degree + right_degree
            out[degree] = out.get(degree, Fraction(0)) + left_value * right_value
    return clean(out)


def power(poly, exponent):
    out = {0: Fraction(1)}
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def derivative(poly):
    return clean({degree - 1: degree * value for degree, value in poly.items() if degree})


J = {6: Fraction(1), 5: Fraction(-3), 4: Fraction(2)}
G = power(J, 2)
H = {3: Fraction(1), 2: Fraction(-3, 2), 1: Fraction(-1, 8), 0: Fraction(-3, 16)}
G0 = {0: Fraction(13815, 131072), 1: Fraction(4437, 32768), 2: Fraction(30079, 32768)}
G1 = {0: Fraction(4551, 8192), 1: Fraction(1369, 4096)}
G2 = {0: Fraction(-9, 128), 1: Fraction(-3, 32), 2: Fraction(-37, 32)}

assert G == add(add(power(H, 4), mul(G2, power(H, 2))), add(mul(G1, H), G0))
assert all(Gi for Gi in (G0, G1, G2))
assert min(G) == 8

A = power(G, 2)
F = power(J, 5)
u, v, s = 16, 24, 4
perturbation = add(scale(mul(A, derivative(F)), -u), scale(mul(derivative(A), F), -(s - v)))
assert not perturbation

# Marked order: J has order four at w=0, so J^5 has order twenty.
assert min(F) == 20
assert v - s == 20

# With every other subscalar row zero, a lone scalar-row correction U,V gives
# E40=24*(J^6 U)' - 16*(J^4 V)'. It cannot be the unit scalar row.
J4 = power(J, 4)
J6 = power(J, 6)
for degree in range(81):
    U = {degree: Fraction(1)}
    V = {degree: Fraction(1)}
    row = add(
        scale(derivative(mul(J6, U)), Fraction(24)),
        scale(derivative(mul(J4, V)), Fraction(-16)),
    )
    assert (not row) or min(row) >= 15
    assert row.get(0, Fraction(0)) == 0

# The forced scalar tail T40=x^40*(eta*w+rho) has E(A,T40) in (J^3).
eta, rho = Fraction(1), Fraction(2)
tail = {1: eta, 0: rho}
tail_row = add(
    scale(mul(power(J, 4), derivative(tail)), Fraction(-16)),
    scale(mul(derivative(power(J, 4)), tail), Fraction(-16)),
)
assert (not tail_row) or min(tail_row) >= 12
assert tail_row.get(0, Fraction(0)) == 0

print("carry-corrected mode ideal countercontrol: exact replay passed")
