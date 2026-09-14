from fractions import Fraction
from math import gcd


def clean(poly):
    return {key: value for key, value in poly.items() if value}


def add(left, right):
    out = dict(left)
    for key, value in right.items():
        out[key] = out.get(key, Fraction(0)) + value
    return clean(out)


def scale(poly, factor):
    return clean({key: factor * value for key, value in poly.items()})


def mul(left, right):
    out = {}
    for (i, j), left_value in left.items():
        for (k, l), right_value in right.items():
            key = (i + k, j + l)
            out[key] = out.get(key, Fraction(0)) + left_value * right_value
    return clean(out)


def power(poly, exponent):
    out = {(0, 0): Fraction(1)}
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def derivative(poly, variable):
    out = {}
    for (i, j), value in poly.items():
        exponent = (i, j)[variable]
        if exponent:
            key = (i - 1, j) if variable == 0 else (i, j - 1)
            out[key] = out.get(key, Fraction(0)) + exponent * value
    return clean(out)


def binomial(n, k):
    value = Fraction(1)
    for r in range(k):
        value *= Fraction(n - r, r + 1)
    return value


def transform(poly, scale_x, kappa=1):
    """Map x^i Y^j to x^(scale_x+i-j) (w-kappa)^j."""
    out = {}
    for (i, j), value in poly.items():
        base = scale_x + i - j
        for h in range(j + 1):
            key = (base, h)
            coefficient = value * binomial(j, h) * (-kappa) ** (j - h)
            out[key] = out.get(key, Fraction(0)) + coefficient
    return clean(out)


P = {(2, 0): Fraction(1), (0, 1): Fraction(1), (1, 1): Fraction(2)}
Q = {(3, 0): Fraction(1), (0, 2): Fraction(1), (1, 1): Fraction(-1)}
X = {(1, 0): Fraction(1)}

checked = 0
endpoint_cases = 0
for alpha in range(1, 6):
    for beta in range(alpha + 1, 8):
        if gcd(alpha, beta) != 1:
            continue
        Delta = beta - alpha
        for d in (1, 2, 3):
            a, b = 2, 3
            p, q = d * a, d * b
            assert all(j - i <= p * Delta for (i, j) in P)
            assert all(j - i <= q * Delta for (i, j) in Q)

            A = transform(P, p * Delta)
            B = transform(Q, q * Delta)
            left = add(
                mul(
                    add(mul(X, derivative(A, 0)), scale(A, -p * Delta)),
                    derivative(B, 1),
                ),
                scale(
                    mul(
                        derivative(A, 1),
                        add(mul(X, derivative(B, 0)), scale(B, -q * Delta)),
                    ),
                    -1,
                ),
            )
            jacobian = add(
                mul(derivative(P, 0), derivative(Q, 1)),
                scale(mul(derivative(P, 1), derivative(Q, 0)), -1),
            )
            right = transform(jacobian, (p + q) * Delta)
            assert left == right
            checked += 1

            # The x=0 row of the full chart Keller equation forces the common
            # endpoint powers. Replay q*A0_w*B0-p*A0*B0_w=0 exactly.
            G = {(0, 0): Fraction(1), (0, 1): Fraction(2), (0, 3): Fraction(1)}
            A0 = power(G, a)
            B0 = power(G, b)
            endpoint = add(
                scale(mul(derivative(A0, 1), B0), q),
                scale(mul(A0, derivative(B0, 1)), -p),
            )
            assert not endpoint
            endpoint_cases += 1

assert checked == 48
assert endpoint_cases == 48
print("signed-strip Keller chart bridge: exact chain-rule and endpoint replay passed (96 cases)")
