#!/usr/bin/env python3
"""Exact checks of the slope-one endpoint adapter. Not a JC2 proof or full gate."""
from __future__ import annotations
import hashlib
import json
import platform
from pathlib import Path
import sympy as S

x,y,t,z=S.symbols('x y t z')
count=0

def require(ok: bool, label: str) -> None:
    global count
    if not bool(ok):
        raise AssertionError(label)
    count += 1

def zero(expr: S.Expr, label: str) -> None:
    require(S.cancel(S.expand(expr)) == 0, label)

def jac(p: S.Expr,q: S.Expr) -> S.Expr:
    return S.diff(p,x)*S.diff(q,y)-S.diff(p,y)*S.diff(q,x)

def log_jac(p: S.Expr,q: S.Expr) -> S.Expr:
    return t*(S.diff(p,t)*S.diff(q,z)-S.diff(p,z)*S.diff(q,t))

def native(poly: S.Expr, degree: int) -> S.Expr:
    return S.expand(t**(-degree)*poly).subs({t:1/y,z:x*y}, simultaneous=True).expand()

def forbidden(poly: S.Expr, degree: int) -> list[tuple[int,int]]:
    return [(i,j) for (i,j),a in S.Poly(poly,t,z).terms() if a != 0 and i > degree+j]

# Literal original-field chart, with its sign retained.
zero(S.Matrix([[z,t],[-1/t**2,0]]).det()-1/t,'chart determinant')
for p,q in [(x+y**2,y),(x+x*y,x-y),((x*y-1)**2*y**4,y+x**3)]:
    pt=p.subs({x:t*z,y:1/t},simultaneous=True)
    qt=q.subs({x:t*z,y:1/t},simultaneous=True)
    zero(log_jac(pt,qt)-jac(p,q).subs({x:t*z,y:1/t},simultaneous=True),'native/log bracket')

# Off-shell edge equation, arbitrary coefficient functions, multiple indices.
p=S.Function('p')(t,z); q=S.Function('q')(t,z)
for dd,rr,ss in [(1,2,3),(2,3,5),(3,4,7)]:
    edge=(rr*dd*p-t*S.diff(p,t))*S.diff(q,z)-S.diff(p,z)*(ss*dd*q-t*S.diff(q,t))
    zero(log_jac(t**(-rr*dd)*p,t**(-ss*dd)*q)+t**(-(rr+ss)*dd)*edge,'off-shell edge sign/index')

# Independent symbolic chain-rule cancellation for the whole generating equation.
C,Cp,h,ht,hz,dd,ss,w,theta,theta_z,theta_w=S.symbols('C Cp h ht hz dd ss w theta theta_z theta_w',nonzero=True)
wz=-w/dd*(hz/h-Cp/C)
Dtw=w*(dd*h-t*ht)/(dd*h)
Fz=C**(-ss)*(theta_z+theta_w*wz)-ss*C**(-ss-1)*Cp*theta
DtF=C**(-ss)*theta_w*Dtw
left=(dd*h-t*ht)*Fz+hz*DtF
right=(dd*h-t*ht)/(dd*C**(ss+1))*(dd*C*theta_z-Cp*(ss*dd*theta-w*theta_w))
require(S.simplify(left-right)==0,'all-row generating chain rule')

# Endpoint identity in the original coefficient field.
Cz=S.Function('C')(z); Wz=S.Function('W')(z)
for rr,dd in [(2,1),(3,2),(4,3),(5,2)]:
    TN=Wz/Cz**rr
    L=dd*Cz*S.diff(TN,z)+rr*dd*S.diff(Cz,z)*TN
    zero(rr*Cz**(rr-1)*L-rr*dd*S.diff(Wz,z),'endpoint W derivative')

