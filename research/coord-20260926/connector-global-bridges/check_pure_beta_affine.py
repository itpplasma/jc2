"""Exact checks for the affine-generator pure-beta exclusion.

The universal arguments are in pure-beta-affine-generator-exclusion.md.
These identities and hostile controls are corroboration, not independent review.
Requires Python 3 and SymPy; no floating point or Keller-pair degree search.
"""
from __future__ import annotations
import json
import sympy as s

checks: list[str] = []
def zero(name: str, expression: s.Expr) -> None:
    if s.factor(s.cancel(expression)) != 0:
        raise AssertionError((name, s.factor(s.cancel(expression))))
    checks.append(name)

def sign_reduce(expression: s.Expr, epsilon: s.Symbol) -> s.Expr:
    num, den = s.fraction(s.cancel(expression))
    return s.rem(num, epsilon**2 - 1, epsilon) / den

x,y,z,n,t,epsilon,sp = s.symbols('x y z n t epsilon sigma', nonzero=True)
a0,a1 = s.symbols('a0 a1', nonzero=True)
# Generic quadratic-in-x field. No chart or source realization is assumed here.
A=s.Function('A')(y); q=s.Function('q')(y); f=s.Function('f')(y)
U=s.diff(A,y)*x*x+(s.diff(q,y)+(n-1)*t)*x+s.diff(f,y)
W=-2*A*x-q
E=s.diff(A,y)*q*q-2*A*q*(s.diff(q,y)+(n-1)*t)+4*A*A*s.diff(f,y)
xs=-q/(2*A)
zero('generic exact divergence',s.diff(U,x)+s.diff(W,y)-(n-1)*t)
zero('generic W elimination',W.subs(x,xs))
zero('generic U eliminant',U.subs(x,xs)-E/(4*A*A))
det=s.diff(U,x)*s.diff(W,y)-s.diff(U,y)*s.diff(W,x)
zero('generic determinant eliminant',det.subs(x,xs)-s.diff(E,y)/(2*A)+s.diff(A,y)*E/A**2)
# Independent formal derivative symbols check the complete n-dependent identity.
a,ap,b,bp,fp,v=s.symbols('a ap b bp fp v')
qv=-epsilon*a+t*y+b*v
qp=-epsilon*ap+t+(bp+n*b/y)*v
F=(n*a+y*ap)*qv**2-2*a*y*qv*(qp+(n-1)*t)+4*a*a*y*v*fp
T=n*a-y*ap
Fexpanded=T*(a*a-t*t*y*y)+y*v*(4*a*a*fp+2*epsilon*a*a*bp-2*t*(T*b+a*y*bp))-v*v*(T*b*b+2*a*y*b*bp)
zero('full arbitrary-a b f identity',sign_reduce(F-Fexpanded,epsilon))
# Low coefficients for affine a: valid through degree n, not all coefficients.
aff=a0+a1*y
flow=s.Poly(s.expand((n*aff-y*a1)*(aff*aff-t*t*y*y)),y)
expected=[n*a0**3,(3*n-1)*a0*a0*a1,a0*((3*n-2)*a1*a1-n*t*t),(n-1)*a1*(a1*a1-t*t)]
for j,e in enumerate(expected): zero(f'affine low coefficient {j}',flow.nth(j)-e)
# At a simple zero of a, q=0 gives an invariant line with quadratic tangent field.
r=s.symbols('r',nonzero=True)
Qat=s.symbols('Qat')
Fr=F.subs({a:0,ap:a1,y:r,qv:Qat})
zero('simple-root eliminant value',s.expand(F.subs(a,0))-y*ap*(t*y+b*v)**2)
# Spectral degree strata, including n=2.
f0,f1,f2=expected[:3]
# For n>=3: degree 3 impossible because F'(0)=f1 !=0, while 2 sigma a y has zero constant.
zero('cubic residual constant coefficient',flow.diff().nth(0)-f1)
# Degree <=2 forces a1^2=t^2. Then F2 !=0 and the constant/leading equations give negative sigma.
f2_reduced=2*(n-1)*a0*t*t
sigma_negative=-(n-1)*(3*n-1)*t*t/n
zero('n>=3 quadratic forced sigma',f1*f2_reduced+2*sigma_negative*a1*f0)
# n=2, degree 2: the two necessary equations solve exactly to sigma<0.
sq=s.symbols('sq')
relations=[20*sq-10*t*t+4*sp,9*sq+8*t*t+4*sp]
solution={sq:18*t*t/s.Integer(11),sp:-125*t*t/s.Integer(22)}
for j,rel in enumerate(relations):zero(f'n=2 quadratic relation {j}',rel.subs(solution))
zero('n=2 quadratic elimination',s.resultant(*relations,sq)-(250*t*t+44*sp))
# n=2, degree 1: F2=0, so a1^2=t^2/2. Apply the determinant equation at its single root.
r1=-2*a0/(5*a1)
expr=5*a0*a0*a1-2*sp*(a0+a1*r1)*r1
zero('n=2 linear spectral condition',expr-(a0*a0/(25*a1))*(125*a1*a1+12*sp))
zero('n=2 linear forced negative sigma',(125*a1*a1+12*sp).subs({a1*a1:t*t/2,sp:-125*t*t/s.Integer(24)}))
# Weighted zero-field obstruction when a(0)=0: wt(x)=-n, wt(y)=1.
beta=n*t-epsilon*a1; gamma=epsilon*a1-t
V0z=(beta+n*gamma)*z+(1-n)*a1*z*z
zero('logistic zero-weight z equation',V0z-(n-1)*a1*z*(epsilon-z))
c0,c1,c2=s.symbols('c0 c1 c2'); pol=c0+c1*z+c2*z*z
zero('weight-gamma eigen-operator',V0z*s.diff(pol,z)-2*a1*z*pol-a1*z*((n-1)*(epsilon-z)*s.diff(pol,z)-2*pol))
for nn in range(2,10):
    for degree in range(9):
        op=(nn-1)*(epsilon-z)*s.diff(z**degree,z)-2*z**degree
        zero(f'n={nn}, degree={degree} terminal multiplier',s.expand(op).coeff(z,degree)+((nn-1)*degree+2))
