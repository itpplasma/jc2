#!/usr/bin/env python3
"""Exact independent calibrations for proof.md; no universal CAS cutoff."""

import sympy as sp

x, y, t, s, m, b, z, rho = sp.symbols("x y t s m b z rho")


def zero(expr):
    assert sp.cancel(expr) == 0, expr


def jac(a, c, u, v):
    return sp.diff(a, u) * sp.diff(c, v) - sp.diff(a, v) * sp.diff(c, u)


def divided(a):
    return sp.cancel((a - a.subs(t, s)) / (t - s))


def at_infinity_minus_one(expr):
    return sp.expand(sp.series(expr.subs(t, 1 / rho), rho, 0, 2).removeO()).coeff(rho, 1)


# Polynomial automorphism: direct source check and global form calibration.
H = x + y**2
P, Q = H**2 + y, -H
zero(jac(P, Q, x, y) - 1)
p, q = P.subs({x: t, y: t}), Q.subs({x: t, y: t})
f, g = divided(p), divided(q)
zero(f + g * (t + t**2 + s + s**2) - 1)
assert sp.gcd(sp.diff(p, t), sp.diff(p, t, 2)) == 1
diagonal = at_infinity_minus_one(sp.diff(P, y).subs({x: t, y: t}) / sp.diff(p, t))
assert diagonal == -sp.Rational(1, 2)
extra_pole = sp.residue(1 / ((2 * t + 1) * sp.diff(p, t)), t, -sp.Rational(1, 2))
assert extra_pole == sp.Rational(1, 2)
G = -(1 + z + rho)
F = 1 + z + z**2 + z**3 + 2 * rho * (1 + z + z**2) + rho**2 * (1 + z) + rho**3
L = 1 + z**2 + rho * (1 + z)
zero(F + G * L - rho**3)
zero(f.subs({t: 1 / rho, s: z / rho}) * rho**3 - F)
zero(g.subs({t: 1 / rho, s: z / rho}) * rho - G)
infinity = sp.residue(1 / (rho * (2 + rho)), rho, 0)
zero(diagonal + infinity)
print("automorphism: Jac=1; no affine collisions; diagonal=-1/2; infinity=1/2")


for r in range(1, 6):
    n = 2 * r
    P = x**2
    Q = y / (2 * x) + x ** (-n - 1)
    zero(jac(P, Q, x, y) - 1)
    primitive = -x * y / 2 + sp.Rational(n + 1, n - 1) * x ** (1 - n)
    zero(sp.diff(primitive, x) - P * sp.diff(Q, x))
    zero(sp.diff(primitive, y) - (P * sp.diff(Q, y) - x))
    p = P.subs({x: t, y: m * t + b})
    q = Q.subs({x: t, y: m * t + b})
    f, g = divided(p), divided(q)
    zero(f - (t + s))
    zero(g.subs(s, -t) - (b * t**n + 2) / (2 * t ** (n + 2)))
    J0 = jac(f, g, t, s)
    weight = sp.cancel((1 / ((t - s) * J0)).subs(s, -t).subs(b, -2 / t**n))
    zero(weight - t ** (n + 2) / (2 * n))

    # Independent geometric oracle: differentiate the source parametrization,
    # rather than deriving its coefficient from f, g or J0.
    b_param = -2 / t**n
    x_param, y_param = t, m * t + b_param
    area_tm = jac(x_param, y_param, t, m)
    base_tm = jac(m, b_param, t, m)
    zero(area_tm / base_tm + weight)

    # Independent finite-algebra oracle: multiplication by t in the original
    # collision quotient, compared with the roots-of-unity proof formula.
    mult_t = sp.zeros(n)
    for j in range(n - 1):
        mult_t[j + 1, j] = 1
    mult_t[0, n - 1] = -2 / b
    moments = []
    for k in range(n + 1):
        exponent = n + 2 + k
        measured = sp.trace(mult_t**exponent) / (2 * n)
        expected = sp.Rational(1, 2) * (-2 / b) ** (exponent // n) if exponent % n == 0 else 0
        zero(measured - expected)
        moments.append(sp.cancel(measured))
    assert all(value == 0 for value in moments[: n - 2])
    zero(moments[n - 2] - 2 / b**2)
    assert moments[n - 2] != 0  # Reject a mutated all-moments-vanish rule.
    if r == 1:
        assert moments[0] != 0  # Reject scalar vanishing at the positive control.
    else:
        assert moments[0] == 0
    print(f"r={r}: {n} simple collisions; constant moment={moments[0]}; first nonzero k={n - 2}")

print("PASS: exact symbolic identities and independent geometric/algebra oracles")
