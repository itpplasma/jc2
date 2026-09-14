from fractions import Fraction


def add(a, b):
    out = dict(a)
    for key, value in b.items():
        out[key] = out.get(key, Fraction(0)) + value
    return {key: value for key, value in out.items() if value}


def scale(a, coefficient):
    return {key: value * coefficient for key, value in a.items()
            if value * coefficient}


def mul(a, b):
    out = {}
    for i, av in a.items():
        for j, bv in b.items():
            out[i + j] = out.get(i + j, Fraction(0)) + av * bv
    return {key: value for key, value in out.items() if value}


def divrem(a, b):
    remainder = dict(a)
    quotient = {}
    divisor_degree = max(b)
    divisor_lead = b[divisor_degree]
    while remainder and max(remainder) >= divisor_degree:
        degree = max(remainder)
        coefficient = remainder[degree] / divisor_lead
        shift = degree - divisor_degree
        quotient[shift] = quotient.get(shift, Fraction(0)) + coefficient
        term = {index + shift: value * coefficient
                for index, value in b.items()}
        remainder = add(remainder, scale(term, -1))
    return quotient, remainder


def monomial(degree, coefficient=1):
    return {degree: Fraction(coefficient)}


D = {3: Fraction(1), 2: Fraction(3), 1: Fraction(3), 0: Fraction(1)}
L = {2: Fraction(1), 1: Fraction(1), 0: Fraction(-2)}
c = Fraction(7, 3)
C = [
    scale(L, c),
    scale({1: Fraction(1), 0: Fraction(-1)}, c),
    {0: c},
    {},
]
remainders = []
for index in range(3):
    quotient, remainder = divrem(mul(L, C[index]), D)
    assert add(mul(D, C[index + 1]), remainder) == mul(L, C[index])
    remainders.append(remainder)

assert remainders[0] == scale({2: -3, 1: -2, 0: 5}, c)
assert remainders[1] == scale({2: -3, 1: -6, 0: 1}, c)
assert remainders[2] == scale(L, c)

hankel = add(mul(C[1], C[1]), scale(mul(C[0], C[2]), -1))
assert hankel == scale({1: -3, 0: 3}, c * c)
assert max(hankel) == max(C[0]) - 1

J = scale({2: -11, 1: -12, 0: -5}, Fraction(1, 8))
_, remainder = divrem(mul(L, J), D)
assert remainder == monomial(2)

zero_C = [{degree: Fraction(0) for degree in []} for _ in range(4)]
assert all(not row for row in zero_C)
print("quotient-Hankel remainder control: exact replay passed")
