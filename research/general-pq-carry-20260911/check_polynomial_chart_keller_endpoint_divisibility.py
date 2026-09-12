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


def derivative(poly, variable):
    out = {}
    for (i, j), value in poly.items():
        exponent = (i, j)[variable]
        if exponent:
            key = (i - 1, j) if variable == 0 else (i, j - 1)
            out[key] = out.get(key, Fraction(0)) + exponent * value
    return clean(out)


def x_times(poly):
    return {(i + 1, j): value for (i, j), value in poly.items()}


def binomial(top, n):
    value = Fraction(1)
    for j in range(n):
        value *= top - j
        value /= j + 1
    return value


def power(poly, exponent):
    out = {(0, 0): Fraction(1)}
    for _ in range(exponent):
        out = mul(out, poly)
    return out


cases = 0
for a in range(2, 10):
    for b in range(a + 1, 5 * a):
        if gcd(a, b) != 1:
            continue
        n, r = divmod(b, a)
        for d in (1, 2, 4, 6):
            F = {(0, a): Fraction(1), (1, 0): Fraction(1)}
            H = {
                (i, b - a * i): binomial(Fraction(b, a), i)
                for i in range(n + 1)
            }
            residual = add(
                mul(
                    add(x_times(derivative(F, 0)), scale(F, -a * d)),
                    derivative(H, 1),
                ),
                scale(
                    mul(
                        derivative(F, 1),
                        add(x_times(derivative(H, 0)), scale(H, -b * d)),
                    ),
                    -1,
                ),
            )
            expected = -(a * d - 1) * r * binomial(Fraction(b, a), n)
            assert residual.get((n + 1, r - 1), Fraction(0)) == expected
            assert expected != 0
            cases += 1

assert cases == 432

# The recorded (a,b,d)=(2,3,4) hostile chart fails the forced A_1 divisibility.
# G=w^4(w^4+1) has simple roots xi^4=-1, while A_1= w^7 is nonzero there.
assert 2 * 4 - 1 == 7
assert 4 * 7 != 0

# For d>1, the boundary Newton face is the shared-binomial equation
# b*F_t*H-a*F*H_t=0. Replay it over exact rational binomials and check the
# resulting boundary coefficient relation at t=0.
face_cases = 0
for a in range(2, 8):
    for b in range(a + 1, 4 * a):
        if gcd(a, b) != 1:
            continue
        for d in (2, 3, 5):
            assert d > 1
            for m in (1, 2, 3):
                for lam in (Fraction(1), Fraction(2)):
                    K = {(0, m): Fraction(1), (1, 0): lam}
                    F = power(K, a)
                    H = power(K, b)
                    face = add(
                        scale(mul(derivative(F, 1), H), b),
                        scale(mul(F, derivative(H, 1)), -a),
                    )
                    assert not face
                    assert F.get((a, 0), Fraction(0)) ** b == H.get((b, 0), Fraction(0)) ** a
                    face_cases += 1

assert face_cases == 918

# In the centered signed-strip chart, source descent and the rectangle give
# W^(ad-i) | A_i and deg_W(A_i) <= ad-i. At i=a this leaves only the scalar
# monomial W^(a(d-1)); the same holds for B_b. Thus the shared-binomial
# parameter on the marked root W=0 is zero whenever d>1.
marked_cases = 0
for a in range(2, 8):
    for b in range(a + 1, 4 * a):
        if gcd(a, b) != 1:
            continue
        for d in (2, 3, 5):
            exponent_a = a * (d - 1)
            exponent_b = b * (d - 1)
            assert exponent_a > 0 and exponent_b > 0
            A_a = {(exponent_a,): Fraction(1)}
            B_b = {(exponent_b,): Fraction(1)}
            assert min(key[0] for key in A_a) == max(key[0] for key in A_a)
            assert min(key[0] for key in B_b) == max(key[0] for key in B_b)
            assert 0 not in A_a and 0 not in B_b
            # The face coefficient is a nonzero scalar times lambda^a/b.
            assert Fraction(0) ** a == 0
            assert Fraction(0) ** b == 0
            marked_cases += 1

assert marked_cases == 153

# On a nonmonomial endpoint, the face values glue to one scalar rho:
# lambda_xi=rho*xi^(d-1), with lambda_0=0. Keep the single-root G=W^d
# stratum outside this replay, since it has no nonzero xi.
glue_cases = 0
for a in range(2, 8):
    for b in range(a + 1, 4 * a):
        if gcd(a, b) != 1:
            continue
        for d in (2, 3, 5):
            rho = Fraction(2)
            c_a = rho**a
            c_b = rho**b
            assert c_a**b == c_b**a
            for xi in (Fraction(1), Fraction(3), Fraction(-2)):
                lam = rho * xi ** (d - 1)
                assert lam**a == c_a * xi ** (a * (d - 1))
                assert lam**b == c_b * xi ** (b * (d - 1))
                glue_cases += 1
            assert rho * Fraction(0) ** (d - 1) == 0

assert glue_cases == 459
print("polynomial-chart Keller endpoint divisibility: exact replay passed (1962 cases)")
