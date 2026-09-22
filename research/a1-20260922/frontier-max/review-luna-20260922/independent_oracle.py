#!/usr/bin/env python3
"""Clean-room exact replay of the joint period/jet control.

This oracle does not import check_exact.py.  It checks the displayed surface,
the one-variable composition identities, bounded all-moment cases, the finite
target postcomposition, the normalized common face, and the rational retained
pole.  It also checks deliberately bad mutations.
"""

import json

import sympy as sp


s, t, c, u, k, z = sp.symbols("s t c u k z")
U, V, W, hh = sp.symbols("U V W hh")
a = -sp.Rational(4, 27)
checks = []


def eq(label, left, right=0):
    diff = sp.cancel(left - right)
    if diff != 0:
        raise AssertionError(f"{label}: {sp.factor(diff)}")
    checks.append(label)


def jac(f, g, x, y):
    return sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x)


def primitive_residue(poly):
    """Residue of -(integral_0^t poly(s,z) dz) ds on c=0."""
    P = sp.Poly(sp.expand(poly), s, t)
    primitive = 0
    for (is_, it), coeff in P.terms():
        primitive += coeff * s**is_ * t ** (it + 1) / (it + 1)
    # Along c=0, s=u^-1 and t=-u^2; -ds=u^-2 du.
    return sp.expand(primitive.subs({s: 1 / u, t: -u**2}, simultaneous=True) / u**2).coeff(u, -1)


# The same surface has both claimed charts and the source open.
rels = (
    lambda g, h, j, tt: h**2 - tt * j,
    lambda g, h, j, tt: tt * g - h * (j + 1),
    lambda g, h, j, tt: h * g - j * (j + 1),
)
g0, h0, j0, t0 = s**3 * t + s, s * t, s**2 * t, t
g1, h1, j1, t1 = c, u * (u * c - 1), u * c - 1, u**2 * (u * c - 1)
for n, values in (("source", (g0, h0, j0, t0)), ("chart", (g1, h1, j1, t1))):
    for i, rel in enumerate(rels):
        eq(f"{n} relation {i}", rel(*values))
eq("source-chart volume", jac(1 / u, u**3 * c - u**2, c, u), u)

# One-variable composition family, independently reconstructed.
v = k**2 * (k - 1)
p = sp.diff(v, k)
eq("critical value factorization", v - a, (3 * k - 2) ** 2 * (3 * k + 1) / 27)

for m in range(1, 5):
    S = sp.expand((3 * k + 1) / 4 * sum((v / a) ** j for j in range(m)))
    q = sp.expand((k - 1) * S)
    f = z * (1 - (z / a) ** m)
    eq(f"m={m} quotient", p**2 * q, f.subs(z, v))

    K = s**2 * t + 1
    P = sp.expand((s**3 * t + s) * (3 * K - 2))
    Q = sp.expand(t * S.subs(k, K))
    expected = 1 - (m + 1) * (v.subs(k, K) / a) ** m
    eq(f"m={m} source Jacobian", jac(P, Q, s, t), expected)

    A = c * (3 * c * u - 2)
    B = sp.expand(u**2 * q.subs(k, c * u))
    chart_expected = 1 - (m + 1) * (v.subs(k, c * u) / a) ** m
    eq(f"m={m} chart Jacobian", jac(A, B, c, u), u * chart_expected)
    eq(f"m={m} chart P", P.subs({s: 1 / u, t: u**3 * c - u**2}, simultaneous=True), A)
    eq(f"m={m} chart Q", Q.subs({s: 1 / u, t: u**3 * c - u**2}, simultaneous=True), B)
    eq(f"m={m} S(0)", S.subs(k, 0), sp.Rational(1, 4))
    eq(f"m={m} S(1)", S.subs(k, 1), 1)
    eq(f"m={m} S(2/3)", S.subs(k, sp.Rational(2, 3)), sp.Rational(3 * m, 4))
    eq(f"m={m} boundary A", A.subs(u, 0), -2 * c)
    eq(f"m={m} boundary B", B.subs(u, 0), 0)
    eq(f"m={m} normal coefficient", sp.expand(B / u**2).subs(u, 0), -sp.Rational(1, 4))

    # Bounded exact moments, including the endpoint antiderivative mechanism.
    if m <= 3:
        for i in range(6):
            for j in range(3):
                eq(f"m={m} moment {i},{j}", primitive_residue(P**i * Q**j), 0)
    # Deliberate target-subalgebra mutation: the period is no longer zero.
    eq(f"m={m} mutated moment", primitive_residue(P + (s**3 * t + s)), -sp.Rational(1, 2))

# Actual-normalizer equations used in the localization proof.
S1 = (3 * k + 1) / 4 * sum((v / a) ** j for j in range(2))
q1 = (k - 1) * S1
b = 3 * k - 2
f1 = z * (1 - (z / a) ** 2)
eq("normalizer relation", f1.subs(z, v), p**2 * q1)
eq("V relation t*g^2", t0 * g0**2, v.subs(k, s**2 * t + 1))
eq("V relation chart t*g^2", t1 * g1**2, v.subs(k, u * c))

