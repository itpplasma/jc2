"""Exact verification of grok.md Theorem 34 (constant-leading (3,4) chart).
A = Z^3 + f(u) Z + g(u),  B = Z^4 + gamma Z^3 + p Z^2 + q Z + r,
J = A_Z B_u - A_u B_Z  must lie in C[u] (no Z-dependence)."""
from sympy import symbols, Function, diff, expand, Poly, solve, resultant, Rational, S, simplify, collect
Z,u,gamma,kappa,mu,nu,delta = symbols('Z u gamma kappa mu nu delta')
f=Function('f')(u); g=Function('g')(u); p=Function('p')(u); q=Function('q')(u); r=Function('r')(u)
A = Z**3 + f*Z + g
B = Z**4 + gamma*Z**3 + p*Z**2 + q*Z + r
J = expand(diff(A,Z)*diff(B,u) - diff(A,u)*diff(B,Z))
gamma_u=Function('gamma_u')(u)
B_norm = Z**4 + gamma_u*Z**3 + p*Z**2 + q*Z + r
J_norm = expand(diff(A,Z)*diff(B_norm,u) - diff(A,u)*diff(B_norm,Z))
print("normalization Z^5 coeff minus 3 gamma':", simplify(Poly(J_norm, Z).coeff_monomial(Z**5) - 3*diff(gamma_u,u)))
PJ = Poly(J, Z)
print("coefficients of Z^k in J (k=4..0):")
for k in range(4,-1,-1): print(k, PJ.coeff_monomial(Z**k))
# impose the note's solution: p=(4f+kappa)/3, q=(4g+3 gamma f+mu)/3, r=gamma g + 2/9 f^2 + 2 kappa/9 f + nu
sub = {p:(4*f+kappa)/3, q:(4*g+3*gamma*f+mu)/3, r:gamma*g+Rational(2,9)*f**2+Rational(2,9)*kappa*f+nu}
J2 = expand(J.subs(sub).doit())
PJ2 = Poly(J2, Z)
print("after substitution, coefficients Z^4..Z^0:")
for k in range(4,-1,-1): print(k, simplify(PJ2.coeff_monomial(Z**k)))
# Z^1 coefficient is -(2/3) d/du (2 f g + kappa g + mu/2 f)
c1 = simplify(PJ2.coeff_monomial(Z))
print("Z^1 coeff plus (2/3) derivative claim:", simplify(c1 + Rational(2,3)*diff(2*f*g+kappa*g+mu/2*f, u)))
# Case f nonconstant, g = g0 constant, mu = -4 g0: check J in C[u] and compute the resultant leading term in s
s,X,Y,g0 = symbols('s X Y g0')
A2 = Z**3 + s*Z + g0
B2 = Z**4 + (4*s+kappa)/3*Z**2 + Rational(2,9)*s**2 + Rational(2,9)*kappa*s + nu
# treat s = s(u): J_{Z,u} = A_Z * dB/du - A_u * B_Z with d/du = s'(u) d/ds
sp = symbols('sp')
Jzu = expand(diff(A2,Z)*sp*diff(B2,s) - sp*diff(A2,s)*diff(B2,Z))
print("J_{Z,u} for the nonconstant-f family:", factor(Jzu) if (factor:=__import__('sympy').factor) else Jzu)
R = resultant(A2 - X, B2 - Y, Z)
PR = Poly(expand(R), s)
print("resultant degree in s:", PR.degree(), " leading coefficient:", PR.LC())
