#!/usr/bin/env python3
"""Exact R12-10 regressions, not a proof of universal H9/H10.

Predictions P1-P10 were remotely committed before these checks.  Production
row reconstruction is checked against direct derivatives, full coefficient
linear algebra, and rational identities.  Nilpotents are reduced by their
actual power ideals.  No numerical sampling or geometric-point test is used.
Run next to sourceclass.py; requires Python 3.10+ and SymPy.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import platform
import signal
import time
import sympy as sp
from sourceclass import Contact, z, t, s

HERE=Path(__file__).resolve().parent
START=time.perf_counter()
CHECKS: list[dict[str,object]]=[]
Q=sp.Rational
lam,b,c,a,u,v,kappa,eps=sp.symbols('lambda b c a u v kappa epsilon')
x=sp.Symbol('x')


def alarm_handler(_signum,_frame):
    raise TimeoutError('R12-10 exact checker exceeded 40 seconds')


if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,alarm_handler)
    signal.alarm(40)


def require(label: str, condition: bool) -> None:
    passed=bool(condition)
    CHECKS.append({'label':label,'pass':passed})
    print(('PASS ' if passed else 'FAIL ')+label,flush=True)
    if not passed:
        raise AssertionError(label)


def equal(label: str, lhs, rhs=0) -> None:
    require(label,sp.expand(lhs-rhs)==0)


def rational_equal(label: str, lhs, rhs=0) -> None:
    require(label,sp.cancel(lhs-rhs)==0)


def jac(F,G,p=z,q=t):
    return sp.expand(sp.diff(F,p)*sp.diff(G,q)-sp.diff(F,q)*sp.diff(G,p))


def trunc(expr,parameter,order: int):
    # Exact remainder modulo the specified monic power, not a tangent test.
    return sp.expand(sp.rem(sp.expand(expr),parameter**order,parameter))


def L(contact,j,W):
    gamma=Q(contact.S-j,contact.M)
    return sp.expand(contact.B*sp.diff(W,z)+(1-gamma)*sp.diff(contact.B,z)*W)


h=z*z+1
k=z**3+Q(3,2)*z
base=Contact(h,k,2,3)
fixtures=[('23',base),
          ('23E2',Contact(z**4+z,z**6+Q(3,2)*z**3+Q(3,8),2,3)),
          ('34',Contact(z**3+z,z**4+Q(4,3)*z*z+Q(2,9),3,4)),
          ('scaled',Contact(2*h,3*k,2,3,2)),
          ('translated',Contact(h.subs(z,z+a),k.subs(z,z+a),2,3))]

# P1: literal splittings checked without choosing a generic matrix pivot.
for name,Ct in fixtures:
    I,J=Ct.bezout()
    equal(name+' literal Bezout',sp.diff(Ct.B,z)*I+Ct.B*J,1)
    for j in (1,2,Ct.S,Ct.S+1):
        U=z**3+2*z+1
        V=z*z-z+3
        source=sp.expand(sp.diff(U,z)+(Ct.S-j)*V)
        defect=sp.expand(sp.diff(Ct.B,z)*U+Ct.M*Ct.B*V)
        Uc,Vc,fc,gc,remainder=Ct.row(j,defect)
        equal(f'{name} row {j} quotient annihilates Theta',Ct.divide(j,source)[1],remainder)
        W,r=Ct.divide(j,source-sp.diff(Uc,z)-(Ct.S-j)*Vc)
        equal(f'{name} row {j} zero residual',r)
        equal(f'{name} row {j} left inverse U',Uc+Ct.B*W,U)
        equal(f'{name} row {j} left inverse V',Vc-sp.diff(Ct.B,z)*W/Ct.M,V)
        for power in range(Ct.d-1):
            rr=z**power
            equal(f'{name} row {j} source section {power}',Ct.source_projection(j,Ct.sigma(rr)),rr)
    if name=='translated':
        equal('translation specialization certificate I',I.subs(a,0),base.bezout()[0])
        Bd,Id,Jd=[trunc(item.subs(a,eps),eps,3) for item in (Ct.B,I,J)]
        equal('cubic nilpotent base-change Bezout',trunc(sp.diff(Bd,z)*Id+Bd*Jd,eps,3),1)
        require('nilpotent translated coefficient retained',Bd.coeff(eps,1)!=0)
        e_poly=z**4+(1+a)*z+2
        rp=Ct.source_projection(5,e_poly)
        equal('source projection specializes without rank assumption',rp.subs(a,0),base.source_projection(5,e_poly.subs(a,0)))

# P2: an independent finite full-row linear-algebra oracle for ideal equality.
# At row 1, all equations are linear, so equality of rational coefficient
# row spaces is equality of the generated polynomial ideals in this fixture.
fvars=sp.symbols('f0:4')
gvars=sp.symbols('g0:5')
dvars=sp.symbols('d0:4')
ftrial=sum(fvars[i]*z**i for i in range(4))
gtrial=sum(gvars[i]*z**i for i in range(5))
dtrial=sum(dvars[i]*z**i for i in range(4))
F=t**2*h+t*ftrial
G=t**3*k+t**2*gtrial
source1=jac(F,G).coeff(t,3)
defect1=sp.expand(G**2-F**3).coeff(t,5)-dtrial
_,_,fcan,gcan,r=base.row(1,dtrial)
direct=sp.Poly(source1,z).all_coeffs()+sp.Poly(defect1,z).all_coeffs()
canonical=(sp.Poly(ftrial-fcan,z).all_coeffs()+sp.Poly(gtrial-gcan,z).all_coeffs()+sp.Poly(base.C*r,z).all_coeffs())
variables=fvars+gvars+dvars
Mdir,rhsdir=sp.linear_eq_to_matrix(direct,variables)
Mcan,rhscan=sp.linear_eq_to_matrix(canonical,variables)
require('row-ideal oracle has homogeneous equations',rhsdir.is_zero_matrix and rhscan.is_zero_matrix)
rankdir,rankcan=Mdir.rank(),Mcan.rank()
require('direct and canonical ideals have equal coefficient rank',rankdir==rankcan)
require('direct and canonical ideals have identical coefficient span',Mdir.col_join(Mcan).rank()==rankdir)

# P3/P4: direct rational derivative is independent of canonical row recursion.
Wfun=sp.Function('W')(t)
Ffun=z*z*t**6/Wfun**2+Wfun
Gfun=z**3*t**9/Wfun**3+Q(3,2)*z*t**3
rational_equal('arbitrary W exact complete source',sp.diff(Ffun,z)*sp.diff(Gfun,t)-sp.diff(Ffun,t)*sp.diff(Gfun,z),-Q(3,2)*t**3*sp.diff(Wfun,t))
rational_equal('arbitrary W exact complete defect',Gfun**2-Ffun**3,-Q(3,4)*z*z*t**6-Wfun**3)
W=t*t-lam/3
Fexact=z*z*t**6/W**2+W
Gexact=z**3*t**9/W**3+Q(3,2)*z*t**3
Dexact=t**6*base.B+lam*t**4-lam*lam*t*t/3+lam**3/27
rational_equal('source-free family complete rational source',sp.diff(Fexact,z)*sp.diff(Gexact,t)-sp.diff(Fexact,t)*sp.diff(Gexact,z),-3*t**4)
rational_equal('source-free family complete rational defect',Gexact**2-Fexact**3,Dexact)

fs,gs,rhos=base.canonical({2:lam,4:b,6:c},6)
equal('three-parameter source rho4',rhos[4],-b-lam**2/3)
equal('three-parameter source rho6',rhos[6],-2*c-Q(4,3)*lam*b-Q(10,27)*lam**3)
for j in (1,2,3,5):
    equal(f'three-parameter source rho{j}',rhos[j])
g4=b+lam**2/3
g6=c-lam**3/27
equal('literal source generator relation rho4',rhos[4],-g4)
equal('literal source generator relation rho6',rhos[6],-2*g6-Q(4,3)*lam*g4)
equal('literal inverse generator relation g6',-rhos[6]/2+Q(2,3)*lam*rhos[4],g6)
equal('old fixed-line exact quadratic obstruction',rhos[4].subs({b:0,c:0}),-lam**2/3)
equal('free d4 fixed d6 exact cubic obstruction',rhos[6].subs({b:-lam**2/3,c:0}),Q(2,27)*lam**3)
# The derivative formula predicts ALL coefficients, verified here on this jet.
vjet=sp.series((1-lam*s*s-b*s**4-c*s**6)**Q(1,3),s,0,7).removeO().expand()
for j in range(1,7):
    equal(f'cube-root source formula row {j}',rhos[j],-Q(3,2)*(2-j)*vjet.coeff(s,j))
    equal(f'cube-root F formula row {j}',fs[j],sp.series(z*z/vjet**2+vjet,s,0,7).removeO().expand().coeff(s,j))
    equal(f'cube-root G formula row {j}',gs[j],sp.series(z**3/vjet**3+Q(3,2)*z,s,0,7).removeO().expand().coeff(s,j))
FF=sum(fs[j]*t**(2-j) for j in range(7))
GG=sum(gs[j]*t**(3-j) for j in range(7))
Jjet=jac(FF,GG)
Djet=sp.expand(GG**2-FF**3)
for j in range(1,7):
    equal(f'direct full nonlinear source row {j}',Jjet.coeff(t,4-j),rhos[j])
    equal(f'direct full nonlinear defect row {j}',Djet.coeff(t,6-j),{2:lam,4:b,6:c}.get(j,0))

# P5: finite support and nilpotent orders, with complete direct products.
def family_row(r):
    ff=(r+1)*lam**r*z*z/3**r-(lam/3 if r==1 else 0)
    gg=sp.binomial(r+2,2)*lam**r*z**3/3**r
    return sp.expand(ff),sp.expand(gg)


for exponent in range(1,7):
    Ffinite=t*t*h+sum(family_row(r)[0]*t**(2-2*r) for r in range(1,exponent))
    Gfinite=t**3*k+sum(family_row(r)[1]*t**(3-2*r) for r in range(1,exponent))
    equal(f'complete nilpotent source order {exponent}',trunc(jac(Ffinite,Gfinite)+3*t**4,lam,exponent))
    equal(f'complete nilpotent defect order {exponent}',trunc(Gfinite**2-Ffinite**3-Dexact,lam,exponent))
    ff,gg=family_row(exponent)
    equal(f'first omitted F coefficient order {exponent}',ff.coeff(z,2),(exponent+1)*lam**exponent/3**exponent)
    equal(f'first omitted G coefficient order {exponent}',gg.coeff(z,3),sp.binomial(exponent+2,2)*lam**exponent/3**exponent)
    if exponent>1:
        require(f'lower nilpotent power survives order {exponent}',trunc(lam**(exponent-1),lam,exponent)!=0)
for NF,NG in ((0,0),(1,4),(2,3),(5,8),(10,7),(8,12)):
    exponent=min(NF//2+1,NG//2+1)
    coeffs=[]
    for r in range(1,max(NF,NG)//2+4):
        ff,gg=family_row(r)
        if 2*r>NF: coeffs+=sp.Poly(ff,z).coeffs()
        if 2*r>NG: coeffs+=sp.Poly(gg,z).coeffs()
    # Univariate gcd is an exact independent oracle for this finite prefix.
    gcd_poly=sp.Poly(sp.gcd_list(coeffs),lam).monic().as_expr()
    equal(f'tail ideal finite oracle caps {NF},{NG}',gcd_poly,lam**exponent)

# P6/P7: retain all nilpotents while testing the literal inverse-image mark.
for H,R,Lcenter in ((1,6,8),(2,7,10),(4,9,12)):
    center=1+c*t**Lcenter
    exponent=4
    Ffinite=t*t*h+sum(family_row(r)[0]*t**(2-2*r) for r in range(1,exponent))
    recovered=sp.expand(Ffinite.subs(z,(x-center)*t**(-R)))
    forbidden=sp.expand(recovered.coeff(x,0)).coeff(t,2+2*(Lcenter-R))
    equal(f'unit descent coefficient H={H},R={R},L={Lcenter}',forbidden,c*c)
    equal(f'nilpotent unit descent coefficient H={H}',trunc(forbidden,lam,exponent),c*c)
for degree in (2,3,4,6):
    center=1+c*t**8
    leading=sp.Integer(2)
    hh=leading*z**degree+z+1
    lower=(1+eps)*z**degree+eps*z
    FF=t**2*hh+t*lower
    recovered=sp.expand(FF.subs(z,(x-center)*t**(-6)))
    equal(f'general degree {degree} unit descent coefficient',recovered.coeff(x,0).coeff(t,2+2*degree),leading*(-c)**degree)
# Equality-line control (not a source solution) falsifies removing strictness.
Fequality=t*t*h+z**3
recovered=sp.expand(Fequality.subs(z,(x-t**8)*t**(-6)))
equal('angular equality line can cancel the purported unit',recovered.coeff(x,0).coeff(t,6),0)

# P8-P10: literal nilpotent separators and explicit saturation multipliers.
for exponent in range(1,8):
    A=eps*u
    Se=sum(kappa**(exponent-1-q)*A**q for q in range(exponent))
    equal(f'exact saturation power identity exponent {exponent}',-(A-kappa)*Se+A**exponent,kappa**exponent)
    equal(f'nilpotent saturation certificate exponent {exponent}',trunc(-(A-kappa)*Se-kappa**exponent,eps,exponent),0)
# Exact annihilator calculation for a putative unit-valued dual in dual numbers.
l0,l1=sp.symbols('l0 l1')
equal('dual annihilator forces zero constant coefficient',trunc((l0+l1*eps)*eps,eps,2),l0*eps)
equal('nonlinear unit separator without exact unit dual',trunc(-(1+eps*u)*(eps*u-1),eps,2),1)
A=a*u+b*v
reduce_power_ideal=lambda expr: trunc(trunc(expr,a,2),b,3)
equal('two-generator nilpotent fourth power vanishes',reduce_power_ideal(A**4),0)
equal('two-generator cube survives with its multiplicity',reduce_power_ideal(A**3),3*a*b*b*u*v*v)
require('nilpotent exponent four cannot be replaced by three',reduce_power_ideal(A**3)!=0)
Se=sum(kappa**(3-q)*A**q for q in range(4))
equal('two-generator literal saturation certificate',reduce_power_ideal(-(A-kappa)*Se-kappa**4),0)
# Record actual power-ideal multipliers instead of merely reducing to zero.
qa=sp.Integer(0)
qb=sp.Integer(0)
for monomial,coef in sp.Poly(sp.expand(A**4),a,b).terms():
    pa,pb=monomial
    if pa>=2:
        qa+=coef*a**(pa-2)*b**pb
    elif pb>=3:
        qb+=coef*a**pa*b**(pb-3)
    else:
        raise AssertionError('Pigeonhole exponent failed')
equal('explicit nilpotent-power witnesses',qa*a*a+qb*b**3,A**4)
equal('complete lifted kappa^4 identity',-(A-kappa)*Se+qa*a*a+qb*b**3,kappa**4)
# Koszul contraction in degree 1 is exactly this multiplication identity.
g=eps*u-1
multiplier=-(1+eps*u)
equal('base-change-exact one-equation Koszul contraction',trunc(multiplier*g,eps,2),1)

if hasattr(signal,'SIGALRM'):
    signal.alarm(0)
summary={
    'status':'PASS','new_assertions':len(CHECKS),'failures':0,
    'python':platform.python_version(),'sympy':sp.__version__,
    'seconds':round(time.perf_counter()-START,3),
    'scope':'Finite exact regressions for author proofs; NOT universal H9/H10 or independent review.',
    'prior_539_reexecuted':False,
    'repository_gate_executed':False,'lean_gate_executed':False,
    'files_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest()
                    for name in ('sourceclass.py','check_sourceclass_saturation.py')},
    'checks':CHECKS}
(HERE/'checker-results.json').write_text(json.dumps(summary,indent=2)+'\n')
print(f"TOTAL {len(CHECKS)} NEW PASS, 0 FAIL; {summary['seconds']} seconds")
