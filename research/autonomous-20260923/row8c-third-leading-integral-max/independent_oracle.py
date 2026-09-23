#!/usr/bin/env python3
"""Independent exact checks for the GI3 coefficient and residue theorem."""

import sympy as s

B, w, x = s.symbols("B w x")
u, p1, p2 = s.symbols("u p1 p2")


def require(condition, message):
    if not condition:
        raise AssertionError(message)


# Behavioral inversion oracle: solve x=t/u*(1+p1*t+p2*t^2)^(-1/6)
# coefficient-by-coefficient, rather than using the packet's root expansion.
v2, v3 = s.symbols("v2 v3")
t_ansatz = u*x + v2*x**2 + v3*x**3
relation = s.series(
    t_ansatz / u * (1 + p1*t_ansatz + p2*t_ansatz**2)**s.Rational(-1, 6)
    - x,
    x,
    0,
    4,
).removeO().expand()
eq2 = s.expand(relation).coeff(x, 2)
eq3 = s.expand(relation).coeff(x, 3)
sol = s.solve((eq2, eq3), (v2, v3), dict=True)[0]
require(s.simplify(sol[v2] - u**2*p1/6) == 0, "v2 inversion mismatch")
require(
    s.simplify(sol[v3] - u**3*(p2/6 - p1**2/24)) == 0,
    "v3 inversion mismatch",
)


# Evaluate the original-plane layer substitution and its differential in w.
Bofw = w**3 + 1
alpha = s.sqrt(3)*s.I
roots_B0 = (-1, (1 + alpha)/2, (1 - alpha)/2)


def omega_w(h_expr, j_expr):
    coefficient = j_expr/(6*B**2) - h_expr**2/(24*B**4)
    return s.cancel(coefficient.subs(B, Bofw) * 3*w**2)


def exact_residues(expr):
    return tuple(s.simplify(s.residue(expr, w, root)) for root in roots_B0)


# Generic local jets suffice: a residue can depend only on j'(0) and
# [B^3]h^2, even when h and j have higher degree.
h0, h1, h2, h3, j0, j1 = s.symbols("h0 h1 h2 h3 j0 j1")
h_generic = h0 + h1*B + h2*B**2 + h3*B**3
j_generic = j0 + j1*B
generic_expected = j1/6 - (2*h0*h3 + 2*h1*h2)/24
generic_residues = exact_residues(omega_w(h_generic, j_generic))
require(
    all(s.simplify(value - generic_expected) == 0 for value in generic_residues),
    f"generic residues disagree: {generic_residues}",
)


# Corrected h with the original marked c-layer j=1: exact primitive.
h_corr = -(B + 3)/2
j_corr = s.Integer(1)
R_corr = (-5/B + 1/B**2 + 1/B**3)/32
omega_corr = omega_w(h_corr, j_corr)
require(
    s.cancel(s.diff(R_corr.subs(B, Bofw), w) - omega_corr) == 0,
    "corrected primitive does not differentiate to omega3",
)
require(exact_residues(omega_corr) == (0, 0, 0), "corrected residues are nonzero")


# Marked negative mutation: j(1)=1 remains fixed, while j'(0)=lambda makes
# every residue lambda/6; symbolic lambda proves the nonexact case generically.
lam = s.symbols("lambda")
j_bad = 1 + lam*(B - 1)
bad_residues = exact_residues(omega_w(h_corr, j_bad))
require(
    all(s.simplify(value - lam/6) == 0 for value in bad_residues),
    f"marked mutation residues disagree: {bad_residues}",
)


# Parameterized exact mutation: preserve GI2 and both marked values, and
# tune only j'(0) to the exact GI3 value.
mu = s.symbols("mu")
h_mut = h_corr + mu*B**2*(B - 1)
H3_mut = s.expand(h_mut**2).coeff(B, 3)
j_mut = 1 + H3_mut*(B - 1)/4
mut_residues = exact_residues(omega_w(h_mut, j_mut))
require(H3_mut == -2*mu, f"unexpected cubic coefficient: {H3_mut}")
require(
    all(s.simplify(value) == 0 for value in mut_residues),
    f"parameterized exact mutation has residues: {mut_residues}",
)
R_mut = sum(
    (s.expand(j_mut).coeff(B, k) * B**(k - 1) / (6*(k - 1)))
    for k in range(s.degree(j_mut, B) + 1)
    if k != 1
) - sum(
    (s.expand(h_mut**2).coeff(B, k) * B**(k - 3) / (24*(k - 3)))
    for k in range(s.degree(h_mut**2, B) + 1)
    if k != 3
)
omega_mut_B = j_mut/(6*B**2) - h_mut**2/(24*B**4)
require(
    s.cancel(s.diff(R_mut, B) - omega_mut_B) == 0,
    "parameterized Laurent primitive failed differentiation",
)


# Former GI2-failing control: GI3 by itself passes (indeed omega3=0).
h_old = -2*B
j_old = s.Integer(1)
omega_old = s.cancel(j_old/(6*B**2) - h_old**2/(24*B**4))
require(omega_old == 0, "former control should have zero omega3")
require(3*s.diff(h_old, B).subs(B, 0) != h_old.subs(B, 0), "old control unexpectedly passes GI2")


print("formal inverse: v2 and v3 exact coefficient matching PASS")
print(f"generic w-residues: {generic_residues}")
print(f"corrected h, j=1 residues: {exact_residues(omega_corr)}; primitive PASS")
print(f"marked mutation j=1+lambda(B-1): {bad_residues}")
print(f"parameterized exact mutation H3={H3_mut}, j={s.expand(j_mut)}: residues={mut_residues}; primitive PASS")
print(f"former h=-2B, j=1: omega3={omega_old}; GI2 failure independently confirmed")