# Check full polynomial perturbations raise the chosen weight, with a(0)=0.
for nn in range(2,7):
    aa=a1*y+2*y*y+3*y**4
    bb=1+5*y+7*y**3
    ff=2*y+3*y*y+11*y**5
    hh=ff+aa*(x*x*y**nn-(-1)**nn*x)+bb*x*y**nn
    uu=nn*t*x+s.diff(hh,y); ww=-t*y-s.diff(hh,x)
    be=nn*t-(-1)**nn*a1; ga=(-1)**nn*a1-t
    u0=be*x+(nn+1)*a1*x*x*y**nn
    w0=ga*y-2*a1*x*y**(nn+1)
    for name,poly,derivative_weight in [('x',uu-u0,nn),('y',ww-w0,-1)]:
        for (i,j),coef in s.Poly(s.expand(poly),x,y).terms():
            assert j-nn*i+derivative_weight>0,(nn,name,i,j,coef)
        checks.append(f'n={nn} {name} perturbation strictly raises weight')
# All-degree formulas calibrated at nonconstant b and higher f, not only constant coefficients.
for nn in range(2,9):
    aa=a0+a1*y; bb=1+2*y+3*y**3; ff=y+2*y*y+5*y**(nn+4)
    AA=aa*y**nn; qq=bb*y**nn-(-1)**nn*aa+t*y
    FF=s.expand((nn*aa+y*s.diff(aa,y))*qq**2-2*aa*y*qq*(s.diff(qq,y)+(nn-1)*t)+4*aa*aa*y**(nn+1)*s.diff(ff,y))
    lower=s.expand((nn*aa-y*s.diff(aa,y))*(aa*aa-t*t*y*y))
    for j in range(nn+1): zero(f'n={nn} complete low jet {j}',FF.coeff(y,j)-lower.coeff(y,j))
    r=-a0/a1
    zero(f'n={nn} exceptional simple root',FF.subs(y,r)-r*a1*qq.subs(y,r)**2)
# Sharp hostile control: rational first integral exists, but not a polynomial eigenpair.
for nn in [2,3,4,5]:
    hh,kk=s.Integer(2),s.Integer(3); tt=(hh+kk)/s.Integer(nn-1)
    aa=(-1)**nn*(kk+tt); zz=x*y**nn
    uu=x*(hh+(nn+1)*aa*zz); ww=y*(kk-2*aa*zz)
    first=x**(kk*(nn-1))*((-1)**nn-zz)**(kk*(nn+1)+2*hh)/y**(hh*(nn-1))
    zero(f'n={nn} surviving rational integral',uu*s.diff(first,x)+ww*s.diff(first,y))
    # A rational eigenfunction at n=2,3 demonstrates that polynomiality is indispensable.
    if nn in [2,3]:
        eig=y/((-1)**nn-zz)**(2//(nn-1))
        zero(f'n={nn} rational gamma eigenfunction',uu*s.diff(eig,x)+ww*s.diff(eig,y)-kk*eig)
        assert s.denom(s.cancel(eig))!=1
        checks.append(f'n={nn} rational eigenfunction rejected by polynomial requirement')
# A signed-weight genuine field pair is permitted if positivity is removed.
zero('signed weight control Jacobian',s.diff(x,x)*s.diff(y,y)-1)
zero('signed weight control divergence',n*t-t-(n-1)*t)
# Squarefree higher-a reduction: the leading low coefficient, when 3m<=n, contradicts deg F<=m+2.
for mm in range(2,5):
    am=s.symbols('am',nonzero=True)
    aa=1+y+am*y**mm
    fl=s.Poly(s.expand((n*aa-y*s.diff(aa,y))*(aa*aa-t*t*y*y)),y)
    zero(f'm={mm} high fixed low-jet coefficient',fl.nth(3*mm)-(n-mm)*am**3)
print(json.dumps({'status':'PASS','sympy_version':s.__version__,'named_checks_passed':len(checks),'checks':checks,'scope':'Exact identities and finite controls only; no independent proof review or source realization.'},indent=2))
