#!/usr/bin/env python3
"""Exact rational controls over Q(i); no polynomial Keller counterexample."""
import json
import sympy as s
x,y,t,z=s.symbols('x y t z')
J=lambda P,Q:s.cancel(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))
zero=lambda a:s.cancel(a)==0
def order(expr,var):
    num,den=s.fraction(s.cancel(expr))
    def v(poly):
        terms=s.Poly(poly,var).terms()
        return min(m[0] for m,c in terms if c!=0)
    return v(num)-v(den)

a=x*x+1
P=a*a; Q=a**3+y/(4*x*a)
T=s.factor(Q*Q-P**3)
fp=y; fm=y+8*x*a**4
assert J(P,Q)==1
assert zero(T-fp*fm/(16*x*x*a*a))
rows=[]
for name,f,sgn in [('plus',fp,1),('minus',fm,-1)]:
    yi=s.solve(f,y)[0]
    H=s.cancel(s.cancel(T/f).subs(y,yi))
    eta=s.cancel(1/s.diff(f,y).subs(y,yi))
    zi=sgn*a
    assert zero(H*s.diff(zi,x)-zi**2*eta)
    for point,value in [('zero',0),('i',s.I),('minus_i',-s.I)]:
        h=order(H.subs(x,t+value),t)
        w=order(eta.subs(x,t+value),t)
        e=order((zi-zi.subs(x,value)).subs(x,t+value),t)
        rows.append(dict(component=name,point=point,e=e,eta=w,H=h,Delta=w-h))
    h=order(H.subs(x,1/t),t)
    w=order(eta.subs(x,1/t)*(-1/t**2),t)
    e=-order(zi.subs(x,1/t),t)
    rows.append(dict(component=name,point='infinity',e=e,eta=w,H=h,Delta=w-h))
for name in ['plus','minus']:
    rr=[a for a in rows if a['component']==name]
    assert [a['Delta'] for a in rr]==[1,-2,-2,1]
    assert sum(a['Delta'] for a in rr)==-2

P2=x*x-1; Q2=y/(2*x)
f=y*y-4*x*x*(x*x-1)**3
assert J(P2,Q2)==1
assert zero(Q2*Q2-P2**3-f/(4*x*x))
# Normalization is independently checked modulo x^2-z^2-1.
rel=x*x-z*z-1
assert s.rem(f.subs(y,2*x*z**3),rel,x)==0
assert s.rem(P2-z*z,rel,x)==0
assert zero(Q2.subs(y,2*x*z**3)-z**3)
eta=1/(4*x*z**3); H=1/(4*x*x); dzdx=x/z
assert zero(H*dzdx-z*z*eta)
# At x=0, z is a nonzero unit; at infinity z=w/t, x=1/t,
# where w^2=1-t^2 and w is a unit. These unit weights are exact.
w=s.symbols('w')
repair_finite=dict(eta=order(eta,x),H=order(H,x),Delta=1,e=2)
repair_infinity=dict(eta=order(eta.subs({x:1/t,z:w/t})*(-1/t**2),t),
                     H=order(H.subs(x,1/t),t),Delta=0,e=1)
assert repair_finite['eta']-repair_finite['H']==1
assert repair_infinity['eta']-repair_infinity['H']==0
# Positive polynomial calibration F=(x,y), cusp y^2-x^3.
assert J(x,y)==1
# Normalization x=t^2,y=t^3 gives eta=dt/t^2, H=1, Delta=-2.
assert zero(s.diff(t*t,t)/(2*t**3)-1/t**2)
# Deliberate mutation of Q's denominator breaks the named oracle J=1.
mutated_J=J(P,a**3+y/(5*x*a))
assert mutated_J==s.Rational(4,5) and mutated_J!=1
print(json.dumps({'status':'PASS','field':'Q(i)','simultaneous_control':rows,
 'generic_center_repair':{'each_finite_missing':repair_finite,
                         'each_infinity':repair_infinity},
 'positive_polynomial_calibration':'identity pair; inherited cusp Delta=-2',
 'mutated_negative_J':str(mutated_J),
 'scope':'Exact rational localized controls only; no original-source sign proof.'},indent=2))
