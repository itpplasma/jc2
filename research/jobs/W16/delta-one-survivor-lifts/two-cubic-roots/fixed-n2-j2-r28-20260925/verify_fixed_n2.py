"""Exact fixed n=2 calculation for the continuation-family J2 construction."""
import sympy as sp

s, u = sp.symbols("s u")
R = (s - 2) ** 3 * (s - 5) ** 3
A0, B0, G0 = R**4, R**10, R**7
A1 = 8 * (s - 2) ** 2 * (s - 5) ** 2 * s**18
p, q, w, kappa = 8, 20, 14, -4
# eta=-kappa/4=1, Delta=3, midpoint=7/2.
Z = -4 * (s - sp.Rational(7, 2)) / (9 * (s - 2)**2 * (s - 5)**2)
G1 = sp.cancel(G0 * Z + sp.Rational(w, p) * G0 / A0 * A1)
B1 = sp.Rational(5, 2) * R**6 * A1
A2 = 1568 * s**19 + 28 * s**20
B2 = sp.Rational(5, 2) * R**6 * A2 + sp.Rational(15, 8) * R**2 * A1**2

# Low rows and literal membership rows, using exactly the same A_i and B_i.
R1 = 2 * B0 * B1 - 5 * A0**4 * A1
R2 = 2 * B0 * B2 + B1**2 - 5 * A0**4 * A2 - 10 * A0**3 * A1**2
J1 = (w - 1) * sp.diff(A0, s) * G1 - p * A0 * sp.diff(G1, s) \
     + w * sp.diff(A1, s) * G0 - (p - 1) * A1 * sp.diff(G0, s) - 2*kappa*B0
M = sp.Rational(13, 8) * A1 * Z / R**3 \
    + sp.Rational(21, 32) * A1**2 / R**7 \
    + sp.Rational(7, 4) * A2 / R**3
G2 = sp.cancel(R**6 * M)
J2 = (w - 2) * sp.diff(A0, s) * G2 - p * A0 * sp.diff(G2, s) \
     + (w - 1) * sp.diff(A1, s) * G1 - (p - 1) * A1 * sp.diff(G1, s) \
     + w * sp.diff(A2, s) * G0 - (p - 2) * A2 * sp.diff(G0, s) - 2*kappa*B1
HP6 = sp.expand(u**18*A2.subs(s, 1/u) - 7*u**20*A1.subs(s, 1/u)
                + 28*u**22*A0.subs(s, 1/u))
HQ18 = sp.expand(u**54*B2.subs(s, 1/u) - 19*u**56*B1.subs(s, 1/u)
                 + 190*u**58*B0.subs(s, 1/u))

assert sp.cancel(R1) == 0
assert sp.cancel(R2) == 0
assert sp.cancel(J1) == 0
assert sp.cancel(J2) == 0
assert sp.denom(G1) == 1 and sp.denom(G2) == 1
assert min(sp.Poly(HP6, u).monoms(), key=lambda m: m[0])[0] >= 0
assert min(sp.Poly(HQ18, u).monoms(), key=lambda m: m[0])[0] >= 0

# Solve the two membership rows for an unrestricted polynomial A2 of degree <=32.
cs = sp.symbols("c0:33")
A2gen = sum(cs[i] * s**i for i in range(33))
B2gen = sp.Rational(5, 2) * R**6 * A2gen + sp.Rational(15, 8) * R**2 * A1**2
hp = sp.expand(u**18*A2gen.subs(s, 1/u) - 7*u**20*A1.subs(s, 1/u)
               + 28*u**22*A0.subs(s, 1/u))
hq = sp.expand(u**54*B2gen.subs(s, 1/u) - 19*u**56*B1.subs(s, 1/u)
               + 190*u**58*B0.subs(s, 1/u))
lin_eqs = [sp.expand(e).coeff(u, j) for e in (hp, hq) for j in range(-100, 0)]
lin_eqs = [e for e in lin_eqs if e != 0]
solution = sp.linsolve(lin_eqs, cs)
expected = tuple(cs[i] for i in range(19)) + (sp.Integer(1568), sp.Integer(28)) + tuple(sp.Integer(0) for _ in range(12))
assert solution == {expected}

# The mandatory R4 row cannot hold with any polynomial A2,A3,A4.
# At r=2, ord(A0)=12, ord(A1)=2, hence ord(A1/A0)=-10.
# In B/B0=(A/A0)^(5/2), [z^4] has the unique most singular term
# binom(5/2,4)*(A1/A0)^4; all terms involving A2,A3,A4 have larger order.
assert sp.binomial(sp.Rational(5, 2), 4) == -sp.Rational(5, 128)
print("PASS low rows: R1, R2, J1, J2 and H^P_6, H^Q_18 for displayed A2")
print("Membership locus: A2=sum(c_i*s^i,i=0..18)+1568*s^19+28*s^20")
print("H^P_6 degree:", sp.degree(HP6, u), "H^Q_18 degree:", sp.degree(HQ18, u))
print("R4 obstruction: B4 has order -10 at s=2 for every polynomial A2,A3,A4")
print("R28 same-array equation would be [z^28](B^2-A^5)=G2; no polynomial array reaches it")
