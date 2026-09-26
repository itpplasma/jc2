#!/usr/bin/env python3
"""Exact chart and lower-H boundary-jet checks for the cubic-root narrowing."""
import sympy as sp

u, c, s, t, a = sp.symbols("u c s t a")
kap = sp.symbols("kappa", nonzero=True)
lam = sp.symbols("lambda", nonzero=True)

# Independent chain-rule check on generic polynomial inputs.
p = sp.symbols("p0:9")
q = sp.symbols("q0:9")
P = sum(p[i * 3 + j] * s**i * t**j for i in range(3) for j in range(3))
Q = sum(q[i * 3 + j] * s**i * t**j for i in range(3) for j in range(3))
sub = {s: 1 / u, t: u**3 * c - u**2}
F = sp.expand(P.subs(sub))
G = sp.expand(Q.subs(sub))
source_j = sp.diff(P, s) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, s)
chart_j = sp.diff(F, u) * sp.diff(G, c) - sp.diff(F, c) * sp.diff(G, u)
assert sp.cancel(chart_j - (-u) * source_j.subs(sub)) == 0
assert sp.cancel(chart_j - u * source_j.subs(sub)) != 0

# The fixed t-endpoints give the stated leading c-coefficients.
alpha, beta, c0 = sp.symbols("alpha beta c0", nonzero=True)
t_expr = u**3 * c - u**2
Ptop = alpha * (s - a)**18 * t**12
Qtop = beta * (s - a)**27 * t**18
Wtop = c0 * (s - a)**12 * t**8
assert sp.expand(sp.expand(Ptop.subs(sub)).coeff(c, 12) - alpha * u**18 * (1-a*u)**18) == 0
assert sp.expand(sp.expand(Qtop.subs(sub)).coeff(c, 18) - beta * u**27 * (1-a*u)**27) == 0
assert sp.expand(sp.expand(Wtop.subs(sub)).coeff(c, 8) - c0 * u**12 * (1-a*u)**12) == 0

# Extract the u^0,u^1 Jacobian identities and verify the exact-power factor.
fcoef0 = sp.symbols("fcoef0:3")
fu0 = fcoef0[0] + fcoef0[1]*c + fcoef0[2]*c**2
gcoef0 = sp.symbols("gcoef0:4")
gu0 = sum(gcoef0[i] * c**i for i in range(4))
fcoef1 = sp.symbols("f1coef0:4")
fu1 = sum(fcoef1[i] * c**i for i in range(4))
gcoef1 = sp.symbols("g1coef0:4")
gu1 = sum(gcoef1[i] * c**i for i in range(4))
fcoef2 = sp.symbols("f2coef0:4")
fu2 = sum(fcoef2[i] * c**i for i in range(4))
gcoef2 = sp.symbols("g2coef0:4")
gu2 = sum(gcoef2[i] * c**i for i in range(4))
Fser = fu0 + u*fu1 + u**2*fu2
Gser = gu0 + u*gu1 + u**2*gu2
Jser = sp.expand(sp.diff(Fser, u)*sp.diff(Gser, c) - sp.diff(Fser, c)*sp.diff(Gser, u))
assert sp.expand(Jser.coeff(u, 0) - (fu1*sp.diff(gu0, c)-sp.diff(fu0,c)*gu1)) == 0
assert sp.expand(Jser.coeff(u, 1) - (2*fu2*sp.diff(gu0,c)+fu1*sp.diff(gu1,c)-sp.diff(fu1,c)*gu1-2*sp.diff(fu0,c)*gu2)) == 0
Kser = sp.expand(Gser**2-lam*Fser**3)
assert sp.expand(Kser.coeff(u, 0) - (gu0**2-lam*fu0**3)) == 0
assert sp.expand(Kser.coeff(u, 1) - (2*gu0*gu1-3*lam*fu0**2*fu1)) == 0
Rcoeff = sp.symbols("rho0:3")
Rpoly = sum(Rcoeff[i]*c**i for i in range(3))
ku0generic = gu0**2-lam*fu0**3
ku1tangent = 2*gu0*(Rpoly*sp.diff(gu0,c))-3*lam*fu0**2*(Rpoly*sp.diff(fu0,c))
assert sp.expand(ku1tangent-Rpoly*sp.diff(ku0generic,c)) == 0

A, B = sp.symbols("A B", nonzero=True)
phicoef = sp.symbols("r0:3")
phi = c**2 + phicoef[1]*c + phicoef[0]
fu0_exact = A*phi**2
gu0_exact = B*phi**3
fu1_exact = sp.symbols("z0:4")
fu1_exact = sum(fu1_exact[i]*c**i for i in range(4))
gu1_exact = sp.Rational(3,2)*B/A*phi*fu1_exact
fu2_exact = sp.symbols("m0:4")
fu2_exact = sum(fu2_exact[i]*c**i for i in range(4))
gu2_exact = sp.symbols("n0:4")
gu2_exact = sum(gu2_exact[i]*c**i for i in range(4))
J1e = sp.expand(2*fu2_exact*sp.diff(gu0_exact,c)+fu1_exact*sp.diff(gu1_exact,c)-sp.diff(fu1_exact,c)*gu1_exact-2*sp.diff(fu0_exact,c)*gu2_exact)
factor_form = sp.diff(phi,c)*(6*B*phi**2*fu2_exact + sp.Rational(3,2)*B/A*fu1_exact**2 - 4*A*phi*gu2_exact)
assert sp.expand(J1e-factor_form) == 0
mutated_gu1 = gu1_exact + 1
mutated_ju0 = sp.expand(fu1_exact*sp.diff(gu0_exact,c)-sp.diff(fu0_exact,c)*mutated_gu1)
assert mutated_ju0 != 0

print("PASS: chart substitution transports the Jacobian by -u")
print("PASS: fixed t-endpoints give the u^18, u^27, and u^12 leading coefficients")
print("PASS: the first two u-Jacobian coefficients are J_u0 and J_u1")
print("PASS: coprime-derivative tangent transports k1 as R*k0'")
print("PASS: exact-power J_u1 is divisible by phi'; mutated J_u0 is detected")
print("LIMIT: no later boundary jets or full R/J/H system are solved")
