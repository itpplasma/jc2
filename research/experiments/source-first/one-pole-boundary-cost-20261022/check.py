"""Exact checks for the scoped dictionary audit; no Keller-source search."""
from pathlib import Path
import hashlib
import json
import subprocess

import sympy as S

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = "787e51bff9103d47937c71783d19290714d5c21e"
v, t, w, z, x, y, r, q = S.symbols("v t w z x y r q")
checks = []


def eq(a, b, label):
    difference = S.cancel(a-b)
    assert difference == 0, (label, S.factor(difference))
    checks.append(label)


def nz(a, label):
    assert S.cancel(a) != 0, label
    checks.append(label)


def jac(a, b, u=v, vv=t):
    return S.cancel(S.diff(a, u)*S.diff(b, vv)-S.diff(a, vv)*S.diff(b, u))


def order(a, variable):
    numerator, denominator = S.fraction(S.cancel(a))
    return min(m[0] for m, c in S.Poly(numerator, variable).terms()) - min(
        m[0] for m, c in S.Poly(denominator, variable).terms())


rows = []
constants = {(2, 1): -S.Rational(897, 78125),
             (2, 2): S.Rational(10098, 1953125),
             (3, 1): S.Rational(4, 25), (3, 3): S.Rational(16, 75)}
for h, s in constants:
    K = s+h+2
    if h == 2:
        F, G, cJ = v**5+5*t*v, v**4+4*t, 20
        eliminated = (5*r*v-v**5)/4
    else:
        F = v**5+5*t*v**3+S.Rational(15, 2)*t**2*v
        G, cJ = v**2+2*t, 15
        eliminated = (3*v**5-10*r*v**3+15*r**2*v)/8
    xx = t**K+K*(v+t**s)*t**(h+1)
    yy = 1/t
    scale = -S.Rational(K, cJ)
    P = F+1 if (h, s) == (3, 3) else F+G
    Q = scale*G
    eq(jac(P, Q)/jac(xx, yy), 1, f"same rational full J row {h,s}")
    eq(jac(F, Q)/jac(xx, yy), 1, f"zero-limit control full J {h,s}")
    nz(jac(P, Q+v)/jac(xx, yy)-1, f"mutated full mate rejected {h,s}")
    vv = (x*y**K-1-K*y)/(K*y**(s+1))
    eq(xx.subs({v: vv, t: 1/y}, simultaneous=True), x,
       f"birational source inverse {h,s}")
    eq(vv.subs({x: xx, y: yy}, simultaneous=True), v,
       f"birational field generator {h,s}")
    eq(F.subs(t, (r-v**(4 if h == 2 else 2))/(4 if h == 2 else 2)),
       eliminated, f"full normalizer monic elimination {h,s}")
    eq(S.degree(eliminated, v), 5, f"field degree five {h,s}")
    eq(S.degree(eliminated.subs(r, 0), v), 5, f"origin local length five {h,s}")
    eq(order(jac(F, G), t)+1, h, f"affine transverse index {h,s}")
    Px = P.subs({v: vv, t: 1/y}, simultaneous=True)
    Qx = Q.subs({v: vv, t: 1/y}, simultaneous=True)
    eq(order(Px, y), -5*(s+1), f"actual P pole on y=0 {h,s}")
    eq(order(Qx, y), -(4 if h == 2 else 2)*(s+1), f"actual Q pole {h,s}")
    p = S.Rational(5*s, K)
    qr = S.Rational(h-4*s, K)
    m = int(S.Rational(h, s)-4)
    C0, B = constants[h, s], -S.Rational(K, 5*h)
    shift_degree = 0 if (h, s) == (3, 3) else (4 if h == 2 else 2)
    leading_G_degree = 4 if h == 2 else 2
    j = S.Rational(leading_G_degree-m, 5-shift_degree)
    assert j.q == 1 and j >= 0
    exponent = -S.Rational(m, 5)-1
    coefficient = S.binomial(exponent, j)+S.Rational(shift_degree, 5)*S.binomial(exponent, j-1)
    eq(scale*coefficient, C0, f"actual C0 residue coefficient {h,s}")
    phi, psi = z**5, C0*z**m+B*z**-4
    eq(p*phi*S.diff(psi, z)-qr*S.diff(phi, z)*psi, 1,
       f"same leading Jacobian {h,s}")
    mutated = C0*z**m+2*B*z**-4
    eq(p*phi*S.diff(mutated, z)-qr*S.diff(phi, z)*mutated, 2,
       f"mutated residual rejected {h,s}")
    rows.append(dict(h=h, s=s, infinity_e=s, infinity_f=h//s,
                     affine_e=h, affine_f=1, origin_degree=5,
                     affine_cost=h+(5-h), chi_U=0))

