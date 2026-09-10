#!/usr/bin/env python3
"""Exact checks for the coefficient-cover/boundary comparison.

Fresh implementation from the displayed mathematics. No external checker is
imported. These checks do not certify the general paper proofs or prove JC2.
"""
from __future__ import annotations
import hashlib
import json
from collections import Counter
from pathlib import Path
import sympy as sp

COUNTS: Counter[str] = Counter()

def equal(actual: sp.Expr, expected: sp.Expr, label: str) -> None:
    difference = sp.cancel(actual - expected)
    if difference != 0:
        raise AssertionError(f"{label}: {difference}")
    COUNTS[label] += 1


def resultant_by_norm(f: sp.Expr, g: sp.Expr, variable: sp.Symbol) -> sp.Expr:
    """Use lc(f)^deg(g) times the multiplication norm of g modulo f.

This fixes the order convention explicitly, also when deg(f) < deg(g).
"""
    ff, gg = sp.Poly(f, variable), sp.Poly(g, variable)
    degree = ff.degree()
    if degree <= 0:
        return ff.LC() ** gg.degree()
    columns = [sp.Poly(sp.rem(g * variable**j, f, variable), variable)
               for j in range(degree)]
    matrix = sp.Matrix(degree, degree,
                       lambda i, j: columns[j].nth(i))
    return sp.factor(ff.LC() ** gg.degree() * matrix.det())


x, y, z, a, b, c, t, lam = sp.symbols("x y z a b c t lam")
h = 1 + x*y
F = [h**3*z + y**2*h*(4+3*x*y),
     y + 3*x*h**2*z + 3*x*y**2*(4+3*x*y),
     2*x - 3*x**2*y - x**3*z]
equal(sp.Matrix(F).jacobian((x,y,z)).det(), -2, "published_Jacobian")
for point in [(0,0,-sp.Rational(1,4)),
              (1,-sp.Rational(3,2),sp.Rational(13,2)),
              (-1,sp.Rational(3,2),sp.Rational(13,2))]:
    for value, target in zip(F, (-sp.Rational(1,4),0,0)):
        equal(value.subs(dict(zip((x,y,z),point))), target,
              "published_collision")

g = c*t**3 - 2*t**2 + b*t - 2*a
subst = dict(zip((a,b,c),F))
equal(g.subs(subst, simultaneous=True).subs(t,y+1/x), 0,
      "primitive_element_identity")
equal(sp.diff(g,t).subs(subst, simultaneous=True).subs(t,y+1/x),
      2/x, "inverse_denominator")
Delta = 4*b**2 - 4*c*b**3 - 64*a + 72*a*b*c - 108*a*a*c*c
equal(sp.discriminant(g,t), Delta, "cubic_discriminant")
equal(sp.discriminant(Delta,a), -64*(3*b*c-4)**3,
      "discriminant_irreducibility_adapter")
equal(Delta.subs({a:-sp.Rational(1,4),b:0,c:0}), 16,
      "collision_off_branch")

# A primitive coordinate can have coincident values on distinct source points.
Y = sp.symbols("Y")
m = 2*Y**3 - 3*b*Y**2 + 18*a*Y + 27*a*a*c - 18*a*b + b**3
equal(sp.discriminant(m,Y), 729*a*a*Delta,
      "primitive_coordinate_discriminant_factor")
equal(Delta.subs({a:0,b:1,c:0}), 4, "false_extra_discriminant_component")
for point in [(0,1,-4),(-2,1,2),(2,-sp.Rational(1,2),sp.Rational(5,4))]:
    for value, target in zip(F,(0,1,0)):
        equal(value.subs(dict(zip((x,y,z),point))), target,
              "three_unramified_points_with_repeated_y")

# Published equivariance changes the target; it is not a deck transformation.
source_action = {x:x/lam,y:lam*y,z:lam**2*z}
for value, weight in zip(F,(2,1,-1)):
    equal(value.subs(source_action, simultaneous=True),lam**weight*value,
          "equivariance_not_fixed_target")
S = -Delta/4
eliminant = S*x**3 + (4-3*b*c)*x - 2*c
equal(eliminant.subs(subst, simultaneous=True),0,"source_elimination_identity")
missing = {a:4/(27*c*c), b:4/(3*c)}
equal(eliminant.subs(missing, simultaneous=True), -2*c,
      "published_missing_curve")

# An actual finite-target escape arc, distinguished from a parameter pole.
arc = {x:2/b,y:-b/2,z:sp.Rational(5,4)*b*b-b**3/8}
for value, target in zip(F,(0,b,1)):
    equal(value.subs(arc, simultaneous=True),target,"actual_boundary_arc")

# The repository's Laurent full-tail control, with its necessary Magnus term.
v, r, U, V, W = sp.symbols("v r U V W")
w = t*t-v**-2
A = sp.expand(w*w+v*t)
B = sp.expand(w**3+sp.Rational(3,2)*v*t*w+sp.Rational(3,8)*v*v)
equal(sp.diff(A,v)*sp.diff(B,t)-sp.diff(A,t)*sp.diff(B,v),
      -sp.Rational(3,4)*v*v,"Laurent_unit_Jacobian")
equal(resultant_by_norm(sp.diff(A,t),sp.diff(B,t),t),1728*v**5,
      "Laurent_unit_resultant")
u2,u3,u4 = (A.coeff(t,j) for j in (2,1,0))
e = u2*r*r+u3*r**3+u4*r**4
# Coefficients through r^9 suffice for t^{-3}; the second series starts at r^8.
series = sp.expand(sum(sp.binomial(sp.Rational(3,2),j)*e**j
                       for j in range(5))
                   -sp.Rational(3,8)*r**8*(1-sp.Rational(1,2)*e))