# Whole-equation rational controls: arbitrary C is handled in the written proof.
records=[]
for dd,rr,ss,Cexpr in [(1,2,3,z-1),(2,3,5,(z-1)*(z+2)),(3,4,7,(z-1)**2)]:
    H=y**dd*Cexpr.subs(z,x*y)
    kappa=S.Rational(3,2); cc=S.Rational(2,3)
    W=cc-kappa*x*y/(rr*dd)
    P=H**rr; Q=H**ss+W/H**rr
    zero(jac(H,x*y)+dd*H,'native H,z identity')
    zero(jac(P,Q)-kappa,'full rational native Keller control')
    require(S.denom(S.cancel(Q))!=1,'rational mate retains affine poles')
    Wc=cc-kappa*z/(rr*dd)
    for alpha,m in S.roots(Cexpr,z).items():
        want=rr*int(m)-(1 if Wc.subs(z,alpha)==0 else 0)
        # Polynomial gcd after translating to the root computes the exact pole order.
        num,den=S.fraction(S.cancel(Wc/Cexpr**rr))
        def multiplicity(f: S.Expr) -> int:
            ff=S.Poly(S.expand(f.subs(z,z+alpha)),z)
            return min(k[0] for k,a in ff.terms() if a!=0)
        require(multiplicity(den)-multiplicity(num)==want,'exact endpoint pole order')
    records.append({'d':dd,'r':rr,'s':ss,'C':str(Cexpr),'native_jacobian':'3/2','Q_polynomial':False})

# A corrected endpoint pole even though Q is an ORIGINAL polynomial.
for alpha in [S.Integer(1),S.Integer(2)]:
    c0=z-alpha
    p=c0**2+t**5
    q=c0**3+S.Rational(3,2)*t**5*c0
    P=native(p,4); Q=native(q,6)
    H=y**2*(x*y-alpha)
    zero(P-(H**2+1/y),'control P original-field substitution')
    zero(Q-(H**3+S.Rational(3,2)*y*(x*y-alpha)),'control Q original-field substitution')
    zero(jac(P,Q)-S.Rational(3,2),'control full native bracket')
    zero(log_jac(t**-4*p,t**-6*q)-S.Rational(3,2),'control full log bracket')
    require(S.denom(S.cancel(Q))==1,'control Q really polynomial')
    require(S.denom(S.cancel(P))==y,'control P really has y pole')
    require(forbidden(p,4)==[(5,0)],'unique forbidden P coefficient')
    require(forbidden(q,6)==[],'all Q coefficients satisfy native wedge')
    edge=(4*p-t*S.diff(p,t))*S.diff(q,z)-S.diff(p,z)*(6*q-t*S.diff(q,t))
    zero(edge+S.Rational(3,2)*t**10,'correct endpoint N=10')
    require(S.Poly(edge,t).coeff_monomial(t**9)==0,'N-1 is not the endpoint')
    # Binomial expansion gives the raw residual. All lower corrected channels vanish.
    raw=S.expand(q-c0**3*sum(S.binomial(S.Rational(3,2),j)*t**(5*j)/c0**(2*j) for j in range(3)))
    for j in range(1,10):
        zero(S.expand(raw).coeff(t,j),'vanishing pre-endpoint raw/corrected channel')
    TN=S.expand(raw).coeff(t,10)
    zero(TN+S.Rational(3,8)/c0,'exact corrected T_10')
    require(S.denom(S.cancel(TN))!=1,'T_10 pole despite polynomial Q')
    W=c0**2*TN
    zero(W+S.Rational(3,8)*(z-alpha),'exact W affine numerator')
    zero(4*S.diff(W,z)+S.Rational(3,2),'correct endpoint sign')
    require(S.cancel(4*S.diff(-W,z)+S.Rational(3,2))!=0,'opposite-sign mutation rejected')

# Pairwise class is non-diagonal but remains a class of corrected coefficients.
W=2-S.Rational(3,8)*z
zero(W.subs(z,1)-W.subs(z,-2)+S.Rational(9,8),'individual root-value difference')
require(W.subs(z,1)!=W.subs(z,-2),'non-diagonal endpoint values')

result={'status':'EXACT-COMPUTATION','terminal_verdict':'OPEN',
        'scope':'exact adapter and negative controls; not independent proof review or full repository gate',
        'assertions':count,'python':platform.python_version(),'sympy':S.__version__,
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'whole_equation_rational_controls':records,
        'polynomial_Q_control':{'d':2,'r':2,'s':3,'N':10,'kappa':'3/2',
             'P':'[y^2(xy-alpha)]^2+1/y',
             'Q':'[y^2(xy-alpha)]^3+(3/2)y(xy-alpha)',
             'T_N':'-3/[8(z-alpha)]','P_forbidden_coefficient':[5,0],
             'Q_forbidden_coefficients':[]}}
out=Path(__file__).with_name('results')/'log-chart.json';out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps(result,indent=2,sort_keys=True))
