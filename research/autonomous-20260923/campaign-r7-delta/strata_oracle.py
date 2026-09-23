#!/usr/bin/env sage -python
"""Exact SymPy identities for the nodal-III* Delta stratification.

Run with ``timeout 120 sage -python strata_oracle.py``.  The oracle checks
polynomial identities and normalizations over Q; it does not infer topology
from a finite sample.
"""

import json
import sympy as s

x, b, z, u, t, w, e, v, r = s.symbols("x b z u t w e v r")
p = x * (x + 1) ** 2
d = 1 + b / 2
q = (x - b) * (x + d) ** 2

# The three true discriminant components in z=e^2.
A = b**3 + b**2 + 4 * z
B = b**3 + 2 * b**2 + 8 * z
T = (3 * b + 4) ** 3 + 108 * z

# Pairwise resultants: these are the only intersections of the three loci.
res_AB = s.factor(s.resultant(A, B, z))
res_AT = s.factor(s.resultant(A, T, z))
res_BT = s.factor(s.resultant(B, T, z))
assert s.expand(res_AB + 4 * b**3) == 0
assert s.expand(res_AT - 4 * (9 * b + 8) ** 2) == 0
assert s.expand(res_BT - 4 * (3 * b + 2) * (3 * b + 8) ** 2) == 0

# Intersections with e=0.
assert s.factor(A.subs(z, 0)) == b**2 * (b + 1)
assert s.factor(B.subs(z, 0)) == b**2 * (b + 2)
assert s.factor(T.subs(z, 0)) == (3 * b + 4) ** 3

# Normalizations of A and T.
bA = -1 - 4 * u**2
eA = u * bA
zA = eA**2
bB = -2 - 2 * r**2
eB = -r * (1 + r**2)
zB = eB**2
bT = -36 * t**2 - s.Rational(4, 3)
eT = 108 * t**3
zT = eT**2
assert s.expand(A.subs({b: bA, z: zA})) == 0
assert s.expand(B.subs({b: bB, z: zB})) == 0
assert s.expand(T.subs({b: bT, z: zT})) == 0

# True pair-type exclusions on the normalizations.  The roots listed here
# have direct geometric meanings: coincidence, e=0, cusp, or a singularity
# collision (the tangency-at-node points).
assert s.factor(bA) == -4 * u**2 - 1
assert s.factor(eA) == -u * (4 * u**2 + 1)
A_open = u * (4 * u**2 + 1) * (12 * u**2 + 1) * (36 * u**2 + 1)
B_open = r * (1 + r**2) * (3 * r**2 + 2) * (3 * r**2 - 1)
T_open = t * (54 * t**2 + 1) * (81 * t**2 + 1) * (27 * t**2 - 1)

# Affine intersection polynomial after normalizing C1 by x=w^2,
# y=w^3+w.  It records branchwise finite intersection multiplicities.
I = (w**3 + w - e) ** 2 - (w**2 - b) * (w**2 + 1 + b / 2) ** 2
I_A = s.factor(I.subs({b: bA, e: eA}))
I_T = s.factor(I.subs({b: bT, e: eT}))
assert s.expand(I_A - (4 * u**2 + 1) * (w**2 + 1) * (12 * u**2 + 8 * u * w - 1) / 4) == 0
assert s.expand(I_T - 4 * (9 * t * w - 1) ** 2 * (81 * t**2 - 18 * t * w - 1) / 27) == 0

# Resultants in the x-projection.  Their additional collisions include the
# old projection-artifact loci; they are not used to define the true strata.
R = s.factor((p - q + z) ** 2 - 4 * z * p)
R_A = s.factor(R.subs({b: bA, z: zA}))
R_T = s.factor(R.subs({b: bT, z: zT}))
R_A_expected = bA**2 * (x + 1) ** 2 * (
    9 * bA**2 + 16 * bA * x + 24 * bA + 16 * x + 16
) / 16
R_T_expected = -s.Rational(16, 729) * (81 * t**2 * x - 1) ** 2 * (
    -6561 * t**4 + 324 * t**2 * x + 162 * t**2 - 1
)
assert s.expand(R_A - R_A_expected) == 0
assert s.expand(R_T - R_T_expected) == 0

