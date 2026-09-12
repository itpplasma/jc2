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


def power(a, exponent):
    out = {0: Fraction(1)}
    for _ in range(exponent):
        out = mul(out, a)
    return out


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


H = {2: Fraction(1)}
g = {1: Fraction(-4), 0: Fraction(3)}
G = add(power(H, 2), g)
factor = {1: Fraction(1), 0: Fraction(-1)}
U = power(factor, 3)
V = scale(mul(G, U), Fraction(3, 2))

assert add(scale(V, 2), scale(mul(G, U), -3)) == {}
quotient, remainder = divrem(U, power(G, 1))
assert quotient == {}
assert remainder == U

u_quotient, u_remainder = divrem(U, H)
assert u_quotient == {1: Fraction(1), 0: Fraction(-3)}
assert u_remainder == {1: Fraction(3), 0: Fraction(-1)}

_, v_factor_remainder = divrem(V, power(factor, 5))
assert v_factor_remainder == {}

delta_fractional = V
assert delta_fractional == scale(mul(G, U), Fraction(3, 2))
print("endpoint transverse normal discriminator: exact replay passed")
