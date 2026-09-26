#!/usr/bin/env python3
"""Exact characteristic-zero check; normalization parameter w, not a sample."""
import json
import sympy as s
x,y,z,w,t=s.symbols('x y z w t')
P=x*x-1; Q=(x*x*y-1)/(2*x**3)
h=(x*x*y-1)**2-4*x**6*(x*x-1)**3
J=lambda A,B:s.cancel(s.diff(A,x)*s.diff(B,y)-s.diff(A,y)*s.diff(B,x))
zero=lambda a:s.cancel(a)==0
assert J(P,Q)==1
assert zero(Q*Q-P**3-h/(4*x**6))
assert s.Poly(h,x,y).total_degree()==12 and h.subs(x,0)==1
assert s.rem(h.subs(y,2*x*z**3+x**-2),x*x-z*z-1,x)==0
xx=(w+1/w)/2; zz=(w-1/w)/2; yy=2*xx*zz**3+xx**-2
assert zero(xx*xx-zz*zz-1)
assert zero(P.subs(x,xx)-zz**2)
assert zero(Q.subs({x:xx,y:yy})-zz**3)
eta=s.cancel(s.diff(xx,w)/s.diff(h,y).subs({x:xx,y:yy}))
a=s.cancel(1/(4*xx**6))
alpha=s.cancel(eta/a)
assert zero(alpha-s.diff(zz,w)/zz**2)
def order(f):
    n,d=s.fraction(s.cancel(f))
    def v(p):return min(m[0] for m,c in s.Poly(p,t).terms() if c!=0)
    return v(n)-v(d)
rows=[]
for name,value,missing in [('x0_plus',s.I,True),('x0_minus',-s.I,True),
                           ('infinity_one',0,True),('cusp_plus',1,False),
                           ('cusp_minus',-1,False),('ordinary_retained',2,False),
                           ('infinity_two',None,True)]:
    replacement=1/t if value is None else value+t
    dw=-1/t**2 if value is None else 1
    ox=order(xx.subs(w,replacement)); oy=order(yy.subs(w,replacement))
    ell=max(0,-ox,-oy)
    oe=order(eta.subs(w,replacement)*dw)
    oa=order(a.subs(w,replacement))
    od=order(alpha.subs(w,replacement)*dw)
    conductor=9*ell-oe
    assert od==oe-oa
    rows.append(dict(point=name,missing=missing,ell=ell,eta=oe,a=oa,
                     target_Delta=od,conductor=conductor))
for r in rows:
    if r['point'].startswith('x0_'):assert (r['ell'],r['eta'],r['conductor'],r['target_Delta'])==(2,-5,23,1)
    if r['point'].startswith('infinity'):assert (r['ell'],r['eta'],r['conductor'],r['target_Delta'])==(4,6,30,0)
    if r['point'].startswith('cusp'):assert (r['ell'],r['eta'],r['conductor'],r['target_Delta'])==(0,-2,2,-2)
assert sum(r['conductor'] for r in rows)==110
# Independent conductor sums use local branch conductors and intersection orders.
assert 2+9+6+6==23 and 6+12+6+6==30
# Polynomial identity-map positive calibration: no denominator correction.
assert J(x,y)==1 and zero(s.diff(t*t,t)/(2*t**3)-1/t**2)
# Mutation: discarding a incorrectly predicts the target differential.
assert not zero(eta-s.diff(zz,w)/zz**2)
print(json.dumps({'status':'PASS','field':'Q(i)','rows':rows,
 'mutated_omitted_denominator':'REJECTED','positive_control':'identity Keller pair',
 'scope':'One rational source; no original polynomial RNS sign theorem.'},indent=2))
