#!/usr/bin/env python3
"""Independent exact polynomial-jet check for the cusp coefficient lemma.

This uses a small Fraction-valued bivariate-polynomial engine, not SymPy or
the author's Groebner checker. It samples jets satisfying the t^0/t^1
coefficient equations, expands the full Jacobian, and checks [t^2 w^0]J=0.
"""
from fractions import Fraction as F
import random


def clean(p):
    return {m: c for m, c in p.items() if c}


def add(p, q, scale=F(1)):
    out = dict(p)
    for m, c in q.items():
        out[m] = out.get(m, F(0)) + scale * c
    return clean(out)


def mul(p, q):
    out = {}
    for (i, j), a in p.items():
        for (k, ell), b in q.items():
            m = (i + k, j + ell)
            out[m] = out.get(m, F(0)) + a * b
    return clean(out)


def deriv(p, axis):
    out = {}
    for (i, j), c in p.items():
        exponent = (i, j)[axis]
        if exponent:
            m = (i - 1, j) if axis == 0 else (i, j - 1)
            out[m] = c * exponent
    return clean(out)


def from_w(coeffs, t_power):
    return {(t_power, j): c for j, c in enumerate(coeffs) if c}


def dw(a):
    return [F(j) * a[j] for j in range(1, len(a))]


def product_w(a, b):
    out = [F(0)] * max(0, len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def sum_w(*terms):
    n = max((len(a) for a, _ in terms), default=0)
    out = [F(0)] * n
    for a, factor in terms:
        for j, x in enumerate(a):
            out[j] += factor * x
    return out


def rand_w(rng, degree, zero_constant=False):
    out = [F(rng.randrange(-3, 4)) for _ in range(degree + 1)]
    if zero_constant:
        out[0] = F(0)
    return out


def jacobian(u, v):
    return add(mul(deriv(u, 0), deriv(v, 1)),
               mul(deriv(u, 1), deriv(v, 0)), F(-1))


def sample(rng, degree):
    # Solve the two low-t equations over Q: d=(3/2)wa; then solve
    # 4we=a*d' - a'*d + 6w^2*b by exact coefficient division.
    a = rand_w(rng, degree, zero_constant=True)
    b = rand_w(rng, degree)
    d = [F(0)] + [F(3, 2) * x for x in a]
    numerator = sum_w((product_w(a, dw(d)), F(1)),
                      (product_w(dw(a), d), F(-1)),
                      ([F(0), F(0)] + [F(6) * x for x in b], F(1)))
    assert not numerator or numerator[0] == 0
    e = [x / 4 for x in numerator[1:]]
    c = rand_w(rng, degree)
    h = rand_w(rng, degree)

    u = add({(0, 2): F(1)}, from_w(a, 1))
    u = add(add(u, from_w(b, 2)), from_w(c, 3))
    v = add({(0, 3): F(1)}, from_w(d, 1))
    v = add(add(v, from_w(e, 2)), from_w(h, 3))
    # Higher transverse layers are arbitrary and must not affect this test.
    for k in range(4, 8):
        u = add(u, from_w(rand_w(rng, degree), k))
        v = add(v, from_w(rand_w(rng, degree), k))
    return u, v


def low_t_residuals(j):
    return {m: c for m, c in j.items() if m[0] < 2}


def main():
    rng = random.Random(20260924)
    count = 0
    for degree in range(0, 9):
        for _ in range(40):
            u, v = sample(rng, degree)
            j = jacobian(u, v)
            assert not low_t_residuals(j), (degree, low_t_residuals(j))
            assert j.get((2, 0), F(0)) == 0, (degree, j.get((2, 0)))
            count += 1

    # Deliberate immersion control: low-t coefficients vanish but the
    # asserted cusp conclusion does not hold when the restriction is smooth.
    u = {(0, 1): F(1)}
    v = {(3, 0): F(1, 3)}
    j = jacobian(u, v)
    assert not low_t_residuals(j)
    assert j.get((2, 0), F(0)) == -1
    print(f"PASS: {count} exact rational cusp jets; immersion control gives -1")


if __name__ == "__main__":
    main()
