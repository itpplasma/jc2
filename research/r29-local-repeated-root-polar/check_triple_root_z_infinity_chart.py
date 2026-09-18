#!/usr/bin/env python3
"""Exact scoped repair of note 05's omitted triple-root tangent at infinity."""
import sympy as s

v, S, z, t = s.symbols("v S z t")
a, d, e, f, b, C2 = s.symbols("a d e f b C2")

# Literal position-honest triple-root family with C0=C1=D0=0 and B=b*v^2.
A = v**3 * (v**3 + d*v**2 + e*v + f)
B = b*v**2
C = (C2*v**2 + (-2*a**2 + 2*a*d - 2*e)*v**3
     + (2*a - 2*d)*v**4 - 2*v**5)
D = -b*v
E = ((a*C2 + a**4 - a**2*e + 2*a*f)
     + (-C2 - 2*a**3 + a**2*d - f)*v
     + (3*a**2 - 2*a*d + e)*v**2
     + (-2*a + d)*v**3 + v**4)
Psi = s.expand(A + S*B + S**2*C + S**3*D + S**4*E)
F = s.diff(Psi, v)
G = s.expand(4*Psi - S*s.diff(Psi, S))

# Finite z=s/v chart: the two strict transforms have no common finite root,
# but this chart alone does not see z=infinity.
K = s.cancel(F.subs(S, v*z) / v**2)
H = s.cancel(G.subs(S, v*z) / v**3)
assert s.factor(K.subs(v, 0) - (3*f + 2*b*z)) == 0
assert s.factor(H.subs(v, 0) - (4*f + 3*b*z)) == 0
zk = -3*f / (2*b)
assert s.factor(H.subs({v: 0, z: zk}) + f/2) == 0

# Projective tangent z=infinity: v=s^2*t.
Finf = s.cancel(F.subs(v, S**2*t) / S**3)
Ginf = s.cancel(G.subs(v, S**2*t) / S**5)
assert s.factor(Finf.subs(S, 0) - b*(2*t - 1)) == 0
assert s.factor(Ginf.subs(S, 0) - b*t*(3*t - 1)) == 0
assert s.factor(Ginf.subs({S: 0, t: s.Rational(1, 2)}) - b/4) == 0

# Concrete legal witness: lambda=D0-a*b=-1, and the full local resultant has
# exactly order eight at the omitted tangent.
witness = {a: 1, d: 0, e: 0, f: 1, b: 1, C2: 0}
Fw = s.expand(F.subs(witness))
Gw = s.expand(G.subs(witness))
resultant = s.Poly(s.resultant(Fw, Gw, v), S, domain=s.QQ)
assert min(mon[0] for mon, _ in resultant.terms()) == 8
assert resultant.coeff_monomial(S**8) != 0

print("PASS triple-root z=infinity chart repair")
print("C1=D0=0 legal stratum: finite contribution 3 + infinity contribution 5 = I=8")
print("witness leakage lambda=-1; resultant order in s: 8")
print("scope: omitted local tangent only; no partition-level or JC2 claim")