# At A, the smooth C2 tangent at the fixed C1 node would coincide with a C1
# branch iff this numerator vanishes.  Modulo A it is b^3(9b+8), exactly the
# origin and N1/T collision removed from A-open.
tangent_numerator = b**2 * (4 + 3 * b) ** 2 + 64 * z
assert s.expand(tangent_numerator.subs(z, -(b**3 + b**2) / 4) - b**3 * (9 * b + 8)) == 0

# The moving node of C2 is on C1 iff B=0.  Thus on A, it is free except at
# A intersect B, the coincident origin.
n2x = -1 - b / 2
assert s.factor(8 * (z - n2x * (n2x + 1) ** 2)) == B

# Projective infinity.  With u_inf=X/Y and v=Z/Y, solve each smooth branch
# as v(u_inf); their contact order is 6 precisely when e != 0.
ui, bi, ei = s.symbols("ui bi ei")
v1 = ui**3 + 2 * ui**5 + 5 * ui**7
v2 = ui**3 + 2 * ui**5 + 2 * ei * ui**6 - (bi - 2) * (3 * bi + 10) * ui**7 / 4
F1inf = v1 - ui * (ui + v1) ** 2
F2inf = (1 - ei * v2) ** 2 * v2 - (ui - bi * v2) * (ui + (1 + bi / 2) * v2) ** 2
assert s.series(F1inf, ui, 0, 8).removeO().expand() == 0
assert s.series(F2inf, ui, 0, 8).removeO().expand() == 0
assert s.expand(v2 - v1 - (2 * ei * ui**6 - bi * (3 * bi + 4) * ui**7 / 4)) == 0

# Swapping the two components: c=1+3b/2 and a local square root of c^3
# give b'=-b/c, z'=z/c^3.  It exchanges A and B and preserves T.
c = 1 + 3 * b / 2
bp = -b / c
zp = z / c**3
assert s.factor(A.subs({b: bp, z: zp}) - B / (2 * c**3)) == 0
assert s.factor(B.subs({b: bp, z: zp}) - 2 * A / c**3) == 0
assert s.factor(T.subs({b: bp, z: zp}) - T / c**3) == 0

# Anchor points are exact rational points in the declared parameter strata.
assert (bA.subs(u, -1), eA.subs(u, -1)) == (-5, 5)
assert (bT.subs(t, s.Rational(1, 3)), eT.subs(t, s.Rational(1, 3))) == (
    -s.Rational(16, 3), 4
)
assert A_open.subs(u, -1) != 0
assert T_open.subs(t, s.Rational(1, 3)) != 0

out = {
    "resultants_z": {"A_B": str(res_AB), "A_T": str(res_AT), "B_T": str(res_BT)},
    "e_zero": {
        "A": str(s.factor(A.subs(z, 0))),
        "B": str(s.factor(B.subs(z, 0))),
        "T": str(s.factor(T.subs(z, 0))),
    },
    "A_normalization": {"b": str(bA), "e": str(eA), "open_polynomial": str(A_open)},
    "B_normalization": {"b": str(bB), "e": str(eB), "open_polynomial": str(B_open)},
    "A_intersections_on_C1_normalization": str(I_A),
    "T_normalization": {"b": str(bT), "e": str(eT), "open_polynomial": str(T_open)},
    "T_intersections_on_C1_normalization": str(I_T),
    "x_projection_resultants": {"A": str(R_A), "T": str(R_T)},
    "infinity_contact": str(s.expand(v2 - v1)),
    "anchors": {"A": ["-5", "5"], "T": ["-16/3", "4"]},
    "all_assertions": "PASS",
}
print(json.dumps(out, indent=2))
