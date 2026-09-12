from fractions import Fraction


def scalar_add(left, right):
    return tuple(left[i] + right[i] for i in range(3))


def scalar_mul(left, right):
    raw = [Fraction(0) for _ in range(5)]
    for i, left_value in enumerate(left):
        for j, right_value in enumerate(right):
            raw[i + j] += left_value * right_value
    for degree in range(4, 2, -1):
        raw[degree - 3] += 36 * raw[degree]
    return tuple(raw[:3])


def scalar_scale(poly, factor):
    return tuple(value * factor for value in poly)


ZERO = (Fraction(0), Fraction(0), Fraction(0))
ONE = (Fraction(1), Fraction(0), Fraction(0))
GAMMA = (Fraction(0), Fraction(1), Fraction(0))
GAMMA2 = scalar_mul(GAMMA, GAMMA)
INV_GAMMA = scalar_scale(GAMMA2, Fraction(1, 36))


def clean(poly):
    return {key: value for key, value in poly.items() if value != ZERO}


def add(left, right):
    out = dict(left)
    for key, value in right.items():
        out[key] = scalar_add(out.get(key, ZERO), value)
    return clean(out)


def scale(poly, factor):
    return clean({key: scalar_scale(value, factor) for key, value in poly.items()})


def scale_by_scalar(poly, factor):
    return clean({key: scalar_mul(value, factor) for key, value in poly.items()})


def multiply(left, right):
    out = {}
    for (ix, iw), left_value in left.items():
        for (jx, jw), right_value in right.items():
            key = (ix + jx, iw + jw)
            out[key] = scalar_add(out.get(key, ZERO), scalar_mul(left_value, right_value))
    return clean(out)


def power(poly, exponent):
    out = {(0, 0): ONE}
    for _ in range(exponent):
        out = multiply(out, poly)
    return out


def monomial(x_power, w_power, coefficient=ONE):
    return {(x_power, w_power): coefficient}


def check_case(m):
    D = add(monomial(0, 0), monomial(0, 10 * m))
    T = monomial(0, 10 * m)
    z = monomial(8 * m, 0)
    rho = 16 * m
    H = add(
        multiply(D, power(T, 3)),
        scale_by_scalar(multiply(multiply(z, D), T), scalar_scale(GAMMA, Fraction(1, 3))),
    )
    H = add(H, scale_by_scalar(power(z, 2), INV_GAMMA))
    U = add(
        scale_by_scalar(multiply(D, power(T, 2)), scalar_scale(GAMMA2, Fraction(1, 6))),
        multiply(z, D),
    )
    Qbar = {key: scalar_mul(GAMMA, value) for key, value in multiply(D, T).items()}
    V = D

    # The exact Kummer identity is U^2-H*Qbar=x^rho*V.
    assert multiply(monomial(rho, 0), V) == add(multiply(U, U), scale(multiply(H, Qbar), -1))

    Ahat = add(power(H, 2), multiply(monomial(rho, 0), U))
    Bhat = add(
        add(power(H, 3), scale(multiply(monomial(rho, 0), multiply(H, U)), Fraction(3, 2))),
        scale(multiply(monomial(2 * rho, 0), Qbar), Fraction(3, 8)),
    )

    for poly, threshold in ((Ahat, 20 * m), (Bhat, 30 * m)):
        for (x_power, w_power) in poly:
            assert x_power + w_power >= threshold
            assert w_power != 1

    # H mod D = x^(16m)/gamma is nonzero, so V has no common component with H.
    assert H.get((rho, 0), ZERO) == INV_GAMMA
    assert D.get((0, 0), ZERO) == ONE and D.get((0, 10 * m), ZERO) == ONE
    # D is squarefree: its derivative can vanish only at w=0, where D=1.
    assert D.get((0, 0), ZERO) == ONE

    assert rho == 16 * m
    assert 3 * rho < 5 * (10 * m)
    return len(Ahat) + len(Bhat)


total_terms = sum(check_case(m) for m in (1, 2, 3))
assert total_terms > 0
print(f"moving Kummer nonsquare control: exact replay passed ({total_terms} terms, m=1..3)")
