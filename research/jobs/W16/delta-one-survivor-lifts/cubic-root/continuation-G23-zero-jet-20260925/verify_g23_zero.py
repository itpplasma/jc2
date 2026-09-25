#!/usr/bin/env python3
"""Exact checks for the G2=G3=0 J2/J3 low-jet narrowing."""
import sympy as s

x, u, a = s.symbols("x u a")
alpha, beta, c0, kappa, C2 = s.symbols("alpha beta c0 kappa C2", nonzero=True)
lam = beta**2 / alpha**3
A0, B0, G0 = alpha*x**18, beta*x**27, c0*x**12
G1 = kappa*beta/(3*alpha)*x**10
A1 = B1 = G2 = G3 = 0
A2 = C2*x**15
B2 = 3*beta/(2*alpha)*C2*x**24
A3 = -kappa*beta/(3*alpha*c0)*C2*x**13
B3 = -kappa*beta**2/(2*alpha**2*c0)*C2*x**22

# Direct extraction from B(z)^2-lambda*A(z)^3.
z = s.symbols("z")
Avec = [A0, A1, A2, A3]
Bvec = [B0, B1, B2, B3]
Apoly = sum(v*z**i for i, v in enumerate(Avec))
Bpoly = sum(v*z**i for i, v in enumerate(Bvec))
W = s.expand(Bpoly**2-lam*Apoly**3)
assert s.simplify(W.coeff(z, 2)) == 0
assert s.simplify(W.coeff(z, 3)) == 0

# Direct coefficient extraction of the Jacobian rows E_2,E_3.
Gvec = [G0, G1, G2, G3]
def E(m):
    return s.expand(sum(
        (8-j)*s.diff(Avec[i], x)*Gvec[j]
        -(12-i)*Avec[i]*s.diff(Gvec[j], x)
        for i in range(4) for j in range(4) if i+j == m
    ))
assert s.simplify(E(2)-2*kappa*B1) == 0
assert s.simplify(E(3)-2*kappa*B2) == 0

# Mutate B2: the independently extracted R2 and J3 checks must detect it.
bad_B2 = B2 + C2*x**24
bad_Bvec = [B0, B1, bad_B2, B3]
bad_Bpoly = sum(v*z**i for i, v in enumerate(bad_Bvec))
assert s.simplify(s.expand(bad_Bpoly**2-lam*Apoly**3).coeff(z, 2)) != 0
assert s.simplify(E(3)-2*kappa*bad_B2) != 0

# Check that the forced A2,A3,B2,B3 contributions to literal H_0,...,H_8
# are polynomials for every marked root a.
def h_term(ell, j, coeff):
    return (-1)**(ell-j)*s.binomial(ell, j)*u**(2*ell+j)*coeff.subs(x, 1/u-a)

for j in range(9):
    hp = s.expand(h_term(10, j, A2)+h_term(9, j, A3))
    hq = s.expand(h_term(16, j, B2)+h_term(15, j, B3))
    s.Poly(hp, u)
    s.Poly(hq, u)

print("PASS: direct R2/R3 power extraction and J2/J3 rows")
print("PASS: mutated B2 is detected by power and J3 checks")
print("PASS: forced A2/A3/B2/B3 contributions to H^P_0..8,H^Q_0..8 are polynomial")
print("LIMIT: R30/R31 and the remaining same-array rows are not solved")
