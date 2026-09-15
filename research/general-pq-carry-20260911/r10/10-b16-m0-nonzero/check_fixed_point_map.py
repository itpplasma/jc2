#!/usr/bin/env python3
"""Exact symbolic checks for R10-10 note 07.

This checker verifies algebraic identities only.  It does not assert source-fibre
emptiness and it does not replace the all-d argument written in the note.
"""

import sympy as sp


def must_zero(name, expr):
    value = sp.factor(sp.together(expr))
    if value != 0:
        raise AssertionError(f"{name}: {value}")
    print(f"PASS {name}")


z, y, xi, u, Q, w, qp = sp.symbols("z y xi u Q w qp", nonzero=True)
b = xi**2
m = u * xi

P = z**4 + u*z**3 - z**2 + u*z
C = z**3 + u*z**2 - z + u

# 1. Exact cleared fixed-point identity q^4 (y-phi(y)) = y D.
D = Q**4 - 2*m*Q**3 + 4*b*y*Q**2 - 8*m*b*y**2*Q - 16*b**2*y**3
zz = 2*xi*y/Q
Pzz = zz**4 + u*zz**3 - zz**2 + u*zz
must_zero("cleared fixed-point identity", Q**4*(y-Pzz) - y*D)

# 2. Multiplier identity at a source-branch intersection R(z)=0.
Qsrc = 2*xi*C
Pp = sp.diff(P, z)
Cp = sp.diff(C, z)
Rp = Pp*qp - 2*xi*Cp
phi_prime_on_branch = Pp * 2*xi*(Qsrc-P*qp) / Qsrc**2
must_zero(
    "fixed-point multiplier identity",
    1-phi_prime_on_branch - z**2*Rp/(2*xi*P),
)

# 3. Pulled-back differential discriminant identity.
ys, qs = sp.symbols("ys qs")
Dgeneric = (
    qs**4 - 2*m*qs**3 + 4*b*ys*qs**2
    - 8*m*b*ys**2*qs - 16*b**2*ys**3
)
Dys = sp.diff(Dgeneric, ys)
Dqs = sp.diff(Dgeneric, qs)
Dprime_source = sp.expand(
    Dys.subs({ys: P, qs: Qsrc}) + Dqs.subs({ys: P, qs: Qsrc})*w
)
Lsrc = 3*Qsrc**2 - 3*m*Qsrc + 2*b*P
S0 = 6*z**3 + 6*u*z**2 - 5*z + 3*u
rhs = (
    4*xi**4*C**2*S0**2
    + 48*xi**3*z*C**3*(Pp*w - 2*xi*Cp)
)
must_zero(
    "source-curve discriminant identity",
    Lsrc**2 + 6*P*Dprime_source - rhs,
)

# 4. Marked-origin residue of omega = 2 xi P/(z^2 R) dz.
# At z=0, R(0)=-m and P=u z+O(z^2), hence residue -2.
R0 = -m
P_linear = u
res0 = sp.simplify(2*xi*P_linear/R0)
if res0 != -2:
    raise AssertionError(f"origin residue: {res0}")
print("PASS origin residue = -2")

print("4 PASS, 0 FAIL")