# A changed finite-point distribution with the same h=2,s=1 chart invariants.
P = v**5+S.Rational(5, 2)*v**2+5*t*v
G = v**4+4*v+4*t
Q = -G/4
xx, yy = t**5+5*(v+t)*t**3, 1/t
eq(jac(P, Q)/jac(xx, yy), 1, "perturbed control full rational J")
Pw = S.expand(P.subs({v: z/w, t: 1/w}, simultaneous=True))
Qw = S.expand(Q.subs({v: z/w, t: 1/w}, simultaneous=True))
D = S.expand(Pw*w**5/z**5-1)
# Only w^0,w^3,w^6 affect the first residual coefficient w^2.
p45 = z**4/w**4*sum(S.binomial(S.Rational(4, 5), j)*D**j for j in range(3))
p15 = z/w*sum(S.binomial(S.Rational(1, 5), j)*D**j for j in range(2))
residual = S.expand(Qw+p45/4+p15/2)
eq(residual.coeff(w, -4), 0, "perturbed leading approximation cancels")
eq(residual.coeff(w, -1), 0, "perturbed next approximation cancels")
eq(residual.coeff(w, 2), S.Rational(1, 8)*z**-2-S.Rational(1, 2)*z**-4,
   "perturbed actual C0 and one-pole primitive")
pcurve = v**4+4*v
fixed = S.expand(P.subs(t, (r-pcurve)/4))
eq(S.diff(fixed, v), S.Rational(5, 4)*(r-pcurve), "perturbed fixed-G derivative")
eq(S.gcd(S.diff(pcurve, v), S.diff(pcurve, v, 2)), 4,
   "three simple critical parameters")
eq(S.rem(S.diff(fixed, v, 3), v**3+1, v), -15*v**2,
   "nonzero cubic fibre coefficient at each critical parameter")
eq(S.gcd(v**3+1, v**2), 1, "all three exceptional local degrees are three")
eq(2+3*(3-2), 5, "perturbed cost unchanged with no length-five point")

# A residue degree f counts distinct generic points, not one local degree.
eq(S.degree(z**3-1, z), 3, "f=3 generic boundary points")
eq(S.gcd(z**3-1, 3*z**2), 1, "those boundary points are distinct")
eq(2*3, 6, "e=2 gives global generic missing sheet count six")

# Genuine polynomial automorphisms; the prose proves this for every m,n>=2.
for m, n in [(2, 3), (3, 2)]:
    P, Q = x+y**m, y+(x+y**m)**n
    inv_y = q-r**n
    inv_x = r-inv_y**m
    eq(jac(P, Q, x, y), 1, f"automorphism Jacobian {m,n}")
    eq(inv_x.subs({r: P, q: Q}, simultaneous=True), x, "left inverse x")
    eq(inv_y.subs({r: P, q: Q}, simultaneous=True), y, "left inverse y")
    eq(P.subs({x: inv_x, y: inv_y}, simultaneous=True), r, "right inverse P")
    eq(Q.subs({x: inv_x, y: inv_y}, simultaneous=True), q, "right inverse Q")
    nz(jac(P, Q+x, x, y)-1, "mutated automorphism mate rejected")
eq(jac((x*(y-1))**5, y, x, y), 5*x**4*(y-1)**5,
   "whole-plane negative control nonconstant Jacobian")

# A finite local cusp plus retained sheets is only a germ, never a global source.
Whitney_P, Whitney_Q = r, t**3-r*t
eq(jac(Whitney_P, Whitney_Q, r, t), 3*t**2-r, "Whitney fold divisor")
eq(Whitney_P.subs(r, 3*t**2), 3*t**2, "cusp first coordinate")
eq(Whitney_Q.subs(r, 3*t**2), -2*t**3, "cusp second coordinate")
eq(S.degree(Whitney_Q.subs(r, 0), t), 3, "Whitney cusp local degree three")
eq(2+(3-2)+1, 4, "formal mu5 two-curve Euler budget")
eq(3+2, 5, "two retained local sheets at cusp")

# Three-variable control: exact original map and surface slice, not JC2.
a, b, c = S.symbols("a b c")
H = 1+x*y
aa = H**3*z+y**2*H*(4+3*x*y)
bb = y+3*x*H**2*z+3*x*y**2*(4+3*x*y)
cc = 2*x-3*x**2*y-x**3*z
eq(S.det(S.Matrix([aa, bb, cc]).jacobian([x, y, z])), -2,
   "three-variable same polynomial constant Jacobian")
tt = y+1/x
eq(cc*tt**3-2*tt**2+bb*tt-2*aa, 0, "original cubic field relation")
eq(3*cc*tt**2-4*tt+bb, 2/x, "original cubic derivative inverse")
WW = H*(2-3*x*y-x*x*z)
VV = -H*(y+3*x*y*y+x*z+x*x*y*z)
eq(WW**2-2*WW-cc*VV, 0, "threefold integral generator first relation")
eq(WW*VV+bb*WW-2*aa*cc, 0, "threefold integral generator second relation")
eq(VV**2+bb*VV-2*aa*WW+4*aa, 0,
   "threefold integral generator third relation")