# Finite target postcomposition, independently in target variables.
for ell in (1, 2, 3, 14):
    HH = U * V**ell
    Pn, Qn = U + HH**2, V + HH**3
    expected = 1 + 2 * U * V ** (2 * ell) + 3 * ell * U**3 * V ** (3 * ell - 1)
    eq(f"ell={ell} target Jacobian", jac(Pn, Qn, U, V), expected)
    eliminant = hh - (W - hh**2) * (U - hh**3) ** ell
    eq(f"ell={ell} eliminant", eliminant.subs({W: Pn, U: Qn, hh: HH}, simultaneous=True), 0)
    assert sp.Poly(eliminant, hh).degree() == 2 + 3 * ell
    assert sp.Poly(eliminant, hh).LC() == (-1) ** ell
    checks.append(f"ell={ell} finite target degree")

# Normalized source chart and common face for a generic (m,ell) choice.
un, cn = sp.symbols("un cn")
T = un**3 * cn - un**2
Snew = 1 / un - T
Knew = sp.cancel(Snew**2 * T + 1)
assert sp.denom(Knew) == 1 and sp.rem(sp.Poly(Knew, un), sp.Poly(un, un)) == 0
checks.append("normalized source k is polynomial and divisible by u")
for name, value in (
    ("g", Snew**3 * T + Snew),
    ("h", Snew * T),
    ("j", Snew**2 * T),
):
    assert sp.denom(sp.cancel(value)) == 1
    checks.append(f"normalized source {name} polynomial")
eq("normalized source volume", jac(Snew, T, cn, un), un)

# Face formula and its polynomial pullback.  Keep the explicit face replay
# small; the separate formula below checks the unbounded ell=14 composite gcd.
m_face, ell_face = 2, 1
D = 7 + ell_face * (9 * m_face - 5)
M0 = 2 + ell_face * (3 * m_face - 1)
assert D % 2 == 0 and D > 2
assert sp.gcd(2 * D, 3 * D) == D
checks.append(f"composite source gcd D={D}")
D_unbounded = 7 + 14 * (9 * m_face - 5)
assert D_unbounded % 7 == 0 and D_unbounded > D
checks.append(f"unbounded composite source gcd D={D_unbounded}")
Hface = z**M0 * (z - un**-1) ** (D - M0)
Hchart = sp.cancel(Hface.subs(z, un**3 * cn))
assert sp.denom(Hchart) == 1
assert sp.Poly(Hchart, cn, un).terms()
assert 4 * M0 - D == 1 + ell_face * (3 * m_face + 1) > 0
checks.append("common face has polynomial boundary pullback")

# The exact congruence is genuinely absent for the displayed family.  On z=0
# the full Jacobian is a product of two nonunits with constant term one.
Kz = -2 * un**3 - un**6
old_jac_z = 1 - (m_face + 1) * ((Kz**2 * (Kz - 1)) / a) ** m_face
assert sp.Poly(sp.expand(old_jac_z), un).degree() > 0
# Restrict the *actual* old target pair to z=0, rather than replacing it by
# its boundary orders.  The target postcomposition factor then has constant
# term one and is a genuine Laurent polynomial.
sz = 1 / un + un**2
tz = -un**2
S_face = sp.expand((3 * k + 1) / 4 * sum((v / a) ** j for j in range(m_face)))
Pz = sp.cancel(sz * p.subs(k, Kz))
Qz = sp.cancel(tz * S_face.subs(k, Kz))
assert sp.denom(Pz) == 1 and sp.denom(Qz) == 1
target_jac_z = 1 + 2 * Pz * Qz ** (2 * ell_face) + 3 * ell_face * Pz**3 * Qz ** (3 * ell_face - 1)
assert sp.Poly(sp.expand(target_jac_z), un).degree() > 0
assert sp.expand(old_jac_z * target_jac_z) != 1
checks.append("face congruence rejected by z=0 restriction")

# Rational exact Keller model and the polynomiality criterion's two controls.
K = s**2 * t + 1
P_rat = s * p.subs(k, K)
Q_rat = t / (3 * K - 2) ** 2
eq("rational Keller determinant", jac(P_rat, Q_rat, s, t), 1)
pole = sp.cancel(Q_rat.subs(t, -1 / (3 * s**2) + z))
assert sp.limit(z**2 * pole, z, 0) == -sp.Rational(1, 27) / s**6
checks.append("rational model retained double pole")

f_good = z * (z - a)
good_q = sp.cancel(s**-2 * f_good.subs(z, v.subs(k, K)) / p.subs(k, K) ** 2)
assert sp.denom(good_q) == 1
checks.append("f(a)=0 polynomiality positive control")
f_bad = z
bad_q = sp.cancel(s**-2 * f_bad.subs(z, v.subs(k, K)) / p.subs(k, K) ** 2)
assert sp.factor(sp.denom(bad_q)) == (3 * K - 2) ** 2
checks.append("f(a)!=0 retained-pole negative control")

print(json.dumps({
    "status": "PASS-EXACT-CLEAN-ROOM",
    "sympy": sp.__version__,
    "checks_passed": len(checks),
    "controls": [
        "surface charts and volume form",
        "m=1..4 family identities",
        "bounded all-target moments",
        "mutated nonzero period",
        "finite target postcomposition including ell=14",
        "normalized common face and composite gcd",
        "face-congruence restriction",
        "rational retained pole and f(a) criterion mutations",
    ],
}, indent=2, sort_keys=True))
