#!/usr/bin/env python3
"""R16-C0 exact scoped regression checks; no JC2 decision procedure.
Predictions: native decoder/Poisson identities and the finite exterior certificate
pass; Laurent controls fail polynomial membership; finite-row tests are not
universal proofs. Independent symbolic proofs are in the review note.
"""
from __future__ import annotations
import contextlib
import hashlib
import io
import itertools
import json
from pathlib import Path
import platform
import runpy
import sympy as s

ROOT = Path(__file__).resolve().parent
counts: dict[str, int] = {}

def check(condition: bool, group: str, detail: object = '') -> None:
    if not condition:
        raise AssertionError((group, detail))
    counts[group] = counts.get(group, 0) + 1

def eq(expr: s.Expr, group: str, detail: object = '') -> None:
    check(s.cancel(s.expand(expr)) == 0, group, detail)

x,y,q,w,r,t,p,U,V,z,Z = s.symbols('x y q w r t p U V z Z')
T=w*(w-1)
def jac(f,g):
    return s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)
def pb(f,g,n):
    return ((2*w-1)*(s.diff(f,q)*s.diff(g,r)-s.diff(f,r)*s.diff(g,q))
            +q**n*(s.diff(f,q)*s.diff(g,w)-s.diff(f,w)*s.diff(g,q))
            +n*r*q**(n-1)*(s.diff(f,w)*s.diff(g,r)-s.diff(f,r)*s.diff(g,w)))

# X2: direct differentiation on the original plane, not a Poisson assumption.
for n in (2,3,4,6):
    D=1+x**n*y
    Q=x*D; W=D**n
    R=sum(s.binomial(n,j)*x**(n*(j-1))*y**j for j in range(1,n+1))
    eq(Q**n*R-W*(W-1),'decoder')
    eq(jac(Q,W)-n*Q**n,'decoder')
    eq(jac(Q,R)-n*(2*W-1),'decoder')
    eq(jac(W,R)-n*n*R*Q**(n-1),'decoder')
    if n%2==0:
        for h in (Q,W,R):
            check(h.subs({x:1,y:0})==h.subs({x:-1,y:-2}),'decoder_collision')
    # Sum of two brackets = 1 in the quotient, not a decomposable two-vector.
    b=pb(q,r*(2*w-1),n)-s.Rational(6,n-1)*pb(w,r*q,n)-1
    eq(b.subs(r,T/q**n),'sum_of_brackets')

# Exact replay with byte-for-byte Git blob validation.
source=ROOT/'inputs/verify_separator_short.py'
source_bytes=source.read_bytes()
blob=hashlib.sha1(b'blob '+str(len(source_bytes)).encode()+b'\0'+source_bytes).hexdigest()
check(blob=='1d147e13abd66ad2ec09b6941bc95fc3f11a61ca','certificate_provenance')
with contextlib.redirect_stdout(io.StringIO()):
    d=runpy.run_path(str(source))
# Independent native quotient-ring Poisson oracle, not the source localization.
qq,zz,rr=d['q'],d['z'],d['r']; basis=d['basis']
def native_beta(a):
    out=0
    for (i,j),coef in a.items():
        f,g=basis[i],basis[j]
        out+=s.Rational(coef.numerator,coef.denominator)*(2*qq**2*(s.diff(f,qq)*s.diff(g,zz)-s.diff(f,zz)*s.diff(g,qq))
            +zz*(s.diff(f,qq)*s.diff(g,rr)-s.diff(f,rr)*s.diff(g,qq))
            +4*qq*rr*(s.diff(f,zz)*s.diff(g,rr)-s.diff(f,rr)*s.diff(g,zz)))
    return s.rem(s.expand(out),zz**2-1-4*qq**2*rr,zz)
for name in ('K','A','B','C','D','E','F','G','H','I','J','L','M'):
    eq(native_beta(d[name]),'separator_native_kernel',name)
eq(native_beta(d['xi'])-1,'separator_native_kernel','xi')
# Independent wedge oracle: the six-term coefficient formula on each 4-subset.
def wc(a,b,ijkl):
    i,j,k,l=ijkl
    get=lambda f,i,j:s.Rational(f.get((i,j),0))
    return (get(a,i,j)*get(b,k,l)-get(a,i,k)*get(b,j,l)+get(a,i,l)*get(b,j,k)
            +get(a,j,k)*get(b,i,l)-get(a,j,l)*get(b,i,k)+get(a,k,l)*get(b,i,j))
