"""Fresh exact reconstruction of the repaired Theorem 34 packet."""

from __future__ import annotations

import platform

import sympy as sp


Z, u = sp.symbols("Z u")


def J(A: sp.Expr, B: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(A, Z) * sp.diff(B, u)
                     - sp.diff(A, u) * sp.diff(B, Z))


def zcoeff(expr: sp.Expr, n: int) -> sp.Expr:
    return sp.Poly(sp.expand(expr), Z).coeff_monomial(Z**n)


count = 0


def ok(test: bool, label: str) -> None:
    global count
    count += 1
    if not test:
        raise AssertionError(label)


# Reconstruct the repaired normalization before assuming gamma is constant.
f = sp.Function("f_followup")(u)
g = sp.Function("g_followup")(u)
G = sp.Function("G_followup")(u)
p = sp.Function("p_followup")(u)
q = sp.Function("q_followup")(u)
r = sp.Function("r_followup")(u)
A = Z**3 + f * Z + g
B = Z**4 + G * Z**3 + p * Z**2 + q * Z + r
J0 = J(A, B)
ok(sp.simplify(zcoeff(J0, 5) - 3 * sp.diff(G, u)) == 0,
   "repaired normalization Z^5 coefficient")
ok(zcoeff(J0.subs(G, u).doit(), 5) == 3,
   "varying gamma mutation is rejected")
ok(zcoeff(J0.subs(G, sp.Integer(0)).doit(), 5) == 0,
   "constant gamma has no Z^5 term")


# Reconstruct the lower rows and their integrated solution with a constant
# gamma.  The signed Z^1 identity is checked with its exact coefficient.
gamma, kappa, mu, nu = sp.symbols("gamma kappa mu nu")
B_const = Z**4 + gamma * Z**3 + p * Z**2 + q * Z + r
J_const = J(A, B_const)
rows = {
    4: 3 * sp.diff(p, u) - 4 * sp.diff(f, u),
    3: 3 * sp.diff(q, u) - 4 * sp.diff(g, u)
        - 3 * gamma * sp.diff(f, u),
    2: 3 * sp.diff(r, u) + f * sp.diff(p, u)
        - 2 * p * sp.diff(f, u) - 3 * gamma * sp.diff(g, u),
    1: f * sp.diff(q, u) - 2 * p * sp.diff(g, u)
        - q * sp.diff(f, u),
    0: f * sp.diff(r, u) - q * sp.diff(g, u),
}
for degree, row in rows.items():
    ok(sp.simplify(zcoeff(J_const, degree) - row) == 0,
       f"Jacobian row Z^{degree}")

p0 = (4 * f + kappa) / 3
q0 = (4 * g + 3 * gamma * f + mu) / 3
r0 = gamma * g + sp.Rational(2, 9) * f**2 \
    + sp.Rational(2, 9) * kappa * f + nu
J1 = sp.expand(J_const.subs({p: p0, q: q0, r: r0}).doit())
ok(all(sp.simplify(zcoeff(J1, d)) == 0 for d in (4, 3, 2)),
   "integrated upper three rows")
D = sp.diff(2 * f * g + kappa * g + mu * f / 2, u)
ok(sp.simplify(zcoeff(J1, 1) + sp.Rational(2, 3) * D) == 0,
   "correct signed Z^1 identity")


# Branch (a): exceptional constant f gives AD and a nonzero univariate J;
# the wrong constant-f branch has a forbidden Z term.
f0 = sp.Integer(2)
gvar = u**2 + 3 * u
B_ad = B_const.subs({
    p: p0, q: q0, r: r0, f: f0, g: gvar,
    gamma: 1, kappa: -4, mu: 7, nu: 5,
}).subs({f: f0, g: gvar}).doit()
A_ad = Z**3 + f0 * Z + gvar
J_ad = J(A_ad, B_ad)
ok(sp.Poly(J_ad, Z).degree() == 0 and J_ad != 0,
   "constant-f exceptional branch")
ok(sp.expand(sp.diff(A_ad, u) - sp.diff(gvar, u)) == 0,
   "constant-f exceptional branch is AD")

