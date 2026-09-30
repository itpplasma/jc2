#!/usr/bin/env python3
"""Exact bounded independent elimination controls, not a universal proof."""
import json
from pathlib import Path
import sympy as s
u,c,z,X,Y,t=s.symbols('u c z X Y t')
checks=[]
def check(name,truth):
    assert truth,name
    checks.append(name)
def jac(A,B):
    return s.expand(s.diff(A,u)*s.diff(B,c)-s.diff(A,c)*s.diff(B,u))
for n,k in [(1,1),(2,2),(3,3),(5,4),(7,5)]:
    b=c**n+c; A=u**2+b
    F=s.integrate((X-(z**n+z))**k,z).subs(z,c)
    B=s.expand(F.subs(X,A))
    check(f'{n},{k}: full Jacobian',jac(A,B)==2*u**(2*k+1))
    check(f'{n},{k}: noncollapsed boundary',s.diff(A.subs(u,0),c)!=0)
    # Resultant is an independent elimination algorithm, not a stored equation.
    E=s.Poly(s.resultant(A-X,B-Y,u),c)
    check(f'{n},{k}: constant leading elimination',
          E.degree()>0 and not E.LC().free_symbols.intersection({X,Y}))
    check(f'{n},{k}: elimination vanishes',
          s.expand(E.as_expr().subs({X:A,Y:B}))==0)
A=(u+c**2)**2+c**3
B=c/s.Integer(2)+(u+c**2)/3+A**7
check('nonzero a and degree14 B: full Jacobian',jac(A,B)==u)
E=s.Poly(s.resultant(A-X,B-Y,u),c)
check('nonzero a: constant leading elimination',
      E.degree()>0 and not E.LC().free_symbols.intersection({X,Y}))
check('nonzero a: elimination vanishes',s.expand(E.as_expr().subs({X:A,Y:B}))==0)
A=u**2; B=u**2*c
check('collapsed control: full power Jacobian',jac(A,B)==2*u**3)
check('collapsed control: escaping branch',
      A.subs(u,1/t)==t**-2 and B.subs({u:1/t,c:t**2})==1)
check('mutation violates exact Jacobian',jac(u**2+c,(u**2*c)+c)!=2*u**3)
out={'scope':'six declared finite polynomial pairs, independent resultant integrality controls and collapsed/mutated negatives; no universal theorem verification',
     'passed':len(checks),'failed':0,'checks':checks}
Path(__file__).with_name('checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['scope','passed','failed']}))