nonzero=False
for ijkl in itertools.combinations(range(len(basis)),4):
    lhs=18*wc(d['xi'],d['xi'],ijkl)
    rhs=sum(c*wc(d[a],d[b],ijkl) for c,a,b in [(36,'xi','K'),(-9,'A','B'),(6,'C','D'),(18,'E','F'),(-6,'G','H'),(12,'I','J'),(4,'L','L'),(56,'M','M')])
    check(lhs==rhs,'separator_exterior_coordinates',ijkl)
    nonzero |= lhs != 0
check(nonzero,'separator_nondecomposable')

# U3: independent ambient bracket vs the complete Laurent row law.
for k in range(-3,4):
  for ell in range(-3,4):
    def native(k,h):
        a=max(0,(-k+1)//2)
        return q**(k+2*a)*r**a*h
    hk=1+(k+4)*w+w*w; hl=2+(ell+4)*w
    f=native(k,hk); g=native(ell,hl)
    a=max(0,(-k+1)//2); b=max(0,(-ell+1)//2)
    H=T**a*hk; K=T**b*hl
    expected=q**(k+ell+1)*(k*H*s.diff(K,w)-ell*s.diff(H,w)*K)
    eq(pb(f,g,2).subs(r,T/q**2)-expected,'u3_row_law',(k,ell))
for cap in (3,5,7):
    def elem(seed):
        ans=0; rows={}
        for k in range(-cap,cap+1):
            a=max(0,(-k+1)//2)
            h=seed+(k+cap+2)*w+(seed+k*k)*w*w
            ans+=q**(k+2*a)*r**a*h
            rows[k]=T**a*h
        return ans,rows
    f,H=elem(1);g,K=elem(3)
    cross=pb(f,g,2).subs(r,0)
    for j in (0,1):
        actual=s.expand(cross.subs(w,j)).coeff(q,0)
        u2=s.cancel(H[-2]/T).subs(w,j);v2=s.cancel(K[-2]/T).subs(w,j)
        expected=s.diff(T,w).subs(w,j)*(H[1].subs(w,j)*v2-u2*K[1].subs(w,j))
        eq(actual-expected,'u3_cross_row',(cap,j))
for h in range(1,15):
    for a in range(1,10):
        for m in range(0,10):
            check((a*m>=((h*a+1)//2))==(m>=((h+1)//2)),'u3_rounding',(h,a,m))

# U2 BP: exact all-index identities, plus finite integer sign calibration.
m,j,ell,h,i=s.symbols('m j ell h i',integer=True)
e=m*ell-h;delta=m-j;N=m*ell*delta
eq((m-i)*e+delta*i*ell-N-(m-i)*(j*ell-h),'u2_bp_symbolic')
eq(m*e+delta-N-1-(m*(j*ell-h)+(m-j)-1),'u2_bp_symbolic')
for mm in range(2,9):
  for jj in range(1,mm):
    for ll in range(1,5):
      for hh in range(jj*ll):
        check(mm*(jj*ll-hh)+(mm-jj)-1>=2,'u2_bp_order',(mm,jj,ll,hh))
# Literal original derivative and denominator-root checks for RB calibrations.
for L in (z-1,(z-1)**2*(z+2)):
  for rr0 in (2,3):
    A=(rr0+1)*L+rr0*z*s.diff(L,z);B=L+z*s.diff(L,z)
    for D in (s.Integer(0),x*x+x):
      P=y*(y*L.subs(z,x*y)-1)**rr0+D
      py=s.diff(P,y)
      eq(py-(y*L.subs(z,x*y)-1)**(rr0-1)*(y*A.subs(z,x*y)-1),'u2_rb_native')
      xp=z*A;yp=1/A
      actual=s.diff(P,x).subs({x:xp,y:yp},simultaneous=True)
      expected=s.diff(D,x).subs(x,xp)+(-1)**(rr0-1)*rr0**rr0*B**(rr0-1)*s.diff(L,z)/A**(rr0+2)
      eq(actual-expected,'u2_rb_native')

# Finite-end controls: exact bracket and pole/divisibility failure, never JC2.
for n in (2,3,4):
  for b0 in (1,2,3):
    for mm in (1,2,3):
      FF=q**b0*w;GG=FF**mm+q**(-(b0+n-1))/s.Integer(b0+n-1)
      bracket=q**n*(s.diff(FF,q)*s.diff(GG,w)-s.diff(FF,w)*s.diff(GG,q))
      eq(bracket-1,'finite_end_rational_bracket')
      eq(GG.subs({q:1/t,w:p*t**b0},simultaneous=True)-p**mm-t**(b0+n-1)/s.Integer(b0+n-1),'finite_end_rational_index')
      check(b0+n-1>=2,'finite_end_ramified')
# Explicit top-(2,3) control, failing B2 membership of its q^-1 coefficient.
FF=q*q*w*w+1/q;GG=-s.Rational(2,3)*q**3*w**3-w
eq(q*q*(s.diff(FF,q)*s.diff(GG,w)-s.diff(FF,w)*s.diff(GG,q))-1,'coprime_laurent_control')
check(s.rem(s.Integer(1),T,w)!=0,'coprime_laurent_membership_failure')
# D1: inverse-different poles multiply to REGULAR differentials; finite lattice gap.
for ee in range(2,9):
    dq=ee*t**(ee-1)
    for jj in range(ee):
        product=s.cancel(t**(-jj)/ee*dq)
        check(product.is_polynomial(t),'inverse_different_regular_differential')
    for k in range(6):
        a=t**(k+1)/(k+1)
        eq(s.diff(a,t)/dq-t**(k+1-ee)/ee,'inverse_different_local_exactness')
    PP=x+x**(ee+1)*y;QQ=x**(-ee)/ee
    eq(jac(PP,QQ)-1,'d1_original_field_rational_control')
    eq(PP.subs({x:1/t,y:p*t**(ee+1)-t**ee},simultaneous=True)-p,'d1_original_field_rational_control')
    check(not QQ.is_polynomial(x,y),'d1_nonpolynomial_mate')

# P1: native transverse identity for a genuinely composed shear pair.
PP=x+y*y; QQ=y+PP**3
DP=lambda f:s.diff(QQ,y)*s.diff(f,x)-s.diff(QQ,x)*s.diff(f,y)
DQ=lambda f:-s.diff(PP,y)*s.diff(f,x)+s.diff(PP,x)*s.diff(f,y)
for aa in range(4):
  for bb in range(4):
    f=x**aa*y**bb;H=x**(aa+1)*y**bb/s.Integer(aa+1)
    eq(DP(s.diff(PP,x)*H)+DQ(s.diff(QQ,x)*H)-f,'p1_native_transverse_identity')
# Four inverse identities tested independently, with simultaneous substitutions.
for degree,mate_degree in ((2,3),(3,2),(4,2),(2,4)):
    PP=x+y**degree;QQ=y+PP**mate_degree
    AA=U-(V-U**mate_degree)**degree;BB=V-U**mate_degree
    eq(AA.subs({U:PP,V:QQ},simultaneous=True)-x,'inverse_identity_1')
    eq(BB.subs({U:PP,V:QQ},simultaneous=True)-y,'inverse_identity_2')
    eq(PP.subs({x:AA,y:BB},simultaneous=True)-U,'inverse_identity_3')
    eq(QQ.subs({x:AA,y:BB},simultaneous=True)-V,'inverse_identity_4')

result={'status':'PASS','terminal_verdict':'OPEN','counts':counts,'total_checks':sum(counts.values()),
        'python':platform.python_version(),'sympy':s.__version__,
        'source_certificate_commit':'7574fda5ad0636b89e988bd2ee53bc2959aa42d2',
        'source_certificate_git_blob':blob,'source_certificate_sha256':hashlib.sha256(source_bytes).hexdigest(),
        'verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope':'Exact certificate replay and scoped regression tests only. No finite test proves an unbounded statement. No full repository gate or formal build was run.'}
print(json.dumps(result,indent=2))
