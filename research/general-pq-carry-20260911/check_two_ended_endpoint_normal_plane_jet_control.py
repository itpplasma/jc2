from fractions import Fraction


def clean(poly):
    return {k: v for k, v in poly.items() if v}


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
        degree = (i, j)[variable]
        if degree:
            key = (i - 1, j) if variable == 0 else (i, j - 1)
            out[key] = out.get(key, Fraction(0)) + degree * value
    return clean(out)


def restrict(poly, variable, value=0):
    out = {}
    for (i, j), coefficient in poly.items():
        if (j if variable == 1 else i) == value:
            key = i if variable == 1 else j
            out[key] = out.get(key, Fraction(0)) + coefficient
    return clean(out)


def univariate_divides(divisor, dividend):
    remainder = dict(dividend)
    divisor_degree = max(divisor)
    divisor_lead = divisor[divisor_degree]
    while remainder and max(remainder) >= divisor_degree:
        degree = max(remainder) - divisor_degree
        factor = remainder[max(remainder)] / divisor_lead
        for exponent, coefficient in divisor.items():
            key = exponent + degree
            remainder[key] = remainder.get(key, Fraction(0)) - factor * coefficient
            if not remainder[key]:
                del remainder[key]
    return not remainder


def univariate_mul(left, right):
    out = {}
    for left_degree, left_value in left.items():
        for right_degree, right_value in right.items():
            degree = left_degree + right_degree
            out[degree] = out.get(degree, Fraction(0)) + left_value * right_value
    return clean(out)


def univariate_power(poly, exponent):
    out = {0: Fraction(1)}
    for _ in range(exponent):
        out = univariate_mul(out, poly)
    return out


def build(a, b, d):
    ell = a * d - 1
    h = (b - a) * d
    X, Y = {(1, 0): Fraction(1)}, {(0, 1): Fraction(1)}
    S = add(mul(power(X, d), power(Y, 2 * d)), power(Y, d))
    T = add(S, power(X, d))
    P0 = add(add(power(T, a), power(Y, ell)), X)
    P = add(P0, Y)
    Q = power(T, b)
    Q = add(Q, scale(mul(power(S, b - a), power(Y, ell)), Fraction(b, a)))
    Q = add(Q, scale(power(X, h + 1), Fraction(b, a * (h + 1))))
    Q = add(Q, scale(X, -1))
    Q = add(Q, scale(mul(power(X, h), Y), Fraction(b, a)))
    return ell, h, P0, P, Q


for a, b, d in ((2, 3, 4), (3, 4, 4)):
    ell, h, P0, P, Q = build(a, b, d)
    ad, bd = a * d, b * d
    jacobian = add(
        mul(derivative(P, 0), derivative(Q, 1)),
        scale(mul(derivative(P, 1), derivative(Q, 0)), -1),
    )
    assert restrict(jacobian, 1) == {0: Fraction(1)}
    expected_x0 = {
        0: Fraction(1),
        ad - 2: Fraction(ad - 1),
        ad - 1: Fraction(ad),
        bd - 2: Fraction(b, a) * (bd - 1),
        bd - 1: Fraction(bd),
    }
    assert restrict(jacobian, 0) == clean(expected_x0)

    zero_endpoint = {d: Fraction(1), 2 * d: Fraction(1)}
    assert not univariate_divides(
        univariate_power(zero_endpoint, a - 1), {ell: Fraction(1)}
    )
    U = {ell: Fraction(1)}
    V = scale(univariate_mul(univariate_power(zero_endpoint, b - a), U), Fraction(b, a))
    assert add(scale(V, a), scale(univariate_mul(univariate_power(zero_endpoint, b - a), U), -b)) == {}

    # The uncorrected first coordinate retains the critical line obstruction.
    assert restrict(derivative(P0, 1), 1) == {}

print("two-ended endpoint-normal plane-jet control: exact replay passed")
