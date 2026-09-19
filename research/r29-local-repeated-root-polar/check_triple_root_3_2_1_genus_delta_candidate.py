#!/usr/bin/env python3
"""Exact algebra supporting the R29 simple-zero genus/delta candidate.

This checks literal identities and dense rational local models. It is not an
automated proof of the global genus or component argument, and cannot promote
the candidate or infer a contact-ideal certificate.
"""
from __future__ import annotations

import sympy as sp


s, u, x, V, K = sp.symbols("s u x V K")
a0, a1, a2, a3, a4, a5 = sp.symbols("a0 a1 a2 a3 a4 a5")
b0, b1, b2 = sp.symbols("b0 b1 b2")
c0, c1, c2, d0 = sp.symbols("c0 c1 c2 d0")

A = u**6 + a5*u**5 + a4*u**4 + a3*u**3 + a2*u**2 + a1*u + a0
B = b0 + b1*u + b2*u**2
C = c0 + c1*u + c2*u**2 - 2*a4*u**3 - 2*a5*u**4 - 2*u**5
D = d0 - b2*u
E = u**4 + a5*u**3 + a4*u**2 - (c2 + a3)*u - (c1 + a2)
Psi = sp.expand(A + s*B + s**2*C + s**3*D + s**4*E)
P = sp.expand(x**4*A + x**3*B + x**2*C + x*D + E)
f = Psi - K*s**4

assert sp.expand(x**4*Psi.subs(s, 1/x) - P) == 0
assert sp.Poly(f, s).degree() == 4
assert sp.Poly(f, u).degree() == 6
assert sp.Poly(f, u).coeff_monomial(u**6) == 1
assert sp.expand(sp.Poly(f, s).coeff_monomial(s**4) - E + K) == 0
assert sp.Poly(E - K, u).LC() == 1

# Literal bihomogenization, with infinity divisors S0=0 and U0=0.
S0, S1, U0, U1 = sp.symbols("S0 S1 U0 U1")
f_hom = sum(
    coeff*S1**i*S0**(4-i)*U1**j*U0**(6-j)
    for (i, j), coeff in sp.Poly(f, s, u).terms()
)
assert sp.expand(f_hom.subs(U0, 0) - S0**4*U1**6) == 0
assert sp.expand(f_hom.subs(S0, 0)) != 0
assert sp.expand(f_hom.subs(U0, 0)) != 0

# Independent descriptions of the corner equation must agree.
H = sp.Poly(sp.expand(V**6*(P.subs(u, 1/V) - K)), x, V).as_expr()
H_from_hom = sp.expand(f_hom.subs({S0: x, S1: 1, U0: V, U1: 1}))
assert sp.expand(H - H_from_hom) == 0
on_parabola = sp.expand(H.subs(V, x**2))
assert sp.expand(on_parabola - x**12*(
    -K + (b1+d0)*x + (a1+c0)*x**2 + b0*x**3 + a0*x**4
)) == 0

HV = sp.diff(H, V)
on_parabola_derivative = sp.Poly(sp.expand(HV.subs(V, x**2)), x)
assert min(i[0] for i, _ in on_parabola_derivative.terms()) == 8
assert sp.diff(H, V, 2).subs({x: 0, V: 0}) == 2


def truncate(expr, variable, order):
    """Truncate an actual polynomial by exponent, using exact coefficients."""
    return sp.Poly.from_dict(
        {monomial: coeff for monomial, coeff in sp.Poly(expr, variable).terms()
         if monomial[0] <= order},
        variable,
    ).as_expr()


def compose_truncated(poly, branch, order):
    """Compose a bivariate polynomial by truncated polynomial arithmetic."""
    source = sp.Poly(poly, x, V)
    powers = [sp.Integer(1)]
    for _ in range(source.degree(V)):
        powers.append(truncate(sp.expand(powers[-1]*branch), x, order))
    return truncate(sp.expand(sum(
        coeff*x**i*powers[j]
        for (i, j), coeff in source.terms()
        if i <= order
    )), x, order)


# An independent local behavioral oracle: solve H_V=0 exactly on dense
# rational source samples instead of trusting the parabola Taylor estimate.
parameters = (a0, a1, a2, a3, a4, a5, b0, b1, b2, c0, c1, c2, d0)
samples = (
    (2, -3, 5, 7, -11, 13, 17, 19, -23, 29, -31, 37, 41),
    (-5, 7, -11, 13, 17, -19, 23, -29, 31, -37, 41, 43, 47),
)
for sample in samples:
    substitution = dict(zip(parameters, sample))
    leakage = substitution[b1] + substitution[d0]
    assert leakage != 0
    for fiber_value in (0, 2):
        local_H = H.subs(substitution).subs(K, fiber_value)
        local_HV = sp.diff(local_H, V)
        branch = sp.Integer(0)
        for n in range(1, 14):
            residual = sp.expand(compose_truncated(local_HV, branch, n)).coeff(x, n)
            branch = sp.expand(branch - residual*x**n/2)
        assert compose_truncated(local_HV, branch, 13) == 0
        assert truncate(branch - x**2, x, 7) == 0
        value = compose_truncated(local_H, branch, 13)
        assert sp.expand(value + fiber_value*x**12 - leakage*x**13) == 0

# The local delta values have separate normal-form oracles: intersection
# length for the split model and normalization-semigroup gaps for the cusp.
z = sp.symbols("z")
split_ideal = sp.groebner([z-x**6, z+x**6], z, x)
assert split_ideal.reduce(z)[1] == 0
assert split_ideal.reduce(x**6)[1] == 0
assert split_ideal.reduce(x**5)[1] != 0
semigroup = {2*i + 13*j for i in range(14) for j in range(3)}
gaps = [n for n in range(13) if n not in semigroup]
assert gaps == [1, 3, 5, 7, 9, 11]

# Position-honest first-band and shared-node identities, without translating P.
c, h, q, m, b, t = sp.symbols("c h q m b t")
a = c - h
d = c + q
position_A = (u-a)**3*(u-c)**2*(u-d)
position_B = m*(u-c) + b*(u-c)**2
assert sp.factor(sp.diff(position_A, u, 2).subs(u, c)) == -2*h**3*q
assert sp.factor(sp.diff(position_A, u).subs(u, d)) == (h+q)**3*q**2
assert sp.factor(position_B.subs(u, a)) == h*(b*h-m)
assert sp.diff(position_B, u).subs(u, c) == m
assert sp.factor(sp.diff(position_B, u).subs(u, a).subs(m, b*h)) == -b*h

J0, J1, J2 = sp.symbols("J0 J1 J2")
local_at_a = sp.expand(
    position_A.subs(u, a+t)
    + s*position_B.subs(u, a+t)
    + s**2*(J0 + J1*t + J2*t**2)
    - K*s**4
).subs(m, b*h)
quadratic = sum(
    coeff*s**i*t**j
    for (i, j), coeff in sp.Poly(local_at_a, s, t).terms()
    if i+j == 2
)
assert sp.expand(quadratic - s*(-b*h*t + J0*s)) == 0

print("PASS R29 [3,2,1] genus/delta candidate algebra")
print("bidegree (4,6); unique u=infinity point; corner H_VV=2")
print("corner critical value: -K*x^12+lambda*x^13+O(x^14)")
print("dense rational Hensel replay: 2 sources x 2 K strata")
print("corner normal forms: delta 6, branch counts 2 and 1")
print("position-honest derivative and shared ordinary-node identities: exact")
print("scope: supporting algebra only; global candidate awaits independent review")
