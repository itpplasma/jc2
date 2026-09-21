"""Clean-room exact checks for the constant-leading (3,4) chart review.

This is intentionally independent of check_theorem34.py: it reconstructs the
normalization coefficient, all Jacobian rows, the two solution branches, and
the resultant using fresh expressions and assertions.
"""

from __future__ import annotations

import platform
import sys

import sympy as sp


Z, u = sp.symbols("Z u")


def jacobian(first: sp.Expr, second: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(first, Z) * sp.diff(second, u)
                     - sp.diff(first, u) * sp.diff(second, Z))


checks = 0


def check(condition: bool, label: str) -> None:
    global checks
    checks += 1
    if not condition:
        raise AssertionError(label)


def coeff(poly: sp.Expr, degree: int) -> sp.Expr:
    return sp.Poly(sp.expand(poly), Z).coeff_monomial(Z**degree)


# 1. The omitted normalization bridge: after A is depressed, a varying
# coefficient gamma(u) of Z^3 in B creates a Z^5 Jacobian coefficient 3 gamma'.
f_fun = sp.Function("f_norm")(u)
g_fun = sp.Function("g_norm")(u)
gamma_fun = sp.Function("gamma_norm")(u)
p_fun = sp.Function("p_norm")(u)
q_fun = sp.Function("q_norm")(u)
r_fun = sp.Function("r_norm")(u)
A_norm = Z**3 + f_fun * Z + g_fun
B_norm = Z**4 + gamma_fun * Z**3 + p_fun * Z**2 + q_fun * Z + r_fun
J_norm = jacobian(A_norm, B_norm)
check(sp.simplify(coeff(J_norm, 5) - 3 * sp.diff(gamma_fun, u)) == 0,
      "depressed normalization: Z^5 row")
check(coeff(J_norm.subs(gamma_fun, sp.Integer(7)).doit(), 5) == 0,
      "constant gamma removes the Z^5 row")
check(coeff(J_norm.subs(gamma_fun, u).doit(), 5) == 3,
      "varying gamma is a hostile normalization mutation")


# 2. Reconstruct the five rows and integrate the first three with fresh
# symbols.  Keep gamma as a constant, as forced by the preceding check.
f = sp.Function("f")(u)
g = sp.Function("g")(u)
p = sp.Function("p")(u)
q = sp.Function("q")(u)
r = sp.Function("r")(u)
gamma, kappa, mu, nu, delta = sp.symbols("gamma kappa mu nu delta")
A = Z**3 + f * Z + g
B = Z**4 + gamma * Z**3 + p * Z**2 + q * Z + r
J = jacobian(A, B)
expected_rows = {
    4: 3 * sp.diff(p, u) - 4 * sp.diff(f, u),
    3: 3 * sp.diff(q, u) - 4 * sp.diff(g, u)
        - 3 * gamma * sp.diff(f, u),
    2: 3 * sp.diff(r, u) + f * sp.diff(p, u)
        - 2 * p * sp.diff(f, u) - 3 * gamma * sp.diff(g, u),
    1: f * sp.diff(q, u) - 2 * p * sp.diff(g, u)
        - q * sp.diff(f, u),
    0: f * sp.diff(r, u) - q * sp.diff(g, u),
}
for degree, expected in expected_rows.items():
    check(sp.simplify(coeff(J, degree) - expected) == 0,
          f"Jacobian row Z^{degree}")

p_sol = (4 * f + kappa) / 3
q_sol = (4 * g + 3 * gamma * f + mu) / 3
r_sol = gamma * g + sp.Rational(2, 9) * f**2 \
    + sp.Rational(2, 9) * kappa * f + nu
J_sub = sp.expand(J.subs({p: p_sol, q: q_sol, r: r_sol}).doit())
check(all(sp.simplify(coeff(J_sub, d)) == 0 for d in (4, 3, 2)),
      "integrated Z^4,Z^3,Z^2 rows")
z1_derivative = sp.diff(2 * f * g + kappa * g + mu * f / 2, u)
check(sp.simplify(coeff(J_sub, 1) + sp.Rational(2, 3) * z1_derivative) == 0,
      "Z^1 row is minus two-thirds of the claimed derivative")


# 3. Case (a): f constant.  The exceptional relation 2f+kappa=0 gives a
# nonzero univariate Jacobian and exact AD; the other branch is killed by a
# Z-dependent Jacobian row unless g is constant (then J=0).
g_var = u**2 + u
f_const = sp.Integer(1)
kappa_exceptional = -2
gamma0 = sp.Integer(3)
mu0 = sp.Integer(5)
nu0 = sp.Integer(7)
A_ad = Z**3 + f_const * Z + g_var
B_ad = B.subs({
    f: f_const, g: g_var, p: p_sol, q: q_sol, r: r_sol,
    gamma: gamma0, kappa: kappa_exceptional, mu: mu0, nu: nu0,
}).subs({f: f_const, g: g_var}).doit()
J_ad = jacobian(A_ad, B_ad)
check(sp.Poly(J_ad, Z).degree() == 0 and J_ad != 0,
      "exceptional constant-f branch has nonzero univariate Jacobian")
