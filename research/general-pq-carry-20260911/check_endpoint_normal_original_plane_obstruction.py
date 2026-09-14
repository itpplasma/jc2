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
    for (ix, iw), av in a.items():
        for (jx, jw), bv in b.items():
            key = (ix + jx, iw + jw)
            out[key] = out.get(key, Fraction(0)) + av * bv
    return {key: value for key, value in out.items() if value}


def dx(a):
    return {(ix - 1, iw): ix * value for (ix, iw), value in a.items()
            if ix and ix * value}


def dw(a):
    return {(ix, iw - 1): iw * value for (ix, iw), value in a.items()
            if iw and iw * value}


def power(a, exponent):
    out = {(0, 0): Fraction(1)}
    for _ in range(exponent):
        out = mul(out, a)
    return out


def mono(ix, iw, coefficient=1):
    return {(ix, iw): Fraction(coefficient)}


def substitute_marked(poly):
    """Return the polynomial after x=X and w=1+X*Y."""
    out = {}
    for (ix, iw), coefficient in poly.items():
        for j in range(iw + 1):
            key = (ix + iw - j, j)
            out[key] = out.get(key, Fraction(0)) + coefficient * Fraction(
                __import__("math").comb(iw, j))
    return {key: value for key, value in out.items() if value}


def scale_monomial(poly, x_shift, coefficient):
    return {(ix + x_shift, iw): coefficient * value
            for (ix, iw), value in poly.items()}


G = add(mono(0, 4), add(scale(mono(0, 1), -4), mono(0, 0, 3)))
K = add(G, mono(2, 0))
U = add(mono(0, 3), add(scale(mono(0, 2), -3),
                        add(scale(mono(0, 1), 3), mono(0, 0, -1))))
V = scale(mul(G, U), Fraction(3, 2))
A = add(power(K, 2), scale_monomial(U, 1, Fraction(1)))
B = add(power(K, 3), scale_monomial(V, 1, Fraction(1)))

E = add(
    mul(add(mul({(ix + 1, iw): value for (ix, iw), value in dx(A).items()},
                {(0, 0): Fraction(1)}), scale(A, -4)), dw(B)),
    scale(mul(dw(A), add(
        {(ix + 1, iw): value for (ix, iw), value in dx(B).items()},
        scale(B, -6))), -1),
)

# Build the compact factor on the right directly.
factor = add(mono(0, 1), mono(0, 0, -1))
u_plus = add(U, scale_monomial(K, 1, Fraction(2)))
rhs = scale(mul(mul(mul(mono(2, 0), power(factor, 5)),
                       add(mono(0, 1), mono(0, 0, 1))), u_plus), -9)
assert E == rhs
expected_x2 = scale(mul(power(factor, 8), add(mono(0, 1), mono(0, 0, 1))), -9)
expected_x2_w = {iw: value for (ix, iw), value in expected_x2.items()}
assert {iw: value for (ix, iw), value in E.items() if ix == 2} == expected_x2_w

# Verify the descended formulas and critical line with independent bivariate
# differentiation in (X,Y).
T = add(mono(0, 0, 1), add(mono(0, 2, 6),
        add(mono(1, 3, 4), mono(2, 4, 1))))
P = add(power(T, 2), mono(0, 3))
Q = add(power(T, 3), scale(mul(add(T, mono(0, 0, -1)), mono(0, 3)), Fraction(3, 2)))

def partial(poly, axis):
    out = {}
    for (i, j), value in poly.items():
        degree = i if axis == 0 else j
        if degree:
            key = (i - 1, j) if axis == 0 else (i, j - 1)
            out[key] = out.get(key, Fraction(0)) + degree * value
    return {key: value for key, value in out.items() if value}

jac = add(mul(partial(P, 0), partial(Q, 1)),
          scale(mul(partial(P, 1), partial(Q, 0)), -1))
expected_jac = scale(mul(mul(mono(0, 5), add(mono(1, 1), mono(0, 0, 2))),
                          add(scale(T, 2), mono(0, 3))), -9)
assert jac == expected_jac
assert P.get((0, 0), Fraction(0)) == 1
assert Q.get((0, 0), Fraction(0)) == 1
assert partial(P, 0).get((0, 0), Fraction(0)) == 0
assert partial(P, 1).get((0, 0), Fraction(0)) == 0
print("endpoint normal original-plane obstruction: exact replay passed")
