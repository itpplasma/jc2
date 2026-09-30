#!/usr/bin/env python3
"""Bounded exact source-Jacobian and independent resultant oracle."""
import json
from pathlib import Path
import sympy as S
u,c,X,Y,N=S.symbols('u c X Y N')
checks=[]
def check(label, condition):
    assert condition, label
    checks.append(label)
def jac(A,B):
    return S.expand(S.diff(A,u)*S.diff(B,c)-S.diff(A,c)*S.diff(B,u))
F=N**2*(2*N-3)/(27*(N-1))
D=N*(2*N-3)**2/(27*(2*N-1))
G=D-F
LC=-N**3*(2*N-3)**3/(729*(N-1)**2*(2*N-1)**2)
check('universal rational leading-coefficient identity',
      S.factor(G**2+2*N*G/3+F-LC)==0)
families=[c**n for n in range(2,8)]
families += [(c-2)**2*(c+1)**3, (c**2+1)**2, 3*(c-1)**4]
for i,h in enumerate(families):
    d=-S.Rational(2,3)*S.diff(h,c)
    a=h+c*d
    f=S.integrate(S.cancel(S.Rational(2,9)*S.diff(h,c)*S.diff(h,c,2)
                         -S.Rational(2,27)*S.diff(h,c)**3/h),c)+7
    b=S.integrate(S.expand(c*S.diff(f,c)+(a*S.diff(d,c)-d*S.diff(a,c))/2),c)-5
    A=c*u**2+a*u+b; B=u**2+d*u+f
    check(f'{i}: full source Jacobian',jac(A,B)==-2*u**3)
    check(f'{i}: noncollapsed critical line',S.diff(f,c)!=0)
    # An independent elimination algorithm, rather than the displayed formula.
    E=S.resultant(A-X,B-Y,u)
    poly=S.Poly(E,c)
    n=S.degree(h,c); leading=S.Poly(h,c).LC()
    check(f'{i}: resultant constant leading',poly.degree()==4*n-2
          and S.simplify(poly.LC()-leading**4*LC.subs(N,n))==0)
    check(f'{i}: whole resultant vanishes',
          S.expand(E.subs({X:A,Y:B}))==0)
    check(f'{i}: mutated pair violates exact Jacobian',
          jac(A,B+c)!=-2*u**3)
check('collapsed constant-h control',
      jac(c*u**2+u,u**2)==-2*u**3 and (c*u**2+u).subs(u,0)==0)
check('simple-root h violates required divisibility',S.rem(S.diff(c,c)**3,c,c)!=0)
out={'scope':'nine declared exact families, symbolic identity and two negative controls; not universal proof',
     'passed':len(checks),'failed':0,'checks':checks}
Path(__file__).with_name('quadratic-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ('scope','passed','failed')}))