check(sp.expand(sp.diff(A_ad, u) - sp.diff(g_var, u)) == 0,
      "exceptional constant-f branch is affine deformation")

B_bad_const_f = B.subs({
    f: f_const, g: u, p: p_sol, q: q_sol, r: r_sol,
    gamma: 0, kappa: 0, mu: 0, nu: 0,
}).subs({f: f_const, g: u}).doit()
J_bad_const_f = jacobian(Z**3 + Z + u, B_bad_const_f)
check(sp.Poly(J_bad_const_f, Z).degree() == 1,
      "nonexceptional constant-f branch has a forbidden Z row")


# 4. Case (b): f=s nonconstant.  The exact family and its Jacobian are
# reconstructed, including a genuinely non-monomial parameter.
s = sp.symbols("s")
sprime = sp.symbols("sprime")
g0, X, Y = sp.symbols("g0 X Y")
A_family = Z**3 + s * Z + g0
B_family = Z**4 + (4 * s + kappa) * Z**2 / 3 \
    + sp.Rational(2, 9) * s**2 + sp.Rational(2, 9) * kappa * s + nu
J_family = sp.expand(
    sp.diff(A_family, Z) * sprime * sp.diff(B_family, s)
    - sprime * sp.diff(A_family, s) * sp.diff(B_family, Z)
)
check(sp.factor(J_family - sprime * 2 * s * (2 * s + kappa) / 9) == 0,
      "nonconstant-f family Jacobian")
family_s = u**2 + u
family_values = {s: family_s, sprime: sp.diff(family_s, u),
                 kappa: 3, nu: 11, g0: 5}
J_family_u = sp.expand(J_family.subs(family_values))
check(sp.Poly(J_family_u, Z).degree() == 0 and J_family_u != 0,
      "non-monomial s=u^2+u remains a valid univariate-Jacobian family")


# 5. Resultant and monic integrality certificate.  Recompute it directly in
# Z, then substitute the common root and verify the identity exactly.
R = sp.resultant(A_family - X, B_family - Y, Z)
R_s = sp.Poly(sp.expand(R), s)
check(R_s.degree() == 6, "resultant degree in s")
check(sp.simplify(R_s.LC() - sp.Rational(2, 729)) == 0,
      "resultant constant leading coefficient 2/729")
check(sp.expand(R.subs({X: A_family, Y: B_family})) == 0,
      "resultant vanishes at the common Z root")
for parameter_values in (
    {kappa: 0, nu: 0, g0: 0},
    {kappa: 2, nu: -3, g0: 5},
    {kappa: -7, nu: 13, g0: -2},
):
    specialized = sp.Poly(sp.expand(R.subs(parameter_values)), s)
    check(specialized.degree() == 6
          and sp.simplify(specialized.LC() - sp.Rational(2, 729)) == 0,
          "resultant parameter specialization")

# Direct transitivity control: for s=u^2+u the resultant gives a monic
# equation for s over C[A,B], and s-(u^2+u)=0 is monic in u over C[s].
check(sp.expand(R.subs({X: A_family, Y: B_family})) == 0,
      "monic s certificate is a relation in C[A,B][s]")
s_parameter = sp.symbols("s_parameter")
monic_u = sp.Poly(u**2 + u - s_parameter, u)
check(monic_u.LC() == 1 and monic_u.degree() == 2,
      "u is monic over C[s] in the transitivity step")
check(monic_u.as_expr().subs(s_parameter, family_s) == 0,
      "polynomial parameter relation used for integrality transitivity")


# 6. Deliberate mutations: break the integrated p relation, and break the
# constant-leading normalization.  These should fail the theorem's premise,
# not silently pass the oracle.
B_p_mutation = B_family + u * Z**2
J_p_mutation = jacobian(
    A_family.subs(s, family_s), B_p_mutation.subs({s: family_s,
                                                     kappa: 3, nu: 11}),
)
check(sp.Poly(J_p_mutation, Z).degree() >= 4,
      "p -> p+u mutation breaks J in C[u]")

h = 1 + u
B_nonconstant_lead = h * Z**4 + (4 * family_s + 3) * Z**2 / 3 \
    + sp.Rational(2, 9) * family_s**2 + sp.Rational(2, 3) * family_s + 11
check(sp.Poly(B_nonconstant_lead, Z).LC() == h,
      "nonconstant-leading mutation is outside Theorem 34")

print("PASS: independent exact Theorem 34 controls")
print(f"assertions={checks}")
print(f"python={platform.python_version()} sympy={sp.__version__}")
print(f"implementation={sys.version.split()[0]}")
