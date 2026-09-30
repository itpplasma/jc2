#!/usr/bin/env python3
"""Independent exact elimination controls for the nonmonic extension."""
import json
from pathlib import Path
import sympy as s
u,c,X,Y=s.symbols('u c X Y')
checks=[]
def check(name,truth):
    assert truth,name
    checks.append(name)
def jac(A,B):
    return s.expand(s.diff(A,u)*s.diff(B,c)-s.diff(A,c)*s.diff(B,u))
for n,power in [(2,3),(3,4),(5,5)]:
    h=(c-1)**n
    d=-s.Rational(2,3)*s.diff(h,c)
    a=h+c*d
    f=s.integrate(s.cancel(s.Rational(2,9)*s.diff(h,c)*s.diff(h,c,2)
                          -s.Rational(2,27)*s.diff(h,c)**3/h),c)
    b=s.integrate(s.expand(c*s.diff(f,c)+(a*s.diff(d,c)-d*s.diff(a,c))/2),c)
    A=c*u**2+a*u+b; B=u**2+d*u+f+A**power
    check(f'{n}: full power Jacobian',jac(A,B)==-2*u**3)
    D=s.expand(a**2-4*c*b)
    check(f'{n}: outside discriminant resonance',s.degree(D,c)>1)
    check(f'{n}: noncollapsed critical line',s.diff(b,c)!=0)
    # Preserve the alpha=0 fiber; do not invert c.
    check(f'{n}: identity at zero of leading coefficient',
          jac(A,B).subs(c,0)==-2*u**3)
    E=s.Poly(s.resultant(A-X,B-Y,u),c)
    check(f'{n}: whole-ring monic elimination',
          E.degree()>0 and not E.LC().free_symbols.intersection({X,Y}))
    check(f'{n}: elimination vanishes',
          s.expand(E.as_expr().subs({X:A,Y:B}))==0)
# This is a polynomial A only, not a power-Jacobian map or counterexample.
alpha=c**2-1; a=c**2; b=(c**2+1)/4
check('resonant excluded A: exact discriminant',s.expand(a*a-4*alpha*b)==1)
check('resonant excluded A: b remains nonconstant',s.diff(b,c)!=0)
check('deliberate mate mutation fails',jac(A,B+c)!=-2*u**3)
out={'scope':'three declared exact pairs with arbitrary-degree target shears, independent full resultant oracle, and an excluded resonant A control; not a universal proof',
     'passed':len(checks),'failed':0,'checks':checks}
Path(__file__).with_name('nonmonic-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['scope','passed','failed']}))
