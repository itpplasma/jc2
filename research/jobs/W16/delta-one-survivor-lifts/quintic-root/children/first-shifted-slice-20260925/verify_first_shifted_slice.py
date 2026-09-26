#!/usr/bin/env python3
"""Independent sparse-polynomial checks for the first shifted slice."""

from itertools import product


def bp_add(*polys):
    out = {}
    for poly in polys:
        for mon, c in poly.items():
            out[mon] = out.get(mon, 0) + c
    return {m: c for m, c in out.items() if c}


def bp_scale(poly, c):
    return {m: c * a for m, a in poly.items() if c * a}


def bp_mul(a, b):
    out = {}
    for (ta, sa), ca in a.items():
        for (tb, sb), cb in b.items():
            mon = (ta + tb, sa + sb)
            out[mon] = out.get(mon, 0) + ca * cb
    return {m: c for m, c in out.items() if c}


def bp_ds(poly):
    return {(t, s - 1): c * s for (t, s), c in poly.items() if s}


def bp_dt(poly):
    return {(t - 1, s): c * t for (t, s), c in poly.items() if t}


def bp_tcoeff(poly, degree):
    return {s: c for (t, s), c in poly.items() if t == degree}


def sp_add(*polys):
    out = {}
    for poly in polys:
        for s, c in poly.items():
            out[s] = out.get(s, 0) + c
    return {s: c for s, c in out.items() if c}


def sp_scale(poly, c):
    return {s: c * a for s, a in poly.items() if c * a}


def sp_mul(a, b):
    out = {}
    for i, ca in a.items():
        for j, cb in b.items():
            out[i + j] = out.get(i + j, 0) + ca * cb
    return {s: c for s, c in out.items() if c}


def sp_ds(poly):
    return {s - 1: c * s for s, c in poly.items() if s}


def sp_equal(a, b):
    return {s: c for s, c in a.items() if c} == {s: c for s, c in b.items() if c}


def fixture_coefficients(d, count):
    return [
        {0: ((11 * i + 3 * d) % 7) - 3,
         1: ((5 * i + d) % 5) - 2,
         2: ((3 * i + 2 * d) % 3) - 1}
        for i in range(count)
    ]


def as_bivariate(coeffs):
    return {(i, s): c for i, poly in enumerate(coeffs) for s, c in poly.items() if c}


def convolution_row(coeffs, degree, power):
    out = {}
    for ids in product(range(degree + 1), repeat=power):
        if sum(ids) != degree:
            continue
        term = {0: 1}
        for i in ids:
            term = sp_mul(term, coeffs[i])
        out = sp_add(out, term)
    return out


def check(d):
    p, q, w, D, lam = 2 * d, 3 * d, d + 2, 5 * d - 2, 3
    a = fixture_coefficients(p, p + 1)
    b = fixture_coefficients(q, q + 1)
    P, Q = as_bivariate(a), as_bivariate(b)

    Q2 = bp_mul(Q, Q)
    P3 = bp_mul(bp_mul(P, P), P)
    W = bp_add(Q2, bp_scale(P3, -lam))

    # R_D in original t coefficients and in shifted z coefficients.
    r_t = sp_add(convolution_row(b, w, 2),
                 sp_scale(convolution_row(a, w, 3), -lam))
    A = [a[p - i] for i in range(p + 1)]
    B = [b[q - i] for i in range(q + 1)]
    r_z = {}
    for i in range(D + 1):
        j = D - i
        if i < len(B) and j < len(B):
            r_z = sp_add(r_z, sp_mul(B[i], B[j]))
    for i in range(D + 1):
        for j in range(D - i + 1):
            k = D - i - j
            if i < len(A) and j < len(A) and k < len(A):
                r_z = sp_add(r_z, sp_scale(sp_mul(sp_mul(A[i], A[j]), A[k]), -lam))
    if not sp_equal(r_t, r_z) or not sp_equal(r_t, bp_tcoeff(W, w)):
        raise AssertionError(f"R_D index/convolution mismatch at d={d}")

    # The full polynomial identity J(P,W)=2QJ(P,Q).
    Jpq = bp_add(bp_mul(bp_ds(P), bp_dt(Q)), bp_scale(bp_mul(bp_dt(P), bp_ds(Q)), -1))
    Jpw = bp_add(bp_mul(bp_ds(P), bp_dt(W)), bp_scale(bp_mul(bp_dt(P), bp_ds(W)), -1))
    if Jpw != bp_scale(bp_mul(Q, Jpq), 2):
        raise AssertionError(f"Jacobian product identity failed at d={d}")

    # Truncate W at t^w as the target array requires, then compare its t^w
    # Jacobian coefficient with the shifted-array E_(p-1) convolution.
    Wlow = {(t, s): c for (t, s), c in W.items() if t <= w}
    Jlow = bp_add(bp_mul(bp_ds(P), bp_dt(Wlow)),
                  bp_scale(bp_mul(bp_dt(P), bp_ds(Wlow)), -1))
    g = [bp_tcoeff(Wlow, j) for j in range(w + 1)]
    G = [g[w - j] for j in range(w + 1)]
    e_t = bp_tcoeff(Jlow, w)
    e_z = {}
    for i in range(p):
        j = p - 1 - i
        if j > w:
            continue
        ai, gj = A[i], G[j]
        term1 = sp_scale(sp_mul(sp_ds(ai), gj), w - j)
        term2 = sp_scale(sp_mul(ai, sp_ds(gj)), -(p - i))
        e_z = sp_add(e_z, term1, term2)
    if not sp_equal(e_t, e_z):
        raise AssertionError(f"E_(p-1) index/convolution mismatch at d={d}")


for degree in (6, 8, 10):
    check(degree)
print("PASS: exact raw-convolution checks for R_D, E_(p-1), and the Jacobian product identity; d=6,8,10")