positive = sum(series.coeff(r,j)*t**(6-j) for j in range(7))
equal(positive,B,"all_parameter_control_polynomial_part")
for ell, target in [(1,0),(2,0),(3,-v**3/16)]:
    equal(series.coeff(r,6+ell),target,"full_tail_equations")
equal(u3,v,"coefficient_ring_generator")
equal(-u2*u3/2,1/v,"coefficient_ring_inverse_generator")
quartic = W**4-6*U*W**2+8*V*W-3*U*U+3
equal(quartic.subs({U:A,V:B,W:w},simultaneous=True),0,
      "geometric_quartic")
equal(v*v*w,(A-w*w)**2-1,"quadratic_field_adapter")
equal(sp.discriminant(quartic,W),
      -6912*(4*U**3-3*U-4*V**2-1)*(4*U**3-3*U-4*V**2+1),
      "quartic_discriminant")

# General chain-rule pattern, tested on one exact nonhomogeneous polynomial pair.
kappa, q = sp.symbols("kappa q")
AA = q**4+x*q+x*x+1
BB = q**6+x*x*q**2+x*q+2
p0,q0 = 2,3
P = x**(-p0)*AA.subs(q,x*y+kappa)
Q = x**(-q0)*BB.subs(q,x*y+kappa)
right = (x*(sp.diff(AA,x)*sp.diff(BB,q)-sp.diff(AA,q)*sp.diff(BB,x))
         +q0*sp.diff(AA,q)*BB-p0*AA*sp.diff(BB,q))
equal(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x),
      x**(-p0-q0)*right.subs(q,x*y+kappa),"full_log_Jacobian")
# The exceptional m+n=0 case invalidates an unrestricted canal corollary.
equal(sp.diff(x,x)*sp.diff((x*y)/x,y),1,"canal_zero_weight_sum_control")
# Same coefficient-parameter end; one original source path stays finite.
equal((z+z**-2-z**-2)/z,1,"finite_source_marked_path")
equal((0-z**-2)/z,-z**-3,"escaping_source_unmarked_path")

# Original polynomial descent with coincident two-ended common-power limits.
aa = 2*(z*z+z**-2)
ab = z
ac = z**4+z**-4
A2 = t**4+aa*t*t+ab*t+ac
small = aa*r*r+ab*r**3+ac*r**4
expansion = sp.expand(
    sum(sp.binomial(sp.Rational(3,2),j)*small**j for j in range(5))
    +3*r**4*sum(sp.binomial(sp.Rational(1,2),j)*small**j for j in range(3))
    +sp.Rational(15,8)*r**8)
B2 = sp.expand(sum(expansion.coeff(r,j)*t**(6-j) for j in range(7)))
for ell0, target in [(1,0),(2,-3*z**4/8),(3,-z**3/16)]:
    equal(expansion.coeff(r,6+ell0),target,"two_ended_control_tails")
equal(sp.diff(A2,z)*sp.diff(B2,t)-sp.diff(A2,t)*sp.diff(B2,z),
      -3*z*z*(8*z*t+1)/4,"two_ended_control_Jacobian")
original = []
for poly, power in [(A2,2),(B2,3)]:
    lifted = sp.Poly(sp.expand(poly.subs(t,z*y+sp.I/z)),z,y)
    if any(mon[0] % 2 for mon,coefficient in lifted.terms()):
        raise AssertionError("Non-descending coefficient in two-ended control")
    descended = sp.expand(sum(coefficient*x**(mon[0]//2)*y**mon[1]
                             for mon,coefficient in lifted.terms()))
    original.append(descended)
    terms = sp.Poly(descended,x,y).terms()
    if any(not (0<=mon[0]<=power and 0<=mon[1]<=2*power
                and mon[1]-mon[0]<=power) for mon,coefficient in terms):
        raise AssertionError("Rectangle or signed strip failed")
    equal(sp.expand(descended).coeff(y,2*power),x**power,
          "two_ended_control_original_descent")
    equal(sp.limit(sp.expand(z**(2*power)*poly.subs(t,t/z)),z,0),
          (t*t+1)**power,"two_ended_control_zero_initial")
    equal(sp.limit(sp.expand(z**(-2*power)*poly.subs(t,z*t)),z,sp.oo),
          (t*t+1)**power,"two_ended_control_infinity_initial")
equal(sp.diff(original[0],x)*sp.diff(original[1],y)
      -sp.diff(original[0],y)*sp.diff(original[1],x),
      -3*x*x*y-(3*sp.I+sp.Rational(3,8))*x,
      "two_ended_control_original_nonKeller")
equal((aa/2-ab*ab)*ab,1/z,"two_ended_control_ring")

root = Path(__file__).resolve().parent
report = {
    "status":"PASS",
    "sympy":sp.__version__,
    "assertions":sum(COUNTS.values()),
    "groups":dict(sorted(COUNTS.items())),
    "sha256": {name:hashlib.sha256((root/name).read_bytes()).hexdigest()
               for name in ("check.py","bridge.md","external-intake.md")},
    "scope":"Finite exact identity checks only. General arguments are author proofs; no independent review or JC2 proof.",
    "resultant_convention":"lc(f)^deg(g) times norm of g modulo f; evaluated by an explicit multiplication matrix."
}
print(json.dumps(report,indent=2,sort_keys=True))
