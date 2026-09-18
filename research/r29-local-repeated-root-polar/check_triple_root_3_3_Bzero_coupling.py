#!/usr/bin/env python3
"""Exact scoped certificate for the [3,3], B=0 coupling obstruction."""
from __future__ import annotations

import sympy as sp


u, a, h = sp.symbols("u a h")
c = a + h
c0, c1, c2 = sp.symbols("c0 c1 c2")
rho, w = sp.symbols("rho w")

# Literal global opposite face and packet-13 C band.
A = sp.expand((u - a) ** 3 * (u - c) ** 3)
P = sp.Poly(A, u, domain=sp.QQ.frac_field(a, h))
a2 = P.coeff_monomial(u**2)
a3 = P.coeff_monomial(u**3)
a4 = P.coeff_monomial(u**4)
a5 = P.coeff_monomial(u**5)
C = sp.expand(c0 + c1 * u + c2 * u**2 - 2 * a4 * u**3 - 2 * a5 * u**4 - 2 * u**5)
Cp = sp.diff(C, u)
C2p = sp.diff(C, u, 2) / 2

# Both local C0 jets vanish.  Eliminate the two global low coefficients.
low = sp.solve(
    [sp.Eq(C.subs(u, a), 0), sp.Eq(C.subs(u, c), 0)],
    (c0, c1),
    dict=True,
)[0]
Cpa = sp.factor(Cp.subs(u, a).subs(low))
Cpc = sp.factor(Cp.subs(u, c).subs(low))
C2a = sp.factor(C2p.subs(u, a).subs(low))
C2c = sp.factor(C2p.subs(u, c).subs(low))

assert sp.factor(
    Cpa - h * (38 * a**3 + 56 * a**2 * h + 22 * a * h**2 - c2 + 2 * h**3)
) == 0
assert sp.factor(
    Cpc + h * (38 * a**3 + 58 * a**2 * h + 24 * a * h**2 - c2 + 2 * h**3)
) == 0

# Exact generic simple-tangent k2 formula for B=0 at an actual triple root.
aa, dd, ee, ff, C2loc, ww = sp.symbols("aa dd ee ff C2loc ww")
k2_generic = (
    -C2loc**2 * ww**4
    - 4 * C2loc * ee * ww**2
    - 3 * C2loc * ff * ww**4
    - 6 * aa**3 * ff * ww**4
    + 3 * aa**2 * dd * ff * ww**4
    - 6 * aa**2 * ff * ww**2
    + 6 * aa * dd * ff * ww**2
    + 3 * dd * ff
    - 4 * ee**2
    - 6 * ee * ff * ww**2
    - 3 * ff**2 * ww**4
) / (3 * ff)

# Recompute the same coefficient directly from the literal local family.  The
# common tangent has C1=-3f/w^2 and lambda=2f/w^3; this source-level replay
# prevents the compact displayed formula from becoming an unchecked input.
v, z, sig = sp.symbols("v z sig")
loc_c0, loc_c1 = sp.symbols("loc_c0 loc_c1")
loc_C = sp.expand(
    loc_c0
    + loc_c1 * v
    + C2loc * v**2
    + (-2 * aa**2 + 2 * aa * dd - 2 * ee) * v**3
    + (2 * aa - 2 * dd) * v**4
    - 2 * v**5
)
loc_D = sp.symbols("loc_lambda")
loc_E = sp.expand(
    (-loc_c1 + aa * C2loc + aa**4 - aa**2 * ee + 2 * aa * ff)
    + (-C2loc - 2 * aa**3 + aa**2 * dd - ff) * v
    + (3 * aa**2 - 2 * aa * dd + ee) * v**2
    + (-2 * aa + dd) * v**3
    + v**4
)
loc_A = v**3 * (v**3 + dd * v**2 + ee * v + ff)
loc_Psi = sp.expand(loc_A + sig**2 * loc_C + sig**3 * loc_D + sig**4 * loc_E)
loc_F = sp.diff(loc_Psi, v)
loc_G = sp.expand(4 * loc_Psi - sig * sp.diff(loc_Psi, sig))
loc_K = sp.cancel(loc_F.subs(sig, v * z) / v**2)
loc_H = sp.cancel(loc_G.subs(sig, v * z) / v**3)
common = {loc_c0: 0, loc_c1: -3 * ff / ww**2, loc_D: 2 * ff / ww**3}
loc_K = sp.expand(loc_K.subs(common))
loc_H = sp.expand(loc_H.subs(common))
point = {v: 0, z: ww}
H_z = sp.diff(loc_H, z).subs(point)
H_v = sp.diff(loc_H, v).subs(point)
q1 = sp.factor(-H_v / H_z)
q2 = sp.factor(
    -(
        sp.diff(loc_H, z, 2).subs(point) * q1**2 / 2
        + sp.diff(loc_H, z, v).subs(point) * q1
        + sp.diff(loc_H, v, 2).subs(point) / 2
    )
    / H_z
)
direct_k2 = sp.factor(
    sp.diff(loc_K, z).subs(point) * q2
    + sp.diff(loc_K, z, 2).subs(point) * q1**2 / 2
    + sp.diff(loc_K, z, v).subs(point) * q1
    + sp.diff(loc_K, v, 2).subs(point) / 2
)
assert sp.factor(direct_k2 - k2_generic) == 0

