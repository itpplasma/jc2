from fractions import Fraction


def clean(poly):
    return {key: value for key, value in poly.items() if value}


def add(left, right):
    out = dict(left)
    for key, value in right.items():
        out[key] = out.get(key, Fraction(0)) + value
    return clean(out)


def scale(poly, scalar):
    return clean({key: scalar * value for key, value in poly.items()})


def mul(left, right):
    out = {}
    for (i, j), a in left.items():
        for (k, ell), b in right.items():
            key = (i + k, j + ell)
            out[key] = out.get(key, Fraction(0)) + a * b
    return clean(out)


def power(poly, exponent):
    out = {(0, 0): Fraction(1)}
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def derivative(poly, variable):
    out = {}
    for (i, j), value in poly.items():
        exponent = i if variable == 0 else j
        if exponent:
            key = (i - 1, j) if variable == 0 else (i, j - 1)
            out[key] = exponent * value
    return clean(out)


def euler(poly, weight):
    return clean({(i, j): (i - weight) * value
                  for (i, j), value in poly.items()})


def hatted_bracket(left, right, left_weight, right_weight):
    return add(mul(euler(left, left_weight), derivative(right, 1)),
               scale(mul(derivative(left, 1),
                         euler(right, right_weight)), -1))


def reciprocal(poly, normalization):
    out = {}
    for (i, j), value in poly.items():
        exponent = normalization - i - j
        assert exponent >= 0
        out[(exponent, j)] = out.get((exponent, j), Fraction(0)) + value
    return clean(out)


def monomial(i, j, value=1):
    return {(i, j): Fraction(value)}


def descends(poly, weight):
    for (i, j), value in poly.items():
        if value and j < max(weight - i, 0):
            return False
    return True


# Bilinearity reduces (1) to monomial pairs. Exhaust all small admissible
# weights and monomials, including vanishing Euler/derivative cases.
transform_cases = 0
for left_weight in range(1, 4):
    for right_weight in range(1, 4):
        for left_infinity_weight in range(1, 4):
            for right_infinity_weight in range(1, 4):
                left_normalization = left_weight + left_infinity_weight
                right_normalization = right_weight + right_infinity_weight
                bracket_normalization = (
                    left_normalization + right_normalization - 1
                )
                for i in range(left_normalization + 1):
                    for j in range(left_normalization - i + 1):
                        left = monomial(i, j, i + 2 * j + 1)
                        for k in range(right_normalization + 1):
                            for ell in range(right_normalization - k + 1):
                                right = monomial(k, ell, 2 * k - ell + 1)
                                zero_bracket = hatted_bracket(
                                    left, right, left_weight, right_weight
                                )
                                infinity_bracket = hatted_bracket(
                                    reciprocal(left, left_normalization),
                                    reciprocal(right, right_normalization),
                                    left_infinity_weight,
                                    right_infinity_weight,
                                )
                                transported = scale(
                                    reciprocal(zero_bracket,
                                               bracket_normalization),
                                    -1,
                                )
                                assert infinity_bracket == transported
                                transform_cases += 1


# Smallest nonlinear triangular Keller control.
u, v = 2, 4
ubar, vbar = 1, 2
total = u + v
A = add(monomial(0, 2), monomial(3, 0))
B = add(power(A, 2), monomial(3, 1))
E = hatted_bracket(A, B, u, v)
assert E == monomial(6, 0)
assert descends(A, u) and descends(B, v)

Ainf = reciprocal(A, u + ubar)
Binf = reciprocal(B, v + vbar)
assert Ainf == add(monomial(0, 0), monomial(1, 2))
assert Binf == add(power(Ainf, 2), monomial(2, 1))
Einf = hatted_bracket(Ainf, Binf, ubar, vbar)
assert Einf == monomial(2, 0, -1)

# Exact chain-rule row shear: Einf=-tau^(M+Mbar-1)E(1/tau,zeta/tau).
transported_E = scale(reciprocal(E, total + ubar + vbar - 1), -1)
assert Einf == transported_E

# The nonzero zero-chart resonant class at r=3.
# U=1, V=2w^2+w, G=w, Phi=2V-4G^2U=2w.
U = monomial(0, 0)
V = add(monomial(0, 2, 2), monomial(0, 1))
G = monomial(0, 1)
Phi = add(scale(V, 2), scale(mul(power(G, 2), U), -4))
assert Phi == monomial(0, 1, 2)
kernel = add(mul(G, derivative(Phi, 1)), scale(Phi, -1))
assert kernel == {}
assert Phi != {}  # every common-root tangent has Phi=0

# Individual zero terms demonstrate row shear/reordering at infinity.
assert reciprocal(monomial(3, 0), 3) == monomial(0, 0)
assert reciprocal(monomial(3, 2, 2), 6) == monomial(1, 2, 2)
assert reciprocal(monomial(3, 1), 6) == monomial(2, 1)

# Retained exceptional modes of (11): zero and a negative rational exponent.
# For G=w, Delta=1, b=4, r=5, Phi=w^(-1):
# G Phi'+(r-b)G'Phi=(-1+1)w^(-1)=0.
assert -1 + (5 - 4) == 0

print("two-ended first-defect transform: exact replay passed "
      f"({transform_cases} monomial transform cases)")