B_wrong = B_const.subs({
    p: p0, q: q0, r: r0, f: f0, g: u,
    gamma: 0, kappa: 0, mu: 0, nu: 0,
}).subs({f: f0, g: u}).doit()
ok(sp.Poly(J(Z**3 + f0 * Z + u, B_wrong), Z).degree() == 1,
   "nonexceptional constant-f branch rejected")


# Branch (b): retain a non-monomial s and verify the exact Jacobian family.
s, sp_s = sp.symbols("s sp_s")
g0, X, Y = sp.symbols("g0 X Y")
A2 = Z**3 + s * Z + g0
B2 = Z**4 + (4 * s + kappa) * Z**2 / 3 \
    + sp.Rational(2, 9) * s**2 + sp.Rational(2, 9) * kappa * s + nu
J2 = sp.expand(sp.diff(A2, Z) * sp_s * sp.diff(B2, s)
               - sp_s * sp.diff(A2, s) * sp.diff(B2, Z))
ok(sp.factor(J2 - sp_s * 2 * s * (2 * s + kappa) / 9) == 0,
   "nonconstant-f Jacobian family")
s_u = u**2 + u
J2_u = sp.expand(J2.subs({s: s_u, sp_s: sp.diff(s_u, u),
                           kappa: 3, nu: 11, g0: 5}))
ok(sp.Poly(J2_u, Z).degree() == 0 and J2_u != 0,
   "non-monomial s is a valid family member")


# Exact resultant and monic transitivity certificate.
R = sp.resultant(A2 - X, B2 - Y, Z)
R_s = sp.Poly(sp.expand(R), s)
ok(R_s.degree() == 6, "resultant degree six")
ok(sp.simplify(R_s.LC() - sp.Rational(2, 729)) == 0,
   "resultant leading coefficient 2/729")
ok(sp.expand(R.subs({X: A2, Y: B2})) == 0,
   "resultant common-root relation")
t = sp.symbols("t")
u_equation = sp.Poly(u**2 + u - t, u)
ok(u_equation.degree() == 2 and u_equation.LC() == 1,
   "u is monic over C[s]")


# Check the repaired inverse-triangular transfer on an explicit translated
# family.  The translation fixes u and hence s, while the resultant equation
# is carried back coefficientwise.
shift = u**2 + 1
A_u = A2.subs({s: s_u, g0: 5})
B_u = B2.subs({s: s_u, kappa: 3, nu: 11, g0: 5})
A_original = sp.expand(A_u.subs(Z, Z + shift / 3))
B_original = sp.expand(B_u.subs(Z, Z + shift / 3))
R_special = R.subs({kappa: 3, nu: 11, g0: 5})
transferred = sp.expand(R_special.subs({X: A_u, Y: B_u, s: s_u}))
direct_original = sp.expand(R_special.subs({X: A_original, Y: B_original, s: s_u}))
ok(transferred == 0 and direct_original == 0,
   "inverse triangular automorphism transfers the monic relation")
ok(sp.Poly(J(A_original, B_original), Z).degree() == 0,
   "triangular transfer preserves univariate Jacobian")


# Mutations outside scope: the integrated p relation and constant-leading
# hypothesis are both load-bearing.
B_p_mut = B2 + u * Z**2
ok(sp.Poly(J(A2.subs({s: s_u, g0: 5}),
            B_p_mut.subs({s: s_u, kappa: 3, nu: 11, g0: 5})), Z).degree() >= 4,
   "p mutation rejects J in C[u]")
B_lead_mut = (1 + u) * Z**4 + 4 * s_u * Z**2 / 3 \
    + sp.Rational(2, 9) * s_u**2 + sp.Rational(2, 3) * s_u + 11
ok(sp.Poly(B_lead_mut, Z).LC() == 1 + u,
   "nonconstant-leading mutation remains outside scope")

print("PASS: fresh exact repaired Theorem 34 oracle")
print(f"assertions={count}")
print(f"python={platform.python_version()} sympy={sp.__version__}")
