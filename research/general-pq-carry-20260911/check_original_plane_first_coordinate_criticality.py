from fractions import Fraction
from math import gcd


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, Fraction(0)) + v
    return {k: v for k, v in out.items() if v}


def scale(a, c):
    return {k: v * c for k, v in a.items() if v * c}


def mul(a, b):
    out = {}
    for i, av in a.items():
        for j, bv in b.items():
            out[i + j] = out.get(i + j, Fraction(0)) + av * bv
    return {k: v for k, v in out.items() if v}


def power(a, n):
    out = {0: Fraction(1)}
    for _ in range(n):
        out = mul(out, a)
    return out


def degree(a):
    return max(a)


def divmod_poly(a, b):
    remainder = dict(a)
    quotient = {}
    db, lb = degree(b), b[degree(b)]
    while remainder and degree(remainder) >= db:
        dr, lr = degree(remainder), remainder[degree(remainder)]
        shift, coefficient = dr - db, lr / lb
        quotient[shift] = quotient.get(shift, Fraction(0)) + coefficient
        remainder = add(remainder, scale({k + shift: v for k, v in b.items()}, -coefficient))
    return quotient, remainder


def gcd_poly(a, b):
    while b:
        _, remainder = divmod_poly(a, b)
        a, b = b, remainder
    lead = a[degree(a)]
    return scale(a, 1 / lead)


def y_power(n, coefficient=1):
    return {n: Fraction(coefficient)}


cases = 0
for a in range(2, 8):
    for b in range(a + 1, 10):
        delta = b - a
        C = add(scale(y_power(2), a), y_power(0, a - 2))
        D = add(scale(y_power(2), b), y_power(0, b - 2))
        y2p1 = add(y_power(2), y_power(0, 1))
        first = scale(
            mul(
                mul(y_power(4 * a * delta + a - 2), power(C, 3 * a)),
                power(y2p1, a),
            ),
            (4 * a * delta) ** a,
        )
        for lam in (Fraction(1), Fraction(-2)):
            W = add(first, scale(power(D, 4 * a - 1), delta * lam ** a))
            assert degree(W) == 4 * a * delta + 9 * a - 2
            for factor in (y_power(1), C, D, y2p1):
                assert degree(gcd_poly(W, factor)) == 0
            cases += 1
        if gcd(a, b) == 1:
            assert a + delta == b

print(f"original-plane first-coordinate criticality: exact replay passed ({cases} cases)")
