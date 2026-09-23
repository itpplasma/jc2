#!/usr/bin/env python3
"""Independent local examples for the surface base-point lemma."""
import json
import sympy as s

t,u,z,q,b,e=s.symbols('t u z q b e', nonzero=True)

def jac(P,Q,a,b):
    return s.factor(s.diff(P,a)*s.diff(Q,b)-s.diff(P,b)*s.diff(Q,a))

# Positive example: unit form, genuine base point, finite index-two leaf.
P=u/t
Q=t*t/2
assert jac(P,Q,t,u)==-1
Pb=P.subs(u,t*z)
Qb=Q.subs(u,t*z)
assert s.simplify(Pb-z)==0
assert s.simplify(Qb-t*t/2)==0
assert jac(Pb,Qb,t,z)==-t

# Negative example: a genuine base point with a pole in its two-form.
S=u/t
T=1/t
Pn=S*S+T
Qn=S**3+s.Rational(3,2)*S*T
assert jac(Pn,Qn,t,u)==-s.Rational(3,2)/t**4
# Only possible simultaneous leading cancellation has v(t):v(u)=2:1.
pp=s.factor(s.limit(q**2*Pn.subs({t:q*q,u:q*z},simultaneous=True),q,0))
qq=s.factor(s.limit(q**3*Qn.subs({t:q*q,u:q*z},simultaneous=True),q,0))
assert pp==z*z+1
assert s.expand(qq-(z**3+s.Rational(3,2)*z))==0
assert s.resultant(pp,qq,z)==s.Rational(1,4)

# Generic infinity pullback: r=1/zeta, s=v/zeta gives order -3;
# pull back zeta=q^e and v=z for several positive e independently.
orders={}
for index in (1,2,3,7):
    p=q**(-index)
    h=z*q**(-index)
    determinant=jac(p,h,q,z)
    assert determinant == -index*q**(-2*index-1)
    orders[index]=-2*index-1

print(json.dumps({'status':'PASS','unit_form_example':'finite divisor, index 2',
                  'pole_form_example_resultant':'1/4',
                  'infinity_orders':orders},sort_keys=True))