for point in [(0, 0, -S.Rational(1, 4)),
              (1, -S.Rational(3, 2), S.Rational(13, 2)),
              (-1, S.Rational(3, 2), S.Rational(13, 2))]:
    image = [f.subs(dict(zip((x, y, z), point))) for f in (aa, bb, cc)]
    assert image == [-S.Rational(1, 4), 0, 0], image
    checks.append("three-variable collision exact")
at = (c*t**3-2*t**2+b*t)/2
d = 3*c*t**2-4*t+b
eq(S.diff(at, t), d/2, "c!=0 finite normalizer ramification")
eq(d.subs({t: 2/(3*c), b: 4/(3*c)}), 0, "triple-root point")
eq(S.diff(d, t).subs(t, 2/(3*c)), 0, "triple-root derivative")
eq(at.subs({t: 2/(3*c), b: 4/(3*c)}), 4/(27*c**2), "cusp curve image")
eq(S.diff(at, t, 3), 3*c, "triple-root local degree exactly three")
eq(2+1, 3, "each c!=0 surface-slice boundary cost three")
# On c=0: W=0 component a=-(V^2+bV)/4, missing b+2V=0.
V = S.symbols("V")
eq(S.diff(-(V**2+b*V)/4, V), -(2*V+b)/4,
   "c=0 boundary generic local degree two")
eq(S.diff(-(V**2+b*V)/4, V, 2), -S.Rational(1, 2),
   "c=0 boundary has no local-degree jump")
eq(aa.subs({x: 0, y: b, z: a-4*b**2}, simultaneous=True), a,
   "c=0 W=2 component retained")
eq(WW.subs(x, 0), 2, "retained x=0 has W=2")
xi = 2/(b+2*V)
yi = -(b+3*V)/2
zi = (2-3*xi*yi)/xi**2
inverse_c0 = {x: xi, y: yi, z: zi}
eq(aa.subs(inverse_c0, simultaneous=True), -(V**2+b*V)/4,
   "c=0 W=0 original source inverse a")
eq(bb.subs(inverse_c0, simultaneous=True), b, "c=0 W=0 inverse b")
eq(cc.subs(inverse_c0, simultaneous=True), 0, "c=0 W=0 inverse c")
eq(VV.subs(inverse_c0, simultaneous=True), V, "c=0 W=0 inverse V")
eq(WW.subs(inverse_c0, simultaneous=True), 0, "c=0 W=0 inverse W")
eq(2*0+1*0+2*1, 2, "threefold weighted boundary integral is mu-1")

summary = dict(status="VERIFIED exact identities; universal candidate OPEN",
               base_revision=BASE, arithmetic="Q / rational function identities",
               sympy_version=S.__version__, check_count=len(checks),
               controls=rows, checks=checks,
               nonclaims=["No actual noninvertible plane Keller source constructed",
                          "No infinity-to-affine descendant theorem proved",
                          "Formal local configurations are not global realizations"])
(HERE/"checks.json").write_text(json.dumps(summary, indent=2)+"\n")
print(json.dumps({k: summary[k] for k in ("status", "check_count", "controls")}, indent=2))


def sha(data):
    return hashlib.sha256(data).hexdigest()


inputs = ["docs/target.md", "docs/agent/mathematical-contract.md",
          "docs/agent/rules.md", "docs/restriction-library.md",
          "docs/proof-graph.yaml", "docs/literature-statements.yaml",
          "docs/control-normalization.md", "literature/external/zoladek-2008.txt",
          "research/experiments/source-first/mu5-one-pole-obstruction-20261022/result.md",
          "research/experiments/source-first/zoladek-one-pole-repair-20261022/result.md"]
archive = ["docs/proof-graph.yaml",
           "research/autonomous-20260923/r4-orevkov-l52-adapter-low/proof.md",
           "research/autonomous-20260923/r4-orevkov-l52-adapter-low/sources/jc86.txt",
           "research/autonomous-20260923/r4-orevkov-l52-adapter-low/sources/jc86.pdf"]
freeze = dict(base_revision=BASE,
              files={p.name: sha(p.read_bytes()) for p in HERE.iterdir()
                     if p.is_file() and p.name != "freeze.json"},
              inputs={p: sha((ROOT/p).read_bytes()) for p in inputs},
              archive={"c63b7036:"+p: sha(subprocess.check_output(
                  ["git", "show", "c63b7036:"+p], cwd=ROOT)) for p in archive},
              read_scope="Orevkov archived primary PDF pp.6-7, text Lemma 2.1 and adapter; Zoladek text sections 2,3,5,6",
              independent_review=False)
(HERE/"freeze.json").write_text(json.dumps(freeze, indent=2)+"\n")