k2a = sp.factor(k2_generic.subs(
    {aa: a, dd: -3 * h, ee: 3 * h**2, ff: -h**3, C2loc: C2a, ww: w}
))
k2c = sp.factor(k2_generic.subs(
    {aa: c, dd: 3 * h, ee: 3 * h**2, ff: h**3, C2loc: C2c, ww: rho * w}
))

# C'(a)=3 h^3/w^2 solves c2 on the legal w!=0 chart.
c2_solution = sp.solve(sp.Eq(Cpa, 3 * h**3 / w**2), c2, dict=True)[0][c2]
assert sp.factor(
    c2_solution
    - (38 * a**3 + 56 * a**2 * h + 22 * a * h**2 + 2 * h**3 - 3 * h**2 / w**2)
) == 0

# The C'(c) condition becomes E after the same substitution.
E_raw = sp.together((Cpc + 3 * h**3 / (rho**2 * w**2)).subs(c2, c2_solution))
E_num, _ = sp.fraction(E_raw)
E = 2 * a * (a + h) * rho**2 * w**2 + 3 * h * (rho**2 - 1)
assert sp.factor(E_num / (-h**2 * E)) == 1

Ka_num = sp.together(k2a.subs(c2, c2_solution)).as_numer_denom()[0]
Kc_num = sp.together(k2c.subs(c2, c2_solution)).as_numer_denom()[0]
Erho = rho**3 + 1

# Reduce only by the exact root-ratio equation rho^3+1=0.
Ka_red = sp.Poly(Ka_num, rho, domain=sp.QQ[a, h, w]).rem(
    sp.Poly(Erho, rho, domain=sp.QQ[a, h, w])
).as_expr()
Kc_red = sp.Poly(Kc_num, rho, domain=sp.QQ[a, h, w]).rem(
    sp.Poly(Erho, rho, domain=sp.QQ[a, h, w])
).as_expr()

# Exact characteristic-zero Groebner certificate.
GB = sp.groebner(
    [Erho, E, Ka_red, Kc_red], rho, w, a, h, order="grevlex", domain=sp.QQ
)
assert sp.factor(GB.reduce(h**5 * w**2)[1]) == 0
assert sp.factor(GB.reduce(h**4 * (rho + 1))[1]) == 0

# Explicit legal saturation by h*w is also unit.
z = sp.symbols("z")
GB_sat = sp.groebner(
    [Erho, E, Ka_red, Kc_red, z * h * w - 1],
    rho, w, a, h, z,
    order="grevlex",
    domain=sp.QQ,
)
assert any(sp.factor(poly.as_expr() - 1) == 0 for poly in GB_sat.polys)

print("PASS R29 [3,3] B=0 coupled k2 obstruction")
print("legal simultaneous k2=0 system has Groebner consequence h^5*w^2")
print("saturation by h*w is the unit ideal over Q")
print("therefore at least one root has I<=8; reviewed other-root bound I<=14")
print("coupled B=0 total bound: 22 < 24")
print("scope: fixed packet-13 q=3, ell=0, r=2 [3,3], B=0 only")
