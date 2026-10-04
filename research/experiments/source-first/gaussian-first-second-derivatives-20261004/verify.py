#!/usr/bin/env python3
"""Exact controls only; all-source/distributional claims need the written proof."""

import sympy as sp

z, t, p, q = sp.symbols("z t p q", nonzero=True)
x, y = sp.symbols("x y")
radius = sp.symbols("radius", positive=True)
lam = sp.symbols("lambda", positive=True)
checks = 0


def equal(left, right):
    global checks
    assert sp.simplify(left - right) == 0
    checks += 1


def jac(f, g, xx, yy):
    return sp.diff(f, xx)*sp.diff(g, yy)-sp.diff(f, yy)*sp.diff(g, xx)


for e in (2, 3, 4, 7):
    P, Q = z**e, t/(e*z**(e-1))
    equal(jac(P, Q, z, t), 1)

    def dp(f):
        return sp.diff(Q, t)*sp.diff(f, z)-sp.diff(Q, z)*sp.diff(f, t)

    def dq(f):
        return -sp.diff(P, t)*sp.diff(f, z)+sp.diff(P, z)*sp.diff(f, t)

    equal(dp(P), 1)
    equal(dp(Q), 0)
    equal(dq(P), 0)
    equal(dq(Q), 1)
    equal(dp(z), 1/(e*z**(e-1)))
    equal(dp(dp(z)), sp.Rational(1-e, e**2)/z**(2*e-1))
    current = z
    for n in range(1, 5):
        current = sp.simplify(dp(current))
        coefficient = sp.prod(1-j*e for j in range(n))/sp.Integer(e)**n
        equal(current, coefficient*z**(1-n*e))
        # Actual radial density: Jacobian-volume times |derivative|^2.
        density_exponent = 2*e-1+2*(1-n*e)
        assert (density_exponent > -1) == (n == 1)
    # Higher vanishing: an existential second-order obstruction, not every f.
    assert 2*e-1+2*(e+1-2*e) > -1
    assert 2*e-1+2*(e+1-3*e) <= -1
    assert sp.simplify(dp(dp(z**(e+1)))) != 0

    # Compute radial integrals independently of the stated expectation formulas.
    def integral(power):
        return sp.integrate(radius**power*sp.exp(-lam*radius**(2*e)), (radius, 0, sp.oo))

    normalizer = e**2*integral(2*e-1)
    norm = e**2*integral(2*e+1)/normalizer
    energy = 2*integral(1)/normalizer
    equal(norm, lam**(-sp.Rational(1, e))*sp.gamma(1+sp.Rational(1, e)))
    equal(energy, sp.Rational(2, e**2)*lam**(1-sp.Rational(1, e))*sp.gamma(sp.Rational(1, e)))
    equal(energy/norm, 2*lam/e)
    # Deliberately mutated derivative: the wrong e factor fails the frame.
    assert sp.simplify(e*dp(P)-1) != 0

# Unramified positive control: ordinary Gaussian energy, zero second derivative.
equal(sp.diff(z, z, 2), 0)
equal(2/(sp.integrate(radius**3*sp.exp(-lam*radius**2), (radius, 0, sp.oo)) /
         sp.integrate(radius*sp.exp(-lam*radius**2), (radius, 0, sp.oo))), 2*lam)

# Surjective cubic control: one retained sheet at each ramified target divisor.
P, Q = z**3-3*z, t/(3*z**2-3)
equal(jac(P, Q, z, t), 1)
equal(P-2, (z+1)**2*(z-2))
equal(P+2, (z-1)**2*(z+2))
equal(sp.diff(P, z).subs(z, 2), 9)
equal(sp.diff(P, z).subs(z, -2), 9)

# Whole-plane automorphisms: reconstruct second derivatives from Keller frames.
for m, k in ((2, 2), (3, 2), (2, 4)):
    P, Q = x+y**m, y+(x+y**m)**k
    X, Y = p-(q-p**k)**m, q-p**k
    equal(jac(P, Q, x, y), 1)
    equal(X.subs({p: P, q: Q}, simultaneous=True), x)
    equal(Y.subs({p: P, q: Q}, simultaneous=True), y)
    frame_p = lambda f: sp.diff(Q, y)*sp.diff(f, x)-sp.diff(Q, x)*sp.diff(f, y)
    frame_q = lambda f: -sp.diff(P, y)*sp.diff(f, x)+sp.diff(P, x)*sp.diff(f, y)
    for f, inverse in ((x, X), (y, Y)):
        for da, aa in ((frame_p, p), (frame_q, q)):
            for db, bb in ((frame_p, p), (frame_q, q)):
                expected = sp.diff(inverse, aa, bb).subs({p: P, q: Q}, simultaneous=True)
                equal(da(db(f)), expected)

print(f"PASS: {checks} exact identities; cone energies, derivative orders, mutation, automorphisms.")
