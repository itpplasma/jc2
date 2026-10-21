#!/usr/bin/env python3
"""Exact replay of intake controls, not a search for Keller counterexamples."""
import json
from pathlib import Path
import sympy as s

HERE = Path(__file__).resolve().parent
checks = []


def zero(f):
    return s.cancel(f) == 0


def record(name, condition, scope):
    if not condition:
        raise AssertionError(name)
    checks.append({"name": name, "status": "VERIFIED", "scope": scope})


def jac(f, g, x, y):
    return s.diff(f, x)*s.diff(g, y)-s.diff(f, y)*s.diff(g, x)


x, y, z = s.symbols("x y z")
# docs/control-normalization.md:9-19, actual three-variable source.
h = 1+x*y
c3 = (h**3*z+y**2*h*(4+3*x*y),
      y+3*x*h**2*z+3*x*y**2*(4+3*x*y),
      2*x-3*x**2*y-x**3*z)
record("C3 constant determinant", zero(s.Matrix(c3).jacobian((x,y,z)).det()+2),
       "three-variable polynomial control only")
points = [(0,0,-s.Rational(1,4)),
          (1,-s.Rational(3,2),s.Rational(13,2)),
          (-1,s.Rational(3,2),s.Rational(13,2))]
for i, point in enumerate(points):
    image = tuple(s.expand(f).subs(dict(zip((x,y,z), point))) for f in c3)
    record(f"C3 collision {i}", image == (-s.Rational(1,4),0,0),
           "three distinct source points, same exact image")
bad = (c3[0], c3[1], c3[2]+y)
record("C3 mutation loses fixed determinant",
       not zero(s.Matrix(bad).jacobian((x,y,z)).det()+2),
       "deliberate mutation must be rejected")

# Unrestricted-degree two-shear family: numerical exponents are calibrations;
# the symbolic all-m,k proof is the triangular chain rule in result.md.
for m, k in [(2,3),(3,2),(5,2)]:
    p, q = x+y**m, y+(x+y**m)**k
    record(f"two-shear J m={m},k={k}", zero(jac(p,q,x,y)-1),
           "genuine plane polynomial automorphism")
    a,b = s.symbols("a b")
    ix,iy = a-(b-a**k)**m, b-a**k
    for label, value in [
        ("inverse x", ix.subs({a:p,b:q}, simultaneous=True)-x),
        ("inverse y", iy.subs({a:p,b:q}, simultaneous=True)-y),
        ("forward p", p.subs({x:ix,y:iy}, simultaneous=True)-a),
        ("forward q", q.subs({x:ix,y:iy}, simultaneous=True)-b)]:
        record(f"two-shear {label} m={m},k={k}", zero(value),
               "four inverse compositions")
    f = s.diff(p,y)
    dp_f = jac(p,f,x,y)
    record(f"polar quotient action fails m={m},k={k}",
           s.rem(dp_f,f,y) != 0,
           "negative control for universal Hamiltonian quotient action")

drift_p,drift_q = y+(x+y**2)**2, x+y**2
record("moving-cover drift automorphism", zero(jac(drift_p,drift_q,x,y)+1),
       "fixed monic y-frame genuine automorphism")
record("moving-cover drift coefficient obstruction",
       s.Poly(drift_p,y).coeff_monomial(y**3)==0 and
       s.Poly(drift_p,y).coeff_monomial(y**2)==2*x,
       "shifted separated quartic would have shift zero then constant y^2 coefficient")

# RK tau_2 o (x+y^2,y) o tau_2, on its actual rational domain.
a = x**2+y**2/(4*x**2)
rp,rq = a**2, y/(4*x*a)
record("RK exact Jacobian one", zero(jac(rp,rq,x,y)-1),
       "rational etale control; not global polynomial membership")
record("RK denominator is genuine", s.denom(s.cancel(rq)) != 1,
       "fails polynomial extension on the same plane")
record("RK mutation doubles Jacobian", zero(jac(rp,2*rq,x,y)-2),
       "mutated pair fails the same J=1 identity")
u,v = s.symbols("u v")
record("RK radicand norm", zero((u-4*u**2*v**2)*(-u-4*u**2*v**2)
                                -u**2*(16*u**2*v**4-1)),
       "put u^2=target first coordinate; D4 control receipt")

