"""Exact SymPy check of the finite low-row control in result.md."""

import sympy as sp

s, t, u = sp.symbols("s t u")
chi = s + s**3 * t
S = s**3 * (s - 1)
rho = S**2
P = sp.expand(chi - t * chi**3 + t**8 * rho**2)
Q = sp.expand(chi + 1 + t * (1 - chi**3) + t**12 * rho**3)

# Check every literal membership row for P and Q from the defining H formula.
for F, N in ((P, 8), (Q, 12)):
    coefficients = sp.Poly(F, t)
    for j in range(N + 1):
        H = sum(
            (-1) ** (n - j)
            * sp.binomial(n, j)
            * u ** (2 * n + j)
            * coefficients.coeff_monomial(t**n).subs(s, 1 / u)
            for n in range(j, N + 1)
        )
        sp.Poly(sp.cancel(H), u, domain=sp.QQ.frac_field(s))

J = sp.expand(sp.diff(P, s) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, s))
Jt = sp.Poly(J, t)
assert sp.expand(Jt.coeff_monomial(1) - 1) == 0
assert sp.expand(Jt.coeff_monomial(t)) == 0

W = sp.Poly(sp.expand(Q**2 - P**3), t)
assert sp.expand(W.coeff_monomial(1) - (-s**3 + s**2 + 2 * s + 1)) == 0
assert sp.expand(W.coeff_monomial(t) - 2 * (s + 1)) == 0
assert sp.expand(W.coeff_monomial(t**2) - (9 * s**7 - 6 * s**6 - 6 * s**5 + 1)) == 0
assert sp.expand(W.coeff_monomial(t**7) - 3 * s**16 * (21 * s + 2)) == 0
assert sp.expand(W.coeff_monomial(t**20) - 3 * rho**4 * s**9) == 0
assert W.degree() == 20

a0, b0 = s, s + 1
r = sp.expand(b0**2 - a0**3)
c2 = sp.expand(2 * a0 * sp.diff(b0, s) - 3 * b0 * sp.diff(a0, s))
assert sp.expand(c2 + s + 3) == 0
assert sp.expand(b0 * c2 - (a0 * sp.diff(r, s) - 3 * r * sp.diff(a0, s))) == 0
assert sp.expand(a0**2 * c2 - (b0 * sp.diff(r, s) - 2 * r * sp.diff(b0, s))) == 0

print("all P,Q H rows; J[t^0]=1, J[t^1]=0; endpoint identities pass")
print("W[t^7]=3*s^16*(21*s+2); W[t^20]=3*rho^4*s^9; deg_t(W)=20")
