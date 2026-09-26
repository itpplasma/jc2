#!/usr/bin/env python3
"""Exact bounded oracle. Universal conclusions belong to proof.md."""
import argparse
import json
import sympy as s
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--json', action='store_true', help='emit full exact-check results')
args=parser.parse_args()
x,y,t=s.symbols('x y t')
u=y*y-x**3
delta=lambda f:s.diff(f,x)+3*x*x*s.diff(f,y)/(2*y)
epsilon=lambda f:s.diff(f,y)/(2*y)
zero=lambda f:s.cancel(f)==0
assert zero(delta(u)) and zero(delta(x)-1)
assert zero(epsilon(u)-1) and zero(epsilon(x))
for z in (x,y):
    assert zero(delta(epsilon(z))-epsilon(delta(z)))
a=1/y; primitive=-x/(3*y); rows=[]
for n in range(5):
    next_a=epsilon(a)
    rhs=delta(primitive)
    residual=u*next_a+(n+s.Rational(1,6))*a-rhs
    assert zero(residual)
    assert not zero(u*next_a+(n+s.Rational(1,5))*a-rhs)
    assert not zero(u*next_a+(n+s.Rational(1,6))*a+rhs)
    # Pullback to the cuspidal fibre after deleting y=0: Gm with x=t²,y=t³.
    pulled=a.subs({x:t*t,y:t**3})*2*t
    assert s.residue(pulled,t,0)==0
    rows.append({'n':n,'epsilon_n_a':str(s.factor(a)),
                 'primitive':str(s.factor(primitive)), 'residual':'0',
                 'mutations_rejected':['1/5 instead of 1/6','opposite primitive sign']})
    a=next_a; primitive=epsilon(primitive)
# The full quotient completion survives: this class has a nonzero residue.
b=x*x/(y*y)
pullback=s.cancel(b.subs({x:t*t,y:t**3})*2*t)
assert pullback==2/t and s.residue(pullback,t,0)==2
# Independent specialization of the derivation on the Gm parameter.
for f in (x,y,1/y,b):
    assert zero(delta(f).subs({x:t*t,y:t**3})-
                s.diff(f.subs({x:t*t,y:t**3}),t)/(2*t))
result={'status':'PASS','field':'Q','localization':'y invertible',
                  'rows':rows,'special_fibre_b_dv':str(pullback),
                  'special_fibre_residue':2}
print(json.dumps(result,indent=2) if args.json else
      'PASS: compact orbit n=0..4; both mutations rejected; special-fibre residue=2')
