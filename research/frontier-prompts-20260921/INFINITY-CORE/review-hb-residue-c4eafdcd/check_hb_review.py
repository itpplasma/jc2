#!/usr/bin/env python3
"""Independent finite replay of the algebraic controls in the HB audit.

This is not a source-realization or Keller-map verifier.  It checks the
polynomial identity for Psi_(m,kappa), finite polynomial residue loss, and
the concrete overlapping-cycle Artin relation used in the review.
"""

from math import gcd

import sympy as sp


u, v, t, s, y = sp.symbols("u v t s y")
checks = 0


def ok(condition, label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def power(p, n):
    if n < 0:
        return power(inverse(p), -n)
    out = tuple(range(len(p)))
    for _ in range(n):
        out = compose(p, out)
    return out


def cycle(n, support):
    p = list(range(n))
    for a, b in zip(support, support[1:] + support[:1]):
        p[a] = b
    return tuple(p)


def residue_loss(h):
    """Sum finite fibre multiplicity losses for a polynomial h(s)."""
    d = sp.degree(h, s)
    dh = sp.diff(h, s)
    # Roots of h' encode all finite critical fibres; explicit fibres are
    # enough for these test families.
    crit_values = set()
    for root in sp.solve(dh, s):
        crit_values.add(sp.simplify(h.subs(s, root)))
    loss = 0
    for value in crit_values:
        loss += sp.degree(sp.gcd(sp.Poly(h - value, s), sp.Poly(dh, s)), s)
    return d, sp.simplify(loss)


for m in range(2, 7):
    for kappa in range(1, 6):
        H = sum(
            sp.binomial(kappa, ell)
            * u ** (kappa - ell)
            * v ** (m * ell + 1)
            / sp.Integer(m * ell + 1)
            for ell in range(kappa + 1)
        )
        ok(sp.expand(sp.diff(H, v) - (u + v**m) ** kappa) == 0,
           ("Psi-Jacobian", m, kappa))
        C = sp.integrate((s**m - 1) ** kappa, (s, 0, 1))
        ok(C != 0, ("Psi-nonzero-discriminant-scale", m, kappa))
        ok(sp.expand(H.subs({u: -t**m, v: t}) - C * t ** (m * kappa + 1)) == 0,
           ("Psi-discriminant", m, kappa))
        degree = sp.degree(H, v)
        alpha = kappa + 1
        retained = degree - alpha
        ok(gcd(m, degree) == 1, ("Psi-birational-parametrization", m, kappa))
        ok(retained == (m - 1) * kappa, ("Psi-retained", m, kappa))
        ok(m * kappa - degree + 1 == 0, ("Psi-B-zero", m, kappa))


for h in (s**d for d in range(1, 8)):
    degree, loss = residue_loss(h)
    ok(loss == degree - 1, ("finite-residue-loss", h))

h = (s**2 - 1) ** 2
degree, loss = residue_loss(h)
ok(loss == degree - 1, "finite-residue-loss-double-fibre")
ok(loss + (degree - 1) == 2 * degree - 2,
   "projective-RH-infinity-counted-once")


for e in range(2, 10):
    n = 2 * e - 1
    a = cycle(n, list(range(e)))
    b = cycle(n, list(range(e - 1, n)))
    ab = compose(a, b)
    for q in range(3, 80, 2):
        h = (q - 1) // 2
        relation = compose(compose(power(ab, h), a), power(ab, -h)) == b
        ok(relation == (q % n == 0), ("Artin-divisibility", e, q))


print(f"PASS_REVIEW_CONTROLS checks={checks}")
