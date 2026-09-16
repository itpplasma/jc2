#!/usr/bin/env python3
"""Exact checks for R12-03 Newton-face operator and resonance theorem.

No floating point. These are regression checks for the written universal
identities in 06-newton-face-operator-and-transgression.md; finite tests are
not the universal proof.
"""
import math
import random
import sympy as sp

x, y, z = sp.symbols("x y z")
rng = random.Random(1203)
PASS = 0


def ok(cond, msg):
    global PASS
    if not cond:
        raise AssertionError(msg)
    PASS += 1


def poly(coeffs):
    return sp.expand(sum(sp.Integer(c) * z**q for q, c in enumerate(coeffs)))


def L_op(rho, h, r, s, i, j, p, f):
    W0 = rho * r - h * s
    v = rho * i - h * j
    return sp.expand(
        W0 * z * p * sp.diff(f, z)
        + (r * j - s * i) * p * f
        - v * z * sp.diff(p, z) * f
    )


# Direct Jacobian formula on a deterministic grid.
for rho in range(2, 7):
    for h in range(1, rho):
        if math.gcd(rho, h) != 1:
            continue
        for _ in range(18):
            r = rng.randint(1, 5)
            s = rng.randint(0, 4)
            if rho * r - h * s <= 0:
                continue
            i = rng.randint(0, 5)
            j = rng.randint(0, 5)
            d = rng.randint(1, 4)
            pc = [rng.randint(-3, 3) for _ in range(d)] + [
                rng.choice([-3, -2, -1, 1, 2, 3])
            ]
            e = rng.randint(0, 4)
            fc = [rng.randint(-3, 3) for _ in range(e)] + [
                rng.choice([-2, -1, 1, 2])
            ]
            p = poly(pc)
            f = poly(fc)
            Z = x**h * y**rho
            F = x**r * y**s * p.subs(z, Z)
            G = x**i * y**j * f.subs(z, Z)
            lhs = sp.expand(
                sp.diff(F, x) * sp.diff(G, y) - sp.diff(F, y) * sp.diff(G, x)
            )
            rhs = sp.expand(
                x ** (r + i - 1)
                * y ** (s + j - 1)
                * L_op(rho, h, r, s, i, j, p, f).subs(z, Z)
            )
            ok(sp.expand(lhs - rhs) == 0, ("P1", rho, h, r, s, i, j, p, f))

# Leading pivot, determinant formula, covariance, at-most-one resonance.
for _ in range(420):
    rho = rng.randint(2, 9)
    h = rng.randint(1, rho - 1)
    if math.gcd(rho, h) != 1:
        continue
    r = rng.randint(1, 8)
    s = rng.randint(0, 6)
    W0 = rho * r - h * s
    if W0 <= 0:
        continue
    i = rng.randint(0, 8)
    j = rng.randint(0, 8)
    d = rng.randint(1, 6)
    u = rng.choice([-5, -3, -2, -1, 1, 2, 3, 5])
    p = poly([rng.randint(-4, 4) for _ in range(d)] + [u])
    k = rng.randint(0, 10)
    Lop = sp.Poly(L_op(rho, h, r, s, i, j, p, z**k), z)
    top = Lop.coeff_monomial(z ** (k + d))
    v = rho * i - h * j
    sigma = W0 * k + (r * j - s * i) - v * d
    Rtop = r + h * d
    Stop = s + rho * d
    sigma_det = Rtop * (j + rho * k) - Stop * (i + h * k)
    ok(top == u * sigma, ("P2", top, u * sigma))
    ok(sigma == sigma_det, ("P3", sigma, sigma_det))

    ell = rng.randint(0, 5)
    f = poly([rng.randint(-3, 3) for _ in range(rng.randint(1, 5))])
    lhs = L_op(rho, h, r, s, i, j, p, z**ell * f)
    rhs = sp.expand(
        z**ell * L_op(rho, h, r, s, i + h * ell, j + rho * ell, p, f)
    )
    ok(sp.expand(lhs - rhs) == 0, ("P4", rho, h, r, s, i, j, ell))

    zeros = []
    for q in range(18):
        if W0 * q + (r * j - s * i) - v * d == 0:
            zeros.append(q)
    ok(len(zeros) <= 1, ("unique resonance", zeros))


def split_high(rho, h, r, s, i, j, p, H):
    """Return f,rem with H=L(f)+rem, deg rem<deg p, absent resonance."""
    d = sp.degree(p, z)
    u = sp.LC(sp.Poly(p, z))
    f = sp.Integer(0)
    rem = sp.expand(H)
    while rem != 0 and sp.degree(rem, z) >= d:
        N = sp.degree(rem, z)
        k = N - d
        W0 = rho * r - h * s
        v = rho * i - h * j
        sigma = W0 * k + (r * j - s * i) - v * d
        if sigma == 0:
            return None
        coeff = sp.LC(sp.Poly(rem, z))
        term = sp.cancel(coeff / (u * sigma)) * z**k
        f = sp.expand(f + term)
        rem = sp.expand(rem - L_op(rho, h, r, s, i, j, p, term))
    return sp.expand(f), sp.expand(rem)


# Exact split division in nonresonant sectors.
split_done = 0
for _ in range(300):
    rho, h = rng.choice([(2, 1), (3, 1), (3, 2), (4, 1), (5, 2), (5, 3), (7, 2)])
    r = rng.randint(1, 6)
    s = rng.randint(0, 4)
    if rho * r - h * s <= 0:
        continue
    i = rng.randint(0, 5)
    j = rng.randint(0, 5)
    d = rng.randint(1, 5)
    u = rng.choice([-3, -2, -1, 1, 2, 3])
    p = poly([rng.randint(-3, 3) for _ in range(d)] + [u])
    Hd = rng.randint(d, d + 7)
    H = poly([rng.randint(-4, 4) for _ in range(Hd)] + [rng.choice([-3, -1, 1, 3])])
    ans = split_high(rho, h, r, s, i, j, p, H)
    if ans is None:
        continue
    f, rem = ans
    ok(sp.expand(H - L_op(rho, h, r, s, i, j, p, f) - rem) == 0, "split identity")
    ok(rem == 0 or sp.degree(rem, z) < d, "split remainder degree")
    split_done += 1
ok(split_done > 80, ("enough split controls", split_done))

# Type-control for the bounded raw rectangle: powers of a marked Q escape it.
for U in range(1, 6):
    for V in range(1, 6):
        for kpow in range(2, 8):
            ok(kpow * U > U and kpow * V > V, ("P5", U, V, kpow))

print(f"PASS {PASS}")
