#!/usr/bin/env python3
"""Registered prediction: the complete balanced square-face dichotomy.

For a root of T of multiplicity l and unsaturated B-order h<l, substitute
x=t^(2l-h), z=alpha+t Z. After dividing by t^(2l), the nonzero initial
roots are simple and ord(d x/P_y)=2(l-h). Every implicit coefficient is
polynomial in p. Saturation instead makes the whole original P global
on uv=T(z). A repeated cubic face falsifies automatic extension of this
simple-root argument; its affine-perturbation family is separately killed
by an explicit critical-point polynomial. A failed identity is a failure,
not a successful search. The written proofs supply unbounded quantifiers.
"""
from __future__ import annotations
import hashlib
import json
import platform
from pathlib import Path
import sympy as s

x,y,z,t,Z,p,c,lam=s.symbols('x y z t Z p c lam')
counts={}

def zero(expr,cat):
    r=s.cancel(s.expand(expr))
    if r!=0: raise AssertionError((cat,str(r)))
    counts[cat]=counts.get(cat,0)+1

def yes(cond,cat):
    if not cond: raise AssertionError(cat)
    counts[cat]=counts.get(cat,0)+1

for ell in range(1,9):
    for h in range(ell):
        e=2*ell-h
        T=z*(z-1)**ell
        B=-z*(z-1)**h
        R=x*x+x*z+z*z+2
        f=T*T+x*B+x*x*(R-p)
        G=s.cancel(f.subs({x:t**e,z:1+t*Z},simultaneous=True)/t**(2*ell))
        yes(G.is_polynomial(t,Z,p),'polynomial_blowup')
        initial=s.expand(G.subs(t,0))
        zero(initial-Z**h*(Z**e-1),'initial_face')
        zero(initial.subs(Z,1),'selected_root')
        zero(s.diff(initial,Z).subs(Z,1)-e,'simple_root')
        Py_lead=s.cancel(f.diff(z).subs({x:t**e,z:1+t},simultaneous=True)/t**e/t**(h-1))
        zero(s.limit(Py_lead,t,0)-e,'different_leading_coefficient')
        zero((e-1)-(h-1)-2*(ell-h),'differential_order')
        yes(2*(ell-h)>=2,'primitive_regular')
        if ell<=4:
            P=y*y*(x*y-1)**(2*ell)-y*(x*y-1)**h+R.subs(z,x*y)
            zero(x*x*(P-p)-f.subs(z,x*y),'original_ring_substitution')
            zero(P.diff(y)-s.cancel(f.diff(z).subs(z,x*y)/x),'native_different_oracle')

# Small exact implicit recursions include the first p-dependent coefficient.
for ell,h,depth in [(1,0,4),(2,1,4),(2,0,4)]:
    e=2*ell-h
    T=z*(z-1)**ell; B=-z*(z-1)**h
    f=T*T+x*B+x*x*(x+z-p)
    G=s.Poly(s.cancel(f.subs({x:t**e,z:1+t*Z},simultaneous=True)/t**(2*ell)),Z,t)
    expr=G.as_expr()
    w=s.Integer(1)
    for j in range(1,depth+1):
        trial=s.Poly(s.expand(expr.subs(Z,w+c*t**j)),t).nth(j)
        zero(s.diff(trial,c)-e,'implicit_constant_unit')
        cj=s.expand(-trial.subs(c,0)/e)
        yes(cj.is_polynomial(p),'polynomial_parameter_coefficient')
        w=s.expand(w+cj*t**j)
    residual=s.Poly(s.expand(expr.subs(Z,w)),t)
    for j in range(depth+1): zero(residual.nth(j),'implicit_replay')
    for i,jj in [(0,1),(1,1),(1,2)]:
        power=e*(i-jj)
        if -power<=depth:
            numerator=s.Poly(s.expand((1+t*w)**jj),t)
            cc=numerator.nth(-power) if power<=0 else 0
            yes(s.sympify(cc).is_polynomial(p),'original_monomial_constant_coefficient')

# Saturated B=T*C is exactly a globally polynomial surface expression.
u,v=s.symbols('u v')
for ell in range(1,5):
    T=z*(z-1)**ell
    C=z*z+2*z+3
    R=x*x+x*z+z**3
    Pbar=v*v+v*C+R.subs(x,u)
    H=y*(x*y-1)**ell
    P=y*y*(x*y-1)**(2*ell)+y*((z-1)**ell*C).subs(z,x*y)+R.subs(z,x*y)
    zero(P-Pbar.subs({u:x,v:H,z:x*y},simultaneous=True),'saturated_full_polynomial')
    yes(s.Poly(Pbar.subs({u:0,z:1}),v).degree()==2,'nonconstant_missing_restriction')

# This first cubic repeated face is not a simple-root case.
for k in range(1,5):
    f=z**3*(z-1)**(6*k)-2*x*z*z*(z-1)**(3*k)+x*x*z+x**3*(lam*x-p)
    g=s.cancel(f.subs({x:t**(3*k)*Z,z:1+t},simultaneous=True)/t**(6*k))
    ini=s.expand(g.subs(t,0))
    zero(ini-(Z-1)**2,'repeated_cubic_initial_face')
    zero(ini.subs(Z,1),'repeated_root_value')
    zero(ini.diff(Z).subs(Z,1),'repeated_root_derivative')

# All-degree repeated family P=y*(y*(xy-1)^s-1)^2+lambda*x.
# Independent native derivatives verify the exact critical-point certificate.
for exponent in range(1,7):
    w=z-1
    D=(2*exponent+3)*z-3
    E=(exponent+1)*z-1
    y0=1/(w**(exponent-1)*D)
    P=y*(y*(x*y-1)**exponent-1)**2+lam*x
    Px=s.cancel(P.diff(x).subs(x,z/y).subs(y,y0))
    Py=s.cancel(P.diff(y).subs(x,z/y).subs(y,y0))
    denom=w**(2*exponent-2)*D**4
    crit=s.expand(lam*denom-4*exponent*E)
    zero(Py,'critical_y_equation')
    zero(Px-crit/denom,'critical_x_equation')
    zero(crit.subs(z,s.Rational(3,2*exponent+3))+s.Rational(4*exponent**2,2*exponent+3),'forbidden_D_root_excluded')
    if exponent>=2:
        zero(crit.subs(z,1)+4*exponent**2,'forbidden_w_root_excluded')
    yes(s.Poly(crit,z).degree()==2*exponent+2,'critical_polynomial_nonconstant')
    Hcurve=1/w**exponent
    zero(P.diff(x).subs(lam,0).subs(x,z/y).subs(y,Hcurve),'lambda_zero_critical_curve')
    zero(P.diff(y).subs(lam,0).subs(x,z/y).subs(y,Hcurve),'lambda_zero_critical_curve')

out={'status':'PASS','assertions':sum(counts.values()),'categories':counts,
     'python':platform.python_version(),'sympy':s.__version__,
     'scope':'exact finite regression; external graph theorem and all-degree proof remain review obligations',
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
base=Path(__file__).resolve().parent.parent
(base/'square-face-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
