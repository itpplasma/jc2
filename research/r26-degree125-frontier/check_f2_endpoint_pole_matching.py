#!/usr/bin/env python3
"""Exact scoped checks for R26 note 19: endpoint pole matching."""

import sympy as sp

s, K = sp.symbols("s K", nonzero=True)

# Simple-root expansion.
c1, c2, c3 = sp.symbols("c1 c2 c3", nonzero=True)
a0, a1 = sp.symbols("a0 a1")
c = c1*s + c2*s**2 + c3*s**3
A = a0 + a1*s
E = sp.expand(5*c*sp.diff(A, s) + sp.diff(c, s)*A - K)
sol_simple = sp.solve([E.coeff(s, 0), E.coeff(s, 1)], [a0, a1], dict=True)[0]
assert sp.simplify(sol_simple[a0] - K/c1) == 0
assert sp.simplify(sol_simple[a1] + K*c2/(3*c1**2)) == 0
rho_simple = sp.series((A.subs(sol_simple))/c**2, s, 0, 0).removeO()
assert sp.simplify(sp.expand(rho_simple*s**2).subs(s, 0) - K/c1**3) == 0
# subtract leading pole, inspect next residue
next_simple = sp.limit(s*(rho_simple - K/c1**3/s**2), s, 0)
assert sp.simplify(next_simple + 7*K*c2/(3*c1**4)) == 0

# Double-root expansion.
C2, C3, C4 = sp.symbols("C2 C3 C4", nonzero=True)
am1, aa0 = sp.symbols("am1 aa0")
cd = C2*s**2 + C3*s**3 + C4*s**4
Ad = am1/s + aa0
Ed = sp.expand(5*cd*sp.diff(Ad, s) + sp.diff(cd, s)*Ad - K)
sol_double = sp.solve([Ed.coeff(s, 0), Ed.coeff(s, 1)], [am1, aa0], dict=True)[0]
assert sp.simplify(sol_double[am1] + K/(3*C2)) == 0
assert sp.simplify(sol_double[aa0] + K*C3/(3*C2**2)) == 0
rhod = sp.cancel(Ad.subs(sol_double)/cd**2)
lead5 = sp.limit(s**5*rhod, s, 0)
assert sp.simplify(lead5 + K/(3*C2**3)) == 0
lead4 = sp.limit(s**4*(rhod - lead5/s**5), s, 0)
assert sp.simplify(lead4 - K*C3/(3*C2**4)) == 0

# S22 local coefficients under golden relation.
w, a, b, gamma = sp.symbols("w a b gamma", nonzero=True)
c22 = gamma*w*(w-a)**2*(w-b)**2
sa = sp.symbols("sa")
exa = sp.expand(c22.subs(w, a+sa))
C2a = sp.expand(exa).coeff(sa, 2)
C3a = sp.expand(exa).coeff(sa, 3)
assert sp.factor(C2a - gamma*a*(a-b)**2) == 0
assert sp.factor(C3a - gamma*(a-b)*(3*a-b)) == 0
golden = a**2 - 3*a*b + b**2
assert sp.rem(sp.Poly((a-b)**2-a*b, a), sp.Poly(golden, a)).as_expr() == 0
assert sp.rem(sp.Poly(C2a-gamma*a**2*b, a), sp.Poly(golden, a)).as_expr() == 0

# S211: C2=gamma*a^3 and C3=0 modulo b+d=3a, bd=3a^2.
d = sp.symbols("d", nonzero=True)
c211 = gamma*w*(w-a)**2*(w-b)*(w-d)
ex = sp.expand(c211.subs(w, a+sa))
C2p = ex.coeff(sa, 2)
C3p = ex.coeff(sa, 3)
# eliminate d=3a-b, then b^2-3ab+3a^2=0
quad = b**2 - 3*a*b + 3*a**2
C2red = sp.expand(C2p.subs(d, 3*a-b) - gamma*a**3)
C3red = sp.expand(C3p.subs(d, 3*a-b))
assert sp.rem(sp.Poly(C2red, b), sp.Poly(quad, b)).as_expr() == 0
assert sp.rem(sp.Poly(C3red, b), sp.Poly(quad, b)).as_expr() == 0

print("PASS: simple-root endpoint principal part")
print("PASS: double-root endpoint principal part")
print("PASS: S22 golden local coefficients")
print("PASS: S211 double-root C3 cancellation")
