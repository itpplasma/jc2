from fractions import Fraction
from math import gcd


def add(a, b):
    out = dict(a)
    for key, value in b.items():
        out[key] = out.get(key, Fraction(0)) + value
    return {key: value for key, value in out.items() if value}


def scale(a, c):
    return {key: value * c for key, value in a.items() if value * c}


def mul(a, b):
    out = {}
    for (ix, iw), av in a.items():
        for (jx, jw), bv in b.items():
            key = (ix + jx, iw + jw)
            out[key] = out.get(key, Fraction(0)) + av * bv
    return {key: value for key, value in out.items() if value}


def power(a, exponent):
    out = {(0, 0): Fraction(1)}
    for _ in range(exponent):
        out = mul(out, a)
    return out


def dx(a):
    return {(ix - 1, iw): ix * value for (ix, iw), value in a.items()
            if ix and ix * value}


def dw(a):
    return {(ix, iw - 1): iw * value for (ix, iw), value in a.items()
            if iw and iw * value}


def euler_x(a, weight):
    return {(ix, iw): (ix - weight) * value
            for (ix, iw), value in a.items()
            if (ix - weight) * value}


def hatted_bracket(a, b, u, v):
    return add(mul(euler_x(a, u), dw(b)),
               scale(mul(dw(a), euler_x(b, v)), -1))


def monomial(ix, iw, coefficient=1):
    return {(ix, iw): Fraction(coefficient)}


def row(poly, ix):
    return {(iw): value for (j, iw), value in poly.items() if j == ix}


cases = 0
for beta in range(2, 7):
    for alpha in range(1, beta):
        if gcd(alpha, beta) != 1:
            continue
        delta = beta - alpha
        for a in range(1, 4):
            for b in range(a + 1, 5):
                if gcd(a, b) != 1:
                    continue
                d = 2
                p, q = a * d, b * d
                u, v, m, n, total = p * delta, q * delta, p * delta + 1, q * delta - 1, (p + q) * delta
                K = add(monomial(0, beta), add(monomial(2, beta - 2), monomial(0, delta)))
                alpha_part = add(monomial(0, beta), monomial(2, beta - 2))
                for lam, mu in ((Fraction(1), Fraction(1)), (Fraction(2), Fraction(1, 2))):
                    A = add(power(K, p), scale(monomial(m, 0), lam))
                    B = add(power(K, q), scale(monomial(n, 1), mu))
                    actual = hatted_bracket(A, B, u, v)
                    expected = add(
                        scale(mul(monomial(m, 0), mul(power(K, q - 1), dw(K))), lam * q),
                        add(
                            scale(mul(monomial(n, 0), mul(power(K, p - 1), alpha_part)), mu * p * alpha),
                            scale(monomial(total, 0), lam * mu),
                        ),
                    )
                    assert actual == expected

                    scalar = {}
                    for (ix, iw), av in A.items():
                        for (jx, jw), bv in B.items():
                            if ix + jx == total:
                                scalar[iw + jw] = scalar.get(iw + jw, Fraction(0)) + (ix - u) * av * bv
                    assert {key: value for key, value in scalar.items() if value} == {1: lam * mu}
                    assert all(ix >= m for ix, _ in actual)
                    cases += 1

                if (q - p) * delta == 2:
                    assert n == m
                    assert row(actual, m)


for h in range(2, 6):
    for k in range(2, 5):
        u, v = h, h * k
        A = add(monomial(0, h), monomial(h + 1, 0))
        B = add(power(A, k), monomial(v - 1, 1))
        assert hatted_bracket(A, B, u, v) == monomial(h * (k + 1), 0)

# The k=4 member is a genuine Keller automorphism control for the rank-zero
# tangent claim: its first zero-chart tail is non-tangent, although the full
# bracket is the scalar monomial X^10.
h, k = 2, 4
u, v = h, h * k
G = monomial(0, 1)
A = add(power(G, h), monomial(h + 1, 0))
B = add(power(A, k), monomial(v - 1, 1))
U = row(A, h + 1)
V = row(B, h + 1)
assert U == {0: Fraction(1)}
assert V == {6: Fraction(4)}
g_power_u = row(mul(power(G, v - u),
                    {(0, iw): value for iw, value in U.items()}), 0)
assert add(scale(V, h), scale(g_power_u, -v)) == {}
assert hatted_bracket(A, B, u, v) == monomial(h * (k + 1), 0)
rank_zero_keller = 1


quadratic_cases = 0
for a, b, delta, r in ((2, 5, 1, 3), (3, 7, 2, 5),
                       (2, 4, 3, 2), (4, 9, 1, 6)):
    d = b - a
    G = add(monomial(0, 0), add(monomial(0, 1), monomial(0, 3)))
    U = add(monomial(0, 0, 3), add(monomial(0, 1, 2), monomial(0, 2)))
    V = scale(mul(power(G, d), U), Fraction(b, a))
    A = add(power(G, a), mul(monomial(r, 0), U))
    B = add(power(G, b), mul(monomial(r, 0), V))
    actual = row(hatted_bracket(A, B, a * delta, b * delta), 2 * r)
    predicted = scale(
        mul(power(G, d - 1), add(
            scale(mul(mul(G, U), dw(U)), delta),
            scale(mul(dw(G), power(U, 2)), r - a * delta),
        )),
        Fraction(b * d, a),
    )
    predicted_w = {iw: value for (_, iw), value in predicted.items()}
    assert actual == predicted_w
    quadratic_cases += 1

a, b, delta = 3, 7, 2
G = add(monomial(0, 0), add(monomial(0, 1), monomial(0, 2)))
U = monomial(0, 0)
r = a * delta
V = scale(power(G, b - a), Fraction(b, a))
A = add(power(G, a), mul(monomial(r, 0), U))
B = add(power(G, b), mul(monomial(r, 0), V))
assert hatted_bracket(A, B, a * delta, b * delta) == {}

print(f"first nonscalar hatted controls: exact replay passed ({cases} family cases; {quadratic_cases} rank-zero quadratic cases; {rank_zero_keller} rank-zero Keller control)")