# F-SURFACE cubic decoder and both birational plane charts.
t,w = s.symbols("t w")
k = 1+x**2*y
aa = -s.Rational(4,27)
p = x*k*(3*k-2)
vv = k**2*(k-1)
ww = y*(3*k+1)/27
q = vv/p**2
record("F decoder rational J=1", zero(jac(p,q,x,y)-1),
       "q rational: not a polynomial Keller pair")
record("F surface equation", zero(p**2*ww-vv*(vv-aa)),
       "exact source embedding of surface ring")
for name, expr in [("P,v",jac(p,vv,x,y)-p**2),
                   ("P,W",jac(p,ww,x,y)-(2*vv-aa)),
                   ("v,W",jac(vv,ww,x,y)-2*p*ww)]:
    record("F bracket "+name, zero(expr), "reviewed surface Poisson structure")
record("F wrong-W mutation rejected", not zero(-p**2*ww-vv*(vv-aa)),
       "wrong sign violates the surface relation")
for offset in (0,aa):
    vc = offset+t**2*w
    wc = s.cancel(vc*(vc-aa)/t**2)
    record(f"surface chart polynomial offset={offset}",
           s.denom(wc) == 1, "two distinct genuine plane charts")
    record(f"surface chart symplectic offset={offset}",
           zero(jac(t,vc,t,w)-t**2), "pullback of dP wedge dv/P^2")
# At M_a, using W as residue parameter: v=a+t^2 W/a+O(t^4),
# hence u=v/t^2=a/t^2+W/a+O(t^2). Only its leading order is tested.
va = aa+t**2*w/aa
uc = va/t**2
record("opposite chart unequal mixed orders", s.limit(t**2*uc,t,0)==aa,
       "source valuations (1,-2), conditional missing-prime adapter")
record("opposite chart source wedge order zero",
       zero(jac(t,uc,t,w)-1/aa),
       "leading chart gives e=1 compatibility, not an actual Keller witness")
record("surface a=0 mutation singular",
       all(s.diff(t**2*z-w**2,j).subs({t:0,w:0,z:0})==0 for j in (t,w,z)),
       "excluded degenerate parameter")

# Exact surviving rows and the negative-sum resonant pole; abstract rows only.
for pp,qq,power,rr,cc in [(2,1,3,z-1,1),
                         (2,1,5,(z-1)*(3-2*z),3),
                         (4,1,3,(z-1)*(5-4*z),5)]:
    phi = (z-1)**power
    # h=X*phi(X^q Y^p), u=1,v=0,D=p.
    row = -phi*rr+(pp-qq)*z*s.diff(phi,z)*rr-pp*z*phi*s.diff(rr,z)-cc*phi
    record(f"positive-sum surviving row {pp},{qq},{power}", zero(row),
           "abstract polynomial cofactor row, not a full source")
zz=x**2*y
hh=x*(zz-1)
tt=x*y*(1-zz/2)/(zz-1)
hh_t = s.diff(hh,y)*s.diff(tt,x)-s.diff(hh,x)*s.diff(tt,y)
record("negative-sum resonance row", zero(hh_t-hh),
       "rational row with uncancelled pole, not a Keller map")
record("negative-sum denominator remains", s.denom(s.cancel(tt)) != 1,
       "positive Hamiltonian weight does not itself remove poles")
record("row mutation rejected", not zero(
    s.diff(hh,y)*s.diff(tt+x,x)-s.diff(hh,x)*s.diff(tt+x,y)-hh),
    "deliberately changed cofactor fails its defining equation")

# Whole-plane non-Keller control of the full polar identity.
ss = x-y**2
g = ss+ss**2*y
mate = y-x*y**2+s.Rational(5,2)*y**4
gy = s.diff(g,y)
jg = jac(g,mate,x,y)
record("whole-polar unit identity", zero(jg-1+3*y**2*gy),
       "whole plane, polynomial mate, nonconstant global Jacobian")
record("whole-polar control is non-Keller", jg.subs({x:0,y:0})==1
       and jg.subs({x:0,y:1})==-8,
       "retains precisely the absent constant-J premise")
record("old H=y fails full polar scheme", s.rem(jac(g,y,x,y)-1,gy,y)!=0,
       "negative calibration: merely one retained line is insufficient")

output={"status":"VERIFIED", "coefficient_field":"Q (inside C)",
        "checks":checks, "count":len(checks),
        "non_claim":"Controls only; no search, no new Keller exclusion, no universal inference from samples."}
(HERE/'checks.json').write_text(json.dumps(output,indent=2)+'\n')
print(f"PASS: {len(checks)} exact control checks; output {HERE.name}/checks.json")
