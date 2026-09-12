from fractions import Fraction


def clean(poly):
    return {key: value for key, value in poly.items() if value}


def add(left, right):
    out = dict(left)
    for key, value in right.items():
        out[key] = out.get(key, Fraction(0)) + value
    return clean(out)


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


def scale(poly, factor):
    return clean({key: factor * value for key, value in poly.items()})


def coefficient(poly, x_degree):
    return {j: value for (i, j), value in poly.items() if i == x_degree}


checked = 0
for alpha in range(1, 6):
    beta = alpha + 1
    d = 2
    a, b = 2, 3
    rho = Fraction(2)
    p, q = a * d, b * d

    # H=[w(w^alpha-1)]^d + rho*x*w^(d-1).
    K = {}
    K[(0, alpha + 1)] = Fraction(1)
    K[(0, 1)] = Fraction(-1)
    G = power(K, d)
    H = add(G, {(1, d - 1): rho})
    A = power(H, a)
    B = power(H, b)

    for i in range(a):
        row = coefficient(A, i)
        assert all(exponent >= d * (a - i) for exponent in row)
    for j in range(b):
        row = coefficient(B, j)
        assert all(exponent >= d * (b - j) for exponent in row)

    # The zero endpoint has nonzero roots xi^alpha=1 and lambda_xi=rho*xi^(d-1).
    # The marked root has lambda_0=0.
    assert rho != 0
    checked += 1

assert checked == 5

# A separate descended composition falsifies the stronger marked-row degree
# claim and the claimed rootwise gluing. Here alpha=1,beta=2,Delta=1,d=2.
# R=X^2Y^4-Y^2+rho*X*Y^2 gives H=W^4-W^2+rho*x*W^2.
rho = Fraction(2)
H = {(0, 4): Fraction(1), (0, 2): Fraction(-1), (1, 2): rho}
A = power(H, 2)
B = power(H, 3)
row_a = coefficient(A, 2)
assert max(row_a) == 4
assert max(row_a) > 4 - 2  # p*Delta-a=2; the row is not bounded by 2.
assert all(exponent >= 2 for exponent in row_a)

# At xi=1 and xi=-1, the simple-root face parameters are both rho*xi^2=rho,
# so they cannot equal one scalar times xi^(d-1)=xi for rho!=0.
assert rho * Fraction(1) ** 2 == rho
assert rho * Fraction(-1) ** 2 == rho
assert rho != -rho

print("chart-boundary rho countercontrol: exact replay passed (6 families)")
