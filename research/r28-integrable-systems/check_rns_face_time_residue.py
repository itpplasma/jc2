#!/usr/bin/env python3
"""Scoped exact checks for packet 04: toric chart and canonical-time order."""
import json
import sympy as s

t,z,r,delta,d,v=s.symbols('t z r delta d v', integer=True, positive=True)
checks=0

def zero(expr):
    global checks
    assert s.simplify(expr)==0, s.factor(expr)
    checks += 1

x=t*z
y=t**-2*z**-1
J=s.simplify(s.diff(x,t)*s.diff(y,z)-s.diff(x,z)*s.diff(y,t))
zero(J-t**-2*z**-1)

# P=t^(-r*delta) F: P_z has the stated scaling at fixed t.
F=s.Function('F')(t,z)
P=t**(-r*delta)*F
zero(s.diff(P,z)-t**(-r*delta)*s.diff(F,z))

# If ord_t F_z=delta(r-1), the eta coefficient in
# eta=-t^(r delta-2) z^-1/F_z dt has this valuation.
eta_order=s.expand(r*delta-2-delta*(r-1))
zero(eta_order-(delta-2))

# Live R24 arithmetic: delta=2(v-d), u=2d and v>2d.
# Minimal integral v is 2d+1, giving delta=2(d+1)>=4.
minimal_delta=s.expand(2*((2*d+1)-d))
zero(minimal_delta-2*(d+1))
assert s.simplify(minimal_delta-4).is_nonnegative
checks += 1

# Separable-pencil oracle: X^r + lower terms - c*p cannot be inseparable
# for every p. A concrete specialization with lower terms zero has the
# standard nonzero discriminant for r=2..8.
X,p,c=s.symbols('X p c')
for rr in range(2,9):
    phi=X**rr-c*p
    disc=s.factor(s.discriminant(phi,X))
    assert disc != 0
    checks += 1
    expected=(-1)**(rr*(rr-1)//2)*rr**rr*(-c*p)**(rr-1)
    zero(disc-expected)

print(json.dumps({
    'status':'PASS',
    'assertions':checks,
    'chart_jacobian':str(J),
    'eta_order':str(eta_order),
    'live_minimum_delta':str(minimal_delta),
    'conclusion':'nonzero simple R24 face-root branches have ord_t(eta)=delta-2>=2 and zero residue',
    'scope':'finite symbolic corroboration; branch-separation/common-prefix input is proved in packet 04 from banked R24 setup'
},indent=2))
